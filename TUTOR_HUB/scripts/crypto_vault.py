"""cryptographic vault for sealed tutor homework packages (csprng + sha256 + hkdf + aes256gcm + hmac)."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

KDF_INFO_ENC = b"tutor_hub:aes256gcm:v1"
KDF_INFO_MAC = b"tutor_hub:hmac_sha256:v1"
ACCESS_CODE_BYTES = 32  # 256-bit csprng entropy


class HomeworkCryptoError(Exception):
    """base error for homework vault authentication or decryption failure."""


class HomeworkAuthError(HomeworkCryptoError):
    """raised when access code digest, hmac signature, or gcm tag fails."""


class HomeworkExpiredError(HomeworkCryptoError):
    """raised when homework access manifest past expires_at timestamp."""


def generate_access_code() -> str:
    """generate 256-bit url-safe csprng access token."""
    return secrets.token_urlsafe(ACCESS_CODE_BYTES)


def sha256_hex(text: str) -> str:
    """return lowercase sha-256 hex digest of utf-8 string."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def derive_keys(access_code: str, salt: bytes) -> tuple[bytes, bytes]:
    """derive independent 256-bit aes-gcm key and 256-bit hmac key via hkdf-sha256."""
    ikm = access_code.encode("utf-8")
    k_enc = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        info=KDF_INFO_ENC,
    ).derive(ikm)
    k_mac = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        info=KDF_INFO_MAC,
    ).derive(ikm)
    return k_enc, k_mac


def _build_aad(hw_id: str, subject: str, expires_at: str | None, time_limit_minutes: int) -> bytes:
    # bind critical manifest metadata into aes-gcm aad and hmac envelope
    exp_tok = expires_at if expires_at else "never"
    return f"{hw_id}|{subject}|{exp_tok}|{int(time_limit_minutes)}".encode("utf-8")


def _compute_envelope_hmac(k_mac: bytes, aad: bytes, nonce: bytes, ciphertext: bytes) -> str:
    mac = hmac.new(k_mac, digestmod=hashlib.sha256)
    mac.update(aad)
    mac.update(b"|")
    mac.update(nonce)
    mac.update(ciphertext)
    return mac.hexdigest()


def _parse_iso_utc(raw: str | None) -> datetime | None:
    if not raw:
        return None
    dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def seal_answer_key(
    *,
    hw_id: str,
    subject: str,
    title: str,
    mode: str,
    time_limit_minutes: int,
    answer_key: dict[str, Any],
    expires_at: str | None = None,
    access_code: str | None = None,
    extra_meta: dict[str, Any] | None = None,
) -> tuple[str, bytes, dict[str, Any]]:
    """encrypt answer_key with aes-256-gcm + hmac-sha256 and return (access_code, ciphertext, manifest)."""
    code = access_code or generate_access_code()
    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(12)
    k_enc, k_mac = derive_keys(code, salt)
    aad = _build_aad(hw_id, subject, expires_at, time_limit_minutes)

    plaintext = json.dumps(answer_key, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    ciphertext = AESGCM(k_enc).encrypt(nonce, plaintext, aad)
    sig_hex = _compute_envelope_hmac(k_mac, aad, nonce, ciphertext)

    now_iso = datetime.now(timezone.utc).isoformat(timespec="seconds")
    manifest: dict[str, Any] = {
        "schema_version": 1,
        "hw_id": hw_id,
        "subject": subject,
        "title": title,
        "mode": mode,
        "time_limit_minutes": int(time_limit_minutes),
        "created_at": now_iso,
        "expires_at": expires_at,
        "crypto": {
            "code_digest_alg": "SHA-256",
            "kdf": "HKDF-SHA256",
            "cipher": "AES-256-GCM",
            "mac": "HMAC-SHA256",
        },
        "access_code_sha256": sha256_hex(code),
        "kdf_salt_b64": base64.b64encode(salt).decode("ascii"),
        "nonce_b64": base64.b64encode(nonce).decode("ascii"),
        "hmac_sha256": sig_hex,
    }
    if extra_meta:
        manifest.update(extra_meta)
    return code, ciphertext, manifest


def verify_code_matches_manifest(access_code: str, manifest: dict[str, Any]) -> bool:
    """constant-time sha-256 check against manifest access_code_sha256."""
    expected = str(manifest.get("access_code_sha256", ""))
    if not expected or not access_code:
        return False
    actual = sha256_hex(access_code)
    return hmac.compare_digest(actual, expected)


def verify_and_unseal(
    *,
    access_code: str,
    manifest: dict[str, Any],
    ciphertext: bytes,
    now_utc: datetime | None = None,
) -> tuple[dict[str, Any], bytes]:
    """verify digest, expiry, hmac-sha256, and decrypt aes-256-gcm; return (answer_key, k_enc)."""
    if not verify_code_matches_manifest(access_code, manifest):
        raise HomeworkAuthError("Mã truy cập không hợp lệ")

    exp_dt = _parse_iso_utc(manifest.get("expires_at"))
    check_now = now_utc or datetime.now(timezone.utc)
    if exp_dt is not None and check_now > exp_dt:
        raise HomeworkExpiredError("Mã truy cập đã hết hạn sử dụng")

    try:
        salt = base64.b64decode(manifest["kdf_salt_b64"])
        nonce = base64.b64decode(manifest["nonce_b64"])
        expected_sig = str(manifest["hmac_sha256"])
        hw_id = str(manifest["hw_id"])
        subject = str(manifest["subject"])
        time_limit = int(manifest.get("time_limit_minutes", 0))
    except (KeyError, ValueError, TypeError) as exc:
        raise HomeworkAuthError("Manifest bài tập bị hỏng hoặc thiếu trường bảo mật") from exc

    k_enc, k_mac = derive_keys(access_code, salt)
    aad = _build_aad(hw_id, subject, manifest.get("expires_at"), time_limit)
    computed_sig = _compute_envelope_hmac(k_mac, aad, nonce, ciphertext)
    if not hmac.compare_digest(computed_sig, expected_sig):
        raise HomeworkAuthError("Chữ ký HMAC-SHA256 không khớp — gói đề có dấu hiệu bị chỉnh sửa")

    try:
        plaintext = AESGCM(k_enc).decrypt(nonce, ciphertext, aad)
    except InvalidTag as exc:
        raise HomeworkAuthError("Xác thực AES-256-GCM thất bại — dữ liệu đáp án bị lỗi") from exc

    return json.loads(plaintext.decode("utf-8")), k_enc


def unseal_with_derived_key(
    *,
    k_enc: bytes,
    manifest: dict[str, Any],
    ciphertext: bytes,
) -> dict[str, Any]:
    """decrypt sealed answer key using ephemeral in-memory k_enc held by active server session."""
    nonce = base64.b64decode(manifest["nonce_b64"])
    aad = _build_aad(
        str(manifest["hw_id"]),
        str(manifest["subject"]),
        manifest.get("expires_at"),
        int(manifest.get("time_limit_minutes", 0)),
    )
    try:
        plaintext = AESGCM(k_enc).decrypt(nonce, ciphertext, aad)
    except InvalidTag as exc:
        raise HomeworkAuthError("Giải mã đáp án bằng khóa phiên thất bại") from exc
    return json.loads(plaintext.decode("utf-8"))


def save_sealed_package(
    pkg_dir: Path,
    *,
    ciphertext: bytes,
    manifest: dict[str, Any],
) -> tuple[Path, Path]:
    """persist answer_key_sealed.enc and access_manifest.json (zero plaintext secret on disk)."""
    pkg_dir.mkdir(parents=True, exist_ok=True)
    enc_path = pkg_dir / "answer_key_sealed.enc"
    man_path = pkg_dir / "access_manifest.json"
    enc_path.write_bytes(ciphertext)
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return enc_path, man_path

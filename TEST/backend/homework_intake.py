"""solo homework intake and cryptographic unlock bridge between TUTOR_HUB/ and TEST/."""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = BASE_DIR.parent
_EXPLICIT_HUB = os.environ.get("TRAM_LUYEN_THI_TUTOR_HUB_DIR", "").strip()
_HUB_ROOT = Path(_EXPLICIT_HUB).resolve() if _EXPLICIT_HUB else (WORKSPACE_ROOT / "TUTOR_HUB")
_EXPLICIT_BATCHES = os.environ.get("TRAM_LUYEN_THI_HOMEWORK_DIR", "").strip()
DEFAULT_HOMEWORK_BATCHES_DIR = (
    Path(_EXPLICIT_BATCHES).resolve() if _EXPLICIT_BATCHES else (_HUB_ROOT / "02_homework_batches")
)

_TUTOR_SCRIPTS = _HUB_ROOT / "scripts"
if _TUTOR_SCRIPTS.exists() and str(_TUTOR_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_TUTOR_SCRIPTS))

try:
    from crypto_vault import (  # noqa: E402
        HomeworkAuthError,
        HomeworkCryptoError,
        HomeworkExpiredError,
        derive_keys,
        unseal_with_derived_key,
        verify_and_unseal,
        verify_code_matches_manifest,
    )
except ImportError:  # allow standalone backend startup without tutor_hub
    class HomeworkAuthError(RuntimeError):
        pass

    class HomeworkCryptoError(RuntimeError):
        pass

    class HomeworkExpiredError(HomeworkAuthError):
        pass

    def _missing_vault(*_args: Any, **_kwargs: Any) -> Any:
        raise HomeworkAuthError("Môi trường hiện tại chưa gắn kho bài tập TUTOR_HUB")

    derive_keys = _missing_vault  # type: ignore[assignment]
    unseal_with_derived_key = _missing_vault  # type: ignore[assignment]
    verify_and_unseal = _missing_vault  # type: ignore[assignment]
    verify_code_matches_manifest = lambda *_a, **_k: False  # noqa: E731

# ephemeral in-memory aes-256-gcm key store keyed by active solo room_id (never persisted to sqlite)
_EPHEMERAL_ROOM_KEYS: dict[str, bytes] = {}


def store_ephemeral_key(room_id: str, k_enc: bytes) -> None:
    _EPHEMERAL_ROOM_KEYS[room_id] = k_enc


def pop_ephemeral_key(room_id: str) -> bytes | None:
    return _EPHEMERAL_ROOM_KEYS.pop(room_id, None)


def clear_ephemeral_keys() -> None:
    _EPHEMERAL_ROOM_KEYS.clear()


def resolve_batches_dir(custom_dir: Path | None = None) -> Path:
    return (custom_dir or DEFAULT_HOMEWORK_BATCHES_DIR).resolve()


def _iter_manifests(batches_dir: Path) -> list[tuple[Path, dict[str, Any]]]:
    root = resolve_batches_dir(batches_dir)
    if not root.exists():
        return []
    found: list[tuple[Path, dict[str, Any]]] = []
    for man_path in sorted(root.rglob("access_manifest.json")):
        try:
            data = json.loads(man_path.read_text(encoding="utf-8"))
            found.append((man_path.parent.resolve(), data))
        except (OSError, json.JSONDecodeError):
            continue
    return found


def find_homework_dir_by_id(hw_id: str, batches_dir: Path | None = None) -> Path | None:
    root = resolve_batches_dir(batches_dir)
    for pkg_dir, manifest in _iter_manifests(root):
        if str(manifest.get("hw_id", "")) == hw_id:
            if str(pkg_dir).startswith(str(root)):
                return pkg_dir
    return None


def _rewrite_hw_images(images: list[dict[str, Any]], hw_id: str, pkg_dir: Path) -> list[dict[str, str]]:
    fig_dir = (pkg_dir / "figures").resolve()
    out: list[dict[str, str]] = []
    for img in images:
        raw_name = Path(str(img.get("filename", ""))).name
        if not raw_name:
            continue
        cand = fig_dir / raw_name
        svg_cand = cand.with_suffix(".svg")
        final_name = svg_cand.name if svg_cand.exists() else raw_name
        out.append(
            {
                "alt": str(img.get("alt", "")),
                "url": f"/api/homework-assets/{hw_id}/{final_name}",
                "filename": final_name,
            }
        )
    return out


def build_public_homework_payload(pkg_dir: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    """load sanitized homework_spec.json into ExamPayload structure (zero plaintext answers)."""
    spec_path = pkg_dir / "homework_spec.json"
    if not spec_path.exists():
        raise HomeworkAuthError("Thiếu tệp homework_spec.json trong gói bài tập")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    hw_id = str(manifest["hw_id"])
    subject = str(spec["subject"])
    subject_name = "Toán 12" if subject == "T12" else "Vật lý 12"
    t_lim = int(spec.get("time_limit_minutes", manifest.get("time_limit_minutes", 0)))

    part1 = []
    for q in spec.get("part1", []):
        part1.append(
            {
                "id": q["id"],
                "number": int(q["number"]),
                "orig_label": f"C{q['number']}",
                "stem": q["stem"],
                "images": _rewrite_hw_images(q.get("images", []), hw_id, pkg_dir),
                "options": q["options"],
                "topic": q["topic"],
                "level": q.get("level", "TH"),
            }
        )

    part2 = []
    for q in spec.get("part2", []):
        part2.append(
            {
                "id": q["id"],
                "number": int(q["number"]),
                "orig_label": f"C{q['number']}",
                "stem": q["stem"],
                "images": _rewrite_hw_images(q.get("images", []), hw_id, pkg_dir),
                "subitems": q["subitems"],
                "topic": q["topic"],
            }
        )

    part3 = []
    for q in spec.get("part3", []):
        part3.append(
            {
                "id": q["id"],
                "number": int(q["number"]),
                "orig_label": f"C{q['number']}",
                "stem": q["stem"],
                "images": _rewrite_hw_images(q.get("images", []), hw_id, pkg_dir),
                "topic": q["topic"],
                "level": q.get("level", "VD"),
            }
        )

    pdf_exists = (pkg_dir / "exam_printable.pdf").exists()
    return {
        "exam_id": hw_id,
        "source_code": hw_id,
        "series": "TUTOR_HUB",
        "is_homework": True,
        "homework_id": hw_id,
        "homework_mode": spec.get("mode", manifest.get("mode", "luyện tập")),
        "time_limit_minutes": t_lim,
        "source_pdf_name": "exam_printable.pdf" if pdf_exists else None,
        "source_pdf_url": f"/api/homework-pdf/{hw_id}" if pdf_exists else None,
        "exam_stamp": str(spec.get("qti_id") or spec.get("exam_stamp") or f"HW-{subject}-{hw_id}-thiquocthuan"),
        "ma_de": str(spec.get("ma_de", "901")),
        "subject": subject,
        "subject_name": subject_name,
        "full_title": str(spec.get("title", manifest.get("title", hw_id))),
        "duration_minutes": t_lim,
        "preamble": str(spec.get("preamble", "")),
        "scoring": spec["scoring"],
        "topics": spec.get("topics", {}),
        "part1": part1,
        "part2": part2,
        "part3": part3,
    }


def unlock_homework_by_code(
    access_code: str,
    batches_dir: Path | None = None,
    now_utc: datetime | None = None,
) -> tuple[Path, dict[str, Any], dict[str, Any], bytes]:
    """verify sha-256 + expiry + hmac-sha256 + aes-256-gcm and return (pkg_dir, manifest, public_payload, k_enc)."""
    clean_code = access_code.strip()
    if not clean_code:
        raise HomeworkAuthError("Vui lòng nhập mã truy cập bài tập")

    root = resolve_batches_dir(batches_dir)
    matched_pkg: tuple[Path, dict[str, Any]] | None = None
    for pkg_dir, manifest in _iter_manifests(root):
        if verify_code_matches_manifest(clean_code, manifest):
            matched_pkg = (pkg_dir, manifest)
            break

    if matched_pkg is None:
        raise HomeworkAuthError("Mã truy cập không đúng hoặc gói bài tập chưa được đăng ký")

    pkg_dir, manifest = matched_pkg
    enc_path = pkg_dir / "answer_key_sealed.enc"
    if not enc_path.exists():
        raise HomeworkAuthError("Thiếu tệp đáp án mã hóa answer_key_sealed.enc")

    ciphertext = enc_path.read_bytes()
    # authenticate expiry + hmac + gcm tag now; discard plaintext answer_key so zero answer enters active db
    _, k_enc = verify_and_unseal(
        access_code=clean_code,
        manifest=manifest,
        ciphertext=ciphertext,
        now_utc=now_utc,
    )
    public_payload = build_public_homework_payload(pkg_dir, manifest)
    return pkg_dir, manifest, public_payload, k_enc


def unseal_homework_on_submit(
    *,
    room_id: str,
    hw_id: str,
    batches_dir: Path | None = None,
    access_code: str | None = None,
) -> dict[str, Any]:
    """decrypt answer_key_sealed.enc at submission time using ephemeral ram key or supplied access_code."""
    pkg_dir = find_homework_dir_by_id(hw_id, batches_dir)
    if pkg_dir is None:
        raise HomeworkAuthError(f"Không tìm thấy gói bài tập {hw_id}")
    manifest = json.loads((pkg_dir / "access_manifest.json").read_text(encoding="utf-8"))
    ciphertext = (pkg_dir / "answer_key_sealed.enc").read_bytes()

    k_enc = pop_ephemeral_key(room_id)
    if k_enc is not None:
        return unseal_with_derived_key(k_enc=k_enc, manifest=manifest, ciphertext=ciphertext)

    if access_code and access_code.strip():
        clean_code = access_code.strip()
        if not verify_code_matches_manifest(clean_code, manifest):
            raise HomeworkAuthError("Mã truy cập không khớp gói bài tập")
        import base64
        salt = base64.b64decode(manifest["kdf_salt_b64"])
        derived_enc, _ = derive_keys(clean_code, salt)
        return unseal_with_derived_key(k_enc=derived_enc, manifest=manifest, ciphertext=ciphertext)

    raise HomeworkAuthError("Khóa giải mã phiên thi đã hết hiệu lực — vui lòng gửi kèm mã truy cập để chấm bài")


__all__ = [
    "DEFAULT_HOMEWORK_BATCHES_DIR",
    "HomeworkAuthError",
    "HomeworkCryptoError",
    "HomeworkExpiredError",
    "clear_ephemeral_keys",
    "find_homework_dir_by_id",
    "pop_ephemeral_key",
    "resolve_batches_dir",
    "store_ephemeral_key",
    "unlock_homework_by_code",
    "unseal_homework_on_submit",
]

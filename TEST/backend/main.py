from __future__ import annotations

import json
import random
import time
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.db import BASE_DIR, connect_db, init_db, json_dumps, json_loads
from backend.exam_loader import ExamRepository
from backend.exam_mutator import mutate_exam_numbers
from backend.exam_shuffler import generate_room_variants
from backend.grader import grade_room_by_sbd
from backend.homework_intake import (
    HomeworkAuthError,
    HomeworkExpiredError,
    find_homework_dir_by_id,
    store_ephemeral_key,
    unlock_homework_by_code,
    unseal_homework_on_submit,
)
from backend.pdf_exporter import REPORTS_DIR, export_room_and_user_reports
from backend.room_simulator import build_room_roster
from backend.user_system import (
    EXAM_UNLOCK_COSTS,
    HA_NOI_GROUP_IDS,
    AuthError,
    authenticate_bearer_token,
    build_leaderboard,
    change_user_password,
    claim_mailbox_item,
    compute_transfer_fee,
    get_detailed_user_profile,
    is_admin_username,
    is_exam_unlocked_for_user,
    list_mailbox,
    log_user_activity,
    login_user,
    logout_bearer_token,
    record_user_exam_completion,
    register_user,
    serialize_user,
    sync_user_profile_file,
    transfer_coins_to_user,
    unlock_exam_for_user,
)

app = FastAPI(title="Trạm Luyện Thi — Cuối Học kì 1 (2026–2027)", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_repo: ExamRepository | None = None
_db_path: Path | None = None
_reports_root: Path | None = None
_homework_batches_dir: Path | None = None


def get_repo() -> ExamRepository:
    global _repo
    if _repo is None:
        _repo = ExamRepository()
    return _repo


def configure_runtime(
    db_path: Path | None = None,
    reports_root: Path | None = None,
    homework_batches_dir: Path | None = None,
) -> None:
    global _db_path, _reports_root, _homework_batches_dir
    _db_path = db_path
    _reports_root = reports_root
    _homework_batches_dir = homework_batches_dir
    init_db(_db_path)


init_db()


class CreateRoomRequest(BaseModel):
    exam_period: str = Field(default="CHK1", description="exam period id")
    mode: str = Field(default="subject", description="subject | random | matrix_composite | comprehensive | quang_ninh")
    subject: str | None = Field(default="T12", description="T12 | VL12")
    exam_id: str | None = Field(default=None, description="e.g. T12_101, T12_114, VL12_201, VL12_NBM178")
    preserve_order: bool = Field(default=False, description="keep original question order for comprehensive or quang_ninh")
    mutate_numbers: bool = Field(default=False, description="mutate numeric values without changing structure")
    duration_sec: int | None = Field(default=None, ge=5, le=21600)
    bot_count: int | None = Field(default=None, ge=0, le=1000)
    variant_count: int = Field(default=6, ge=4, le=8)
    full_name: str = Field(default="")
    gender: str = Field(default="")
    dob: str = Field(default="")
    class_name: str = Field(default="")
    exam_council: str = Field(default="Trạm Luyện Thi")
    exam_site: str = Field(default="Phòng Thi Trực Tuyến")


class SaveAnswersRequest(BaseModel):
    answers: dict[str, Any] = Field(default_factory=dict)
    omr_sbd_filled: str = Field(default="")
    omr_made_filled: str = Field(default="")
    omr_meta: dict[str, Any] = Field(default_factory=dict)


class SubmitRoomRequest(BaseModel):
    answers: dict[str, Any] | None = None
    omr_sbd_filled: str | None = None
    omr_made_filled: str | None = None
    omr_meta: dict[str, Any] | None = None
    auto_submitted: bool = False
    access_code: str | None = None


class UnlockHomeworkRequest(BaseModel):
    access_code: str = Field(..., min_length=8, max_length=256)
    full_name: str = Field(default="")
    gender: str = Field(default="")
    dob: str = Field(default="")
    class_name: str = Field(default="")


class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=36)
    password: str = Field(..., min_length=4, max_length=128)
    display_name: str | None = Field(default=None, max_length=48)


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=36)
    password: str = Field(..., min_length=1, max_length=128)


class ProfilePatchRequest(BaseModel):
    display_name: str | None = Field(default=None, max_length=48)
    profile: dict[str, Any] = Field(default_factory=dict)


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(..., min_length=1, max_length=128)
    new_password: str = Field(..., min_length=4, max_length=128)


class ActivityEventRequest(BaseModel):
    event_type: str = Field(..., min_length=2, max_length=40)
    detail: dict[str, Any] = Field(default_factory=dict)


class ClaimMailRequest(BaseModel):
    mail_id: str | None = None


class UnlockExamRequest(BaseModel):
    exam_id: str = Field(..., min_length=2, max_length=64)


class TransferCoinsRequest(BaseModel):
    recipient_username: str = Field(..., min_length=2, max_length=36)
    amount: int = Field(..., ge=10, le=1_000_000)
    note: str = Field(default="", max_length=120)


def _finalize_and_grade_room(
    room_id: str,
    now_ts: float | None = None,
    access_code: str | None = None,
) -> dict[str, Any]:
    now = now_ts or time.time()
    with connect_db(_db_path) as conn:
        room = conn.execute("SELECT * FROM rooms WHERE id = ?", (room_id,)).fetchone()
        if not room:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng thi")
        if room["status"] == "completed":
            return _load_completed_results(conn, room_id)

        variant_rows = conn.execute(
            "SELECT ma_de, answer_key_json FROM exam_variants WHERE room_id = ?",
            (room_id,),
        ).fetchall()
        variant_keys = {r["ma_de"]: json_loads(r["answer_key_json"]) for r in variant_rows}

        # decrypt sealed solo homework answer key only upon submission
        if room["is_solo"] and room["homework_id"]:
            for ma_de, vkey in list(variant_keys.items()):
                if isinstance(vkey, dict) and vkey.get("sealed"):
                    try:
                        decrypted_key = unseal_homework_on_submit(
                            room_id=room_id,
                            hw_id=room["homework_id"],
                            batches_dir=_homework_batches_dir,
                            access_code=access_code,
                        )
                    except HomeworkAuthError as exc:
                        raise HTTPException(status_code=403, detail=str(exc)) from exc
                    variant_keys[ma_de] = decrypted_key
                    conn.execute(
                        "UPDATE exam_variants SET answer_key_json = ? WHERE room_id = ? AND ma_de = ?",
                        (json_dumps(decrypted_key), room_id, ma_de),
                    )
                    conn.execute(
                        "UPDATE homework_sessions SET crypto_status = 'unsealed_graded', submitted_at = ? WHERE room_id = ?",
                        (now, room_id),
                    )

        cand_rows = conn.execute(
            "SELECT * FROM candidates WHERE room_id = ? ORDER BY sbd ASC",
            (room_id,),
        ).fetchall()

        candidates_input: list[dict[str, Any]] = []
        for c in cand_rows:
            candidates_input.append(
                {
                    "id": c["id"],
                    "sbd": c["sbd"],
                    "full_name": c["full_name"],
                    "class_name": c["class_name"],
                    "seat_no": c["seat_no"],
                    "is_user": bool(c["is_user"]),
                    "tier": c["tier"],
                    "ma_de": c["ma_de"],
                    "answers": json_loads(c["answers_json"], {"part1": {}, "part2": {}, "part3": {}}),
                    "omr_sbd_filled": c["omr_sbd_filled"] or "",
                    "omr_made_filled": c["omr_made_filled"] or "",
                }
            )

        graded = grade_room_by_sbd(candidates_input, variant_keys)

        # fetch prior history before inserting new snapshot
        prior_rows = conn.execute(
            "SELECT * FROM history_snapshots WHERE subject = ? ORDER BY created_iso ASC",
            (room["subject"],),
        ).fetchall()
        prior_history = [dict(r) for r in prior_rows]

        room_meta = dict(room)
        room_meta["elapsed_sec"] = max(0, int(round(now - float(room["started_at"]))))
        dt_now = datetime.now()
        exported = export_room_and_user_reports(
            room_meta=room_meta,
            graded_bundle=graded,
            prior_history=prior_history,
            reports_root=_reports_root,
            now_dt=dt_now,
        )

        # persist every candidate score strictly in sbd order
        for item in graded["graded_by_sbd"]:
            conn.execute(
                """
                UPDATE candidates
                SET status = 'graded',
                    submitted_at = COALESCE(submitted_at, ?),
                    score_p1 = ?,
                    score_p2 = ?,
                    score_p3 = ?,
                    total_score = ?,
                    rank = ?,
                    omr_warnings_json = ?,
                    grading_detail_json = ?
                WHERE room_id = ? AND sbd = ?
                """,
                (
                    now,
                    item["score_p1"],
                    item["score_p2"],
                    item["score_p3"],
                    item["total_score"],
                    item["rank"],
                    json_dumps(item["omr_warnings"]),
                    json_dumps(
                        {
                            "summary": item["summary"],
                            "topic_accuracy": item["topic_accuracy"],
                            "details": item["details"],
                        }
                    ),
                    room_id,
                    item["sbd"],
                ),
            )

        user_row = graded["user"]
        conn.execute(
            """
            UPDATE rooms
            SET status = 'completed',
                room_summary_pdf = ?,
                room_summary_json = ?,
                user_snapshot_pdf = ?,
                user_snapshot_json = ?,
                solo_report_pdf = ?,
                solo_report_json = ?
            WHERE id = ?
            """,
            (
                exported["room_summary_pdf"],
                exported["room_summary_json"],
                exported["user_snapshot_pdf"],
                exported["user_snapshot_json"],
                exported.get("solo_report_pdf"),
                exported.get("solo_report_json"),
                room_id,
            ),
        )

        conn.execute(
            """
            INSERT INTO history_snapshots (
                room_id, created_iso, date_path, subject, ma_de, sbd, source_exam_id,
                total_score, score_p1, score_p2, score_p3, rank, total_candidates,
                percentile, topic_accuracy_json, pdf_path, json_path
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                room_id,
                dt_now.isoformat(timespec="seconds"),
                exported["date_path"],
                room["subject"],
                user_row["ma_de"],
                user_row["sbd"],
                room["source_exam_id"],
                user_row["total_score"],
                user_row["score_p1"],
                user_row["score_p2"],
                user_row["score_p3"],
                user_row["rank"],
                graded["stats"]["total_candidates"],
                graded["user_percentile"],
                json_dumps(user_row["topic_accuracy"]),
                exported["user_snapshot_pdf"],
                exported["user_snapshot_json"],
            ),
        )

        # credit rank points, anti-farm coins, and cumulative stats to authenticated user
        exam_reward = None
        room_user_id = room["user_id"] if "user_id" in room.keys() else None
        if room_user_id:
            sm = user_row.get("summary") or {}
            q_ans = int(sm.get("p1_answered", 0)) + int(sm.get("p2_answered", 0)) + int(sm.get("p3_answered", 0))
            if q_ans == 0:
                q_ans = int(sm.get("p1_correct", 0)) + int(sm.get("p2_sub_correct", 0)) + int(sm.get("p3_correct", 0))
            exam_reward = record_user_exam_completion(
                conn,
                user_id=room_user_id,
                room_id=room_id,
                subject=room["subject"],
                source_exam_id=room["source_exam_id"],
                total_score=float(user_row["total_score"]),
                elapsed_sec=int(room_meta["elapsed_sec"]),
                questions_answered=q_ans,
                omr_clean=len(user_row.get("omr_warnings") or []) == 0,
                is_comprehensive=str(room["mode"]) == "comprehensive",
                db_path=_db_path,
                now_dt=dt_now,
            )

        res_payload = _load_completed_results(conn, room_id)
        if exam_reward is not None:
            res_payload["exam_reward"] = exam_reward
        return res_payload


def _to_report_url(abs_path: str | None) -> str | None:
    if not abs_path:
        return None
    root = (_reports_root or REPORTS_DIR).resolve()
    try:
        rel = Path(abs_path).resolve().relative_to(root).as_posix()
        return f"/api/reports/{rel}"
    except ValueError:
        return None


def _load_completed_results(conn: Any, room_id: str) -> dict[str, Any]:
    room = dict(conn.execute("SELECT * FROM rooms WHERE id = ?", (room_id,)).fetchone())
    cand_rows = conn.execute(
        "SELECT * FROM candidates WHERE room_id = ? ORDER BY sbd ASC",
        (room_id,),
    ).fetchall()

    graded_by_sbd: list[dict[str, Any]] = []
    user_entry: dict[str, Any] | None = None
    for idx, c in enumerate(cand_rows, start=1):
        detail_blob = json_loads(c["grading_detail_json"], {})
        row = {
            "queue_order": idx,
            "sbd": c["sbd"],
            "full_name": c["full_name"],
            "class_name": c["class_name"],
            "seat_no": c["seat_no"],
            "is_user": bool(c["is_user"]),
            "ma_de": c["ma_de"],
            "omr_sbd_filled": c["omr_sbd_filled"] or "",
            "omr_made_filled": c["omr_made_filled"] or "",
            "score_p1": c["score_p1"],
            "score_p2": c["score_p2"],
            "score_p3": c["score_p3"],
            "total_score": c["total_score"],
            "rank": c["rank"],
            "omr_warnings": json_loads(c["omr_warnings_json"], []),
            "summary": detail_blob.get("summary", {}),
            "topic_accuracy": detail_blob.get("topic_accuracy", {}),
        }
        if row["is_user"]:
            row["details"] = detail_blob.get("details", {})
            user_entry = row
        graded_by_sbd.append(row)

    ranked = sorted(
        graded_by_sbd,
        key=lambda x: (x["rank"] or 999, -x["total_score"], x["sbd"]),
    )
    user_variant_row = conn.execute(
        "SELECT payload_json FROM exam_variants WHERE room_id = ? AND ma_de = ?",
        (room_id, user_entry["ma_de"]),
    ).fetchone()
    exam_payload = json_loads(user_variant_row["payload_json"]) if user_variant_row else None

    # recompute stats from stored json or db
    scores = [c["total_score"] for c in graded_by_sbd]
    room_summary_data = {}
    if room.get("room_summary_json") and Path(room["room_summary_json"]).exists():
        room_summary_data = json.loads(Path(room["room_summary_json"]).read_text(encoding="utf-8"))
    stats = room_summary_data.get("stats") or {
        "total_candidates": len(scores),
        "mean": round(sum(scores) / len(scores), 2) if scores else 0.0,
        "median": round(sorted(scores)[len(scores) // 2], 2) if scores else 0.0,
        "stdev": 0.0,
        "max": max(scores) if scores else 0.0,
        "min": min(scores) if scores else 0.0,
        "histogram": [],
    }
    percentile = round((user_entry["rank"] / len(scores)) * 100.0, 1) if (user_entry and scores) else 0.0

    return {
        "room": {
            "id": room["id"],
            "subject": room["subject"],
            "mode": room["mode"],
            "source_exam_id": room["source_exam_id"],
            "room_number": room["room_number"],
            "exam_council": room["exam_council"],
            "exam_site": room["exam_site"],
            "exam_title": room["exam_title"],
            "created_iso": room["created_iso"],
            "status": room["status"],
            "is_solo": bool(room.get("is_solo")),
            "homework_id": room.get("homework_id"),
            "time_limit_minutes": room.get("time_limit_minutes"),
            "is_unlimited": bool(room.get("is_solo") and room.get("duration_sec") == 0),
        },
        "stats": stats,
        "user": user_entry,
        "user_percentile": percentile,
        "exam_payload": exam_payload,
        "graded_by_sbd": graded_by_sbd,
        "ranked": ranked,
        "reports": {
            "room_summary_pdf_url": _to_report_url(room.get("room_summary_pdf")),
            "room_summary_pdf_path": room.get("room_summary_pdf"),
            "user_snapshot_pdf_url": _to_report_url(room.get("user_snapshot_pdf")),
            "user_snapshot_pdf_path": room.get("user_snapshot_pdf"),
            "user_snapshot_json_path": room.get("user_snapshot_json"),
            "solo_report_pdf_url": _to_report_url(room.get("solo_report_pdf")),
            "solo_report_pdf_path": room.get("solo_report_pdf"),
            "solo_report_json_path": room.get("solo_report_json"),
        },
    }


@app.get("/api/health")
def health() -> dict[str, Any]:
    repo = get_repo()
    return {
        "status": "ok",
        "subjects": list(repo.sources.keys()),
        "total_exams": len(repo.exams),
    }


@app.get("/api/auth/status")
def auth_status() -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        cnt = conn.execute("SELECT COUNT(*) AS cnt FROM users").fetchone()["cnt"]
    return {"has_users": int(cnt) > 0, "user_count": int(cnt)}


@app.post("/api/auth/register")
def api_register(req: RegisterRequest) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        try:
            return register_user(
                conn,
                username=req.username,
                password=req.password,
                display_name=req.display_name,
                db_path=_db_path,
            )
        except AuthError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/auth/login")
def api_login(req: LoginRequest) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        try:
            return login_user(
                conn,
                username=req.username,
                password=req.password,
                db_path=_db_path,
            )
        except AuthError as exc:
            raise HTTPException(status_code=401, detail=str(exc)) from exc


@app.get("/api/auth/me")
def api_me(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=True)
        if not row:
            return {"authenticated": False, "user": None}
        return {"authenticated": True, "user": serialize_user(conn, row)}


@app.post("/api/auth/logout")
def api_logout(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        logout_bearer_token(conn, authorization)
    return {"ok": True}


@app.patch("/api/auth/profile")
def api_patch_profile(
    req: ProfilePatchRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để cập nhật hồ sơ")
        cur_prof = json_loads(row["profile_json"], {})
        merged = {**cur_prof, **(req.profile or {})}
        new_disp = (req.display_name or "").strip()[:48] or row["display_name"]
        conn.execute(
            "UPDATE users SET display_name = ?, profile_json = ?, last_active_at = ? WHERE id = ?",
            (new_disp, json_dumps(merged), time.time(), row["id"]),
        )
        log_user_activity(conn, row["id"], "profile_update", {"keys": list((req.profile or {}).keys())})
        sync_user_profile_file(conn, row["id"], _db_path)
        fresh = conn.execute("SELECT * FROM users WHERE id = ?", (row["id"],)).fetchone()
        return {"user": serialize_user(conn, fresh)}


@app.get("/api/auth/profile-detail")
def api_profile_detail(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để xem hồ sơ chi tiết")
        return get_detailed_user_profile(conn, row["id"])


@app.post("/api/auth/change-password")
def api_change_password(
    req: ChangePasswordRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để đổi mật khẩu")
        try:
            change_user_password(
                conn,
                user_id=row["id"],
                current_password=req.current_password,
                new_password=req.new_password,
                db_path=_db_path,
            )
            return {"ok": True}
        except AuthError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/auth/activity")
def api_log_activity(
    req: ActivityEventRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not row:
            return {"logged": False}
        log_user_activity(conn, row["id"], req.event_type, req.detail)
        conn.execute("UPDATE users SET last_active_at = ? WHERE id = ?", (time.time(), row["id"]))
        sync_user_profile_file(conn, row["id"], _db_path)
    return {"logged": True}


@app.get("/api/leaderboard")
def api_leaderboard(
    category: str = "rank_points",
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        user_row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        uid = user_row["id"] if user_row else None
        return build_leaderboard(conn, category=category, current_user_id=uid)


@app.get("/api/mailbox")
def api_mailbox(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        user_row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=True)
        if not user_row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để mở Hộp thư")
        return list_mailbox(conn, user_row["id"])


@app.post("/api/mailbox/claim")
def api_claim_mail(
    req: ClaimMailRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        user_row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not user_row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để nhận thưởng")
        return claim_mailbox_item(conn, user_row["id"], mail_id=req.mail_id, db_path=_db_path)


@app.post("/api/exams/unlock")
def api_unlock_exam(
    req: UnlockExamRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        user_row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not user_row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để mở khóa đề thi")
        try:
            return unlock_exam_for_user(conn, user_row["id"], req.exam_id, db_path=_db_path)
        except AuthError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/coins/transfer-quote")
def api_transfer_quote(amount: int = 10) -> dict[str, Any]:
    amt = max(0, int(amount))
    fee = compute_transfer_fee(amt) if amt >= 10 else 0
    return {
        "amount": amt,
        "fee": fee,
        "total_debit": amt + fee,
        "fee_rate": 0.08,
        "min_fee": 2,
        "min_amount": 10,
    }


@app.post("/api/coins/transfer")
def api_transfer_coins(
    req: TransferCoinsRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        user_row = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if not user_row:
            raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để chuyển Xu")
        try:
            return transfer_coins_to_user(
                conn,
                sender_id=user_row["id"],
                recipient_username=req.recipient_username,
                amount=req.amount,
                note=req.note,
                db_path=_db_path,
            )
        except AuthError as exc:
            msg = str(exc)
            code = 404 if "Không tìm thấy" in msg else 400
            raise HTTPException(status_code=code, detail=msg) from exc


@app.get("/api/catalog")
def get_catalog() -> dict[str, Any]:
    return get_repo().list_catalog()


@app.post("/api/rooms")
def create_room(
    req: CreateRoomRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    repo = get_repo()
    rng = random.Random()

    mode = req.mode
    subject = req.subject
    if mode == "comprehensive":
        target_id = req.exam_id or "VL12_NBM178"
        if target_id not in repo.exams:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy bộ đề ôn tập: {target_id}")
        base_exam = repo.get_exam(target_id)
        subject = base_exam["subject"]
    elif mode == "quang_ninh":
        target_id = req.exam_id or "T12_114"
        if target_id not in repo.exams:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy đề Quảng Ninh: {target_id}")
        base_exam = repo.get_exam(target_id)
        subject = base_exam["subject"]
    elif mode == "random":
        subject = rng.choice(list(repo.sources.keys()))
        unlocked_pool = [ex for ex in repo.by_subject[subject] if ex["exam_id"] not in EXAM_UNLOCK_COSTS]
        base_exam = rng.choice(unlocked_pool or repo.by_subject[subject])
    elif mode == "matrix_composite":
        if subject not in repo.sources:
            subject = "T12"
        base_exam = repo.build_matrix_composite(subject, rng=rng)
    else:
        if req.exam_id and req.exam_id in repo.exams:
            base_exam = repo.get_exam(req.exam_id)
            subject = base_exam["subject"]
        else:
            if subject not in repo.sources:
                raise HTTPException(status_code=400, detail=f"Môn học không hợp lệ: {subject}")
            free_pool = [ex for ex in repo.by_subject[subject] if ex["exam_id"] not in EXAM_UNLOCK_COSTS]
            base_exam = rng.choice(free_pool or repo.by_subject[subject])

    with connect_db(_db_path) as conn:
        pre_auth = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        pre_uid = pre_auth["id"] if pre_auth else None
        if base_exam["exam_id"] in EXAM_UNLOCK_COSTS and not is_exam_unlocked_for_user(
            conn, pre_uid, base_exam["exam_id"]
        ):
            cost = EXAM_UNLOCK_COSTS[base_exam["exam_id"]]
            if base_exam.get("is_comprehensive"):
                label = "Bộ đề Ôn tập"
            elif base_exam["exam_id"] in HA_NOI_GROUP_IDS:
                label = "Gói đề Hà Nội (115–116)"
            else:
                label = "Gói đề Quảng Ninh (111–114)"
            raise HTTPException(
                status_code=403,
                detail=f"{label} yêu cầu mở khóa 1 lần bằng {cost} Xu để thi vĩnh viễn.",
            )

    duration_sec = req.duration_sec or (int(base_exam["duration_minutes"]) * 60)
    started_at = time.time()
    ends_at = started_at + duration_sec
    room_id = uuid.uuid4().hex[:12]
    room_number = f"P{rng.randint(101, 418)}"

    if req.mutate_numbers:
        # mutate numeric data while preserving exam structure and key validity
        base_exam = mutate_exam_numbers(base_exam, seed=rng.randint(1, 2**31 - 1))

    variants = generate_room_variants(
        base_exam,
        variant_count=req.variant_count,
        rng=rng,
        preserve_order=req.preserve_order,
    )
    variant_keys = {code: key for code, _payload, key in variants}

    roster = build_room_roster(
        user_profile={
            "full_name": req.full_name,
            "gender": req.gender,
            "dob": req.dob,
            "class_name": req.class_name,
        },
        variant_keys=variant_keys,
        started_at=started_at,
        ends_at=ends_at,
        bot_count=req.bot_count,
        rng=rng,
    )
    if req.preserve_order and variants:
        # assign exact unshuffled variant (index 0) to real user
        first_code = variants[0][0]
        for cand in roster:
            if cand["is_user"]:
                cand["ma_de"] = first_code
                break

    created_iso = datetime.now().isoformat(timespec="seconds")
    with connect_db(_db_path) as conn:
        auth_user = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        uid = auth_user["id"] if auth_user else None
        conn.execute(
            """
            INSERT INTO rooms (
                id, subject, mode, source_exam_id, duration_sec, started_at, ends_at,
                status, total_candidates, room_number, exam_council, exam_site,
                exam_title, created_iso, user_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                room_id,
                subject,
                mode,
                base_exam["exam_id"],
                duration_sec,
                started_at,
                ends_at,
                len(roster),
                room_number,
                req.exam_council,
                req.exam_site,
                base_exam["full_title"],
                created_iso,
                uid,
            ),
        )

        for code, payload, key in variants:
            conn.execute(
                "INSERT INTO exam_variants (room_id, ma_de, payload_json, answer_key_json) VALUES (?, ?, ?, ?)",
                (room_id, code, json_dumps(payload), json_dumps(key)),
            )

        for cand in roster:
            conn.execute(
                """
                INSERT INTO candidates (
                    room_id, sbd, full_name, gender, dob, class_name, seat_no,
                    is_user, tier, ma_de, planned_submit_at, status,
                    answers_json, omr_sbd_filled, omr_made_filled
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'in_progress', ?, ?, ?)
                """,
                (
                    room_id,
                    cand["sbd"],
                    cand["full_name"],
                    cand["gender"],
                    cand["dob"],
                    cand["class_name"],
                    cand["seat_no"],
                    cand["is_user"],
                    cand["tier"],
                    cand["ma_de"],
                    cand["planned_submit_at"],
                    json_dumps(cand["answers"]),
                    cand["omr_sbd_filled"],
                    cand["omr_made_filled"],
                ),
            )

        if uid:
            log_user_activity(conn, uid, "start_exam", {"room_id": room_id, "subject": subject, "mode": mode, "exam_id": base_exam["exam_id"]})
            sync_user_profile_file(conn, uid, _db_path)

    return get_room_session(room_id)


@app.get("/api/rooms")
def list_rooms(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        auth_user = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if auth_user:
            rows = conn.execute(
                """
                SELECT r.id, r.subject, r.mode, r.source_exam_id, r.room_number,
                       r.status, r.total_candidates, r.created_iso,
                       c.sbd, c.ma_de, c.total_score, c.rank
                FROM rooms r
                JOIN candidates c ON c.room_id = r.id AND c.is_user = 1
                WHERE r.user_id = ?
                ORDER BY r.started_at DESC
                LIMIT 30
                """,
                (auth_user["id"],),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT r.id, r.subject, r.mode, r.source_exam_id, r.room_number,
                       r.status, r.total_candidates, r.created_iso,
                       c.sbd, c.ma_de, c.total_score, c.rank
                FROM rooms r
                JOIN candidates c ON c.room_id = r.id AND c.is_user = 1
                ORDER BY r.started_at DESC
                LIMIT 30
                """
            ).fetchall()
    return {"rooms": [dict(r) for r in rows]}


@app.get("/api/rooms/{room_id}")
def get_room_session(room_id: str) -> dict[str, Any]:
    now = time.time()
    with connect_db(_db_path) as conn:
        room = conn.execute("SELECT * FROM rooms WHERE id = ?", (room_id,)).fetchone()
        if not room:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng thi")

        user = conn.execute(
            "SELECT * FROM candidates WHERE room_id = ? AND is_user = 1",
            (room_id,),
        ).fetchone()
        variant = conn.execute(
            "SELECT payload_json FROM exam_variants WHERE room_id = ? AND ma_de = ?",
            (room_id, user["ma_de"]),
        ).fetchone()
        variant_codes = [
            r["ma_de"]
            for r in conn.execute(
                "SELECT ma_de FROM exam_variants WHERE room_id = ? ORDER BY ma_de ASC",
                (room_id,),
            ).fetchall()
        ]
        bot_submitted = conn.execute(
            "SELECT COUNT(*) AS cnt FROM candidates WHERE room_id = ? AND is_user = 0 AND planned_submit_at <= ?",
            (room_id, now),
        ).fetchone()["cnt"]

    is_solo = bool(room["is_solo"])
    is_unlimited = bool(is_solo and int(room["duration_sec"]) == 0)
    elapsed_sec = max(0, int(round(now - float(room["started_at"]))))
    remaining_sec = 0 if is_unlimited else max(0, int(round(room["ends_at"] - now)))
    return {
        "room": {
            "id": room["id"],
            "subject": room["subject"],
            "mode": room["mode"],
            "source_exam_id": room["source_exam_id"],
            "duration_sec": room["duration_sec"],
            "started_at": room["started_at"],
            "ends_at": room["ends_at"],
            "remaining_sec": remaining_sec,
            "elapsed_sec": elapsed_sec,
            "is_solo": is_solo,
            "is_unlimited": is_unlimited,
            "homework_id": room["homework_id"],
            "time_limit_minutes": room["time_limit_minutes"],
            "status": room["status"],
            "total_candidates": room["total_candidates"],
            "submitted_count": int(bot_submitted) + (1 if room["status"] == "completed" else 0),
            "room_number": room["room_number"],
            "exam_council": room["exam_council"],
            "exam_site": room["exam_site"],
            "exam_title": room["exam_title"],
            "created_iso": room["created_iso"],
            "variant_codes": variant_codes,
        },
        "candidate": {
            "sbd": user["sbd"],
            "full_name": user["full_name"],
            "gender": user["gender"],
            "dob": user["dob"],
            "class_name": user["class_name"],
            "seat_no": user["seat_no"],
            "ma_de": user["ma_de"],
            "omr_sbd_filled": user["omr_sbd_filled"] or "",
            "omr_made_filled": user["omr_made_filled"] or "",
            "omr_meta": json_loads(user["omr_meta_json"], {}),
            "answers": json_loads(user["answers_json"], {"part1": {}, "part2": {}, "part3": {}}),
        },
        "exam": json_loads(variant["payload_json"]),
    }


@app.get("/api/rooms/{room_id}/state")
def get_room_live_state(room_id: str) -> dict[str, Any]:
    # server-authoritative countdown & live submission count (zero answer/score leakage)
    now = time.time()
    with connect_db(_db_path) as conn:
        room = conn.execute("SELECT * FROM rooms WHERE id = ?", (room_id,)).fetchone()
        if not room:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng thi")

        is_solo = bool(room["is_solo"])
        is_unlimited = bool(is_solo and int(room["duration_sec"]) == 0)
        elapsed_sec = max(0, int(round(now - float(room["started_at"]))))
        remaining_sec = 0 if is_unlimited else max(0, int(round(room["ends_at"] - now)))
        bot_submitted = conn.execute(
            "SELECT COUNT(*) AS cnt FROM candidates WHERE room_id = ? AND is_user = 0 AND planned_submit_at <= ?",
            (room_id, now),
        ).fetchone()["cnt"]
        status = room["status"]
        total_candidates = room["total_candidates"]

    if status == "active" and (not is_unlimited) and remaining_sec <= 0:
        _finalize_and_grade_room(room_id, now_ts=now)
        status = "completed"
        bot_submitted = max(0, total_candidates - 1)

    return {
        "room_id": room_id,
        "status": status,
        "server_time": now,
        "remaining_sec": remaining_sec,
        "elapsed_sec": elapsed_sec,
        "is_solo": is_solo,
        "is_unlimited": is_unlimited,
        "submitted_count": int(bot_submitted) + (1 if status == "completed" else 0),
        "total_candidates": total_candidates,
    }


@app.post("/api/rooms/{room_id}/autosave")
def autosave_answers(room_id: str, req: SaveAnswersRequest) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        room = conn.execute(
            "SELECT status, ends_at, started_at, is_solo, duration_sec, user_id FROM rooms WHERE id = ?",
            (room_id,),
        ).fetchone()
        if not room:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng thi")
        if room["status"] != "active":
            raise HTTPException(status_code=409, detail="Phòng thi đã khóa bài, không thể chỉnh sửa")

        meta = req.omr_meta or {}
        conn.execute(
            """
            UPDATE candidates
            SET answers_json = ?,
                omr_sbd_filled = ?,
                omr_made_filled = ?,
                omr_meta_json = ?,
                full_name = COALESCE(?, full_name),
                gender = COALESCE(?, gender),
                dob = COALESCE(?, dob),
                class_name = COALESCE(?, class_name)
            WHERE room_id = ? AND is_user = 1
            """,
            (
                json_dumps(req.answers),
                req.omr_sbd_filled,
                req.omr_made_filled,
                json_dumps(meta),
                str(meta["full_name"]).strip() if "full_name" in meta and meta["full_name"] is not None else None,
                str(meta["gender"]).strip() if "gender" in meta and meta["gender"] is not None else None,
                str(meta["dob"]).strip() if "dob" in meta and meta["dob"] is not None else None,
                str(meta["class_name"]).strip() if "class_name" in meta and meta["class_name"] is not None else None,
                room_id,
            ),
        )
        if room["user_id"]:
            conn.execute("UPDATE users SET last_active_at = ? WHERE id = ?", (time.time(), room["user_id"]))
            sync_user_profile_file(conn, room["user_id"], _db_path)
    is_unlimited = bool(room["is_solo"] and int(room["duration_sec"]) == 0)
    now_t = time.time()
    return {
        "saved": True,
        "remaining_sec": 0 if is_unlimited else max(0, int(round(room["ends_at"] - now_t))),
        "elapsed_sec": max(0, int(round(now_t - float(room["started_at"])))),
    }


@app.post("/api/rooms/{room_id}/submit")
def submit_room(room_id: str, req: SubmitRoomRequest) -> dict[str, Any]:
    now = time.time()
    with connect_db(_db_path) as conn:
        room = conn.execute("SELECT status FROM rooms WHERE id = ?", (room_id,)).fetchone()
        if not room:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng thi")

        if room["status"] == "active" and req.answers is not None:
            meta = req.omr_meta if isinstance(req.omr_meta, dict) else {}
            conn.execute(
                """
                UPDATE candidates
                SET answers_json = ?,
                    omr_sbd_filled = COALESCE(?, omr_sbd_filled),
                    omr_made_filled = COALESCE(?, omr_made_filled),
                    omr_meta_json = COALESCE(?, omr_meta_json),
                    full_name = COALESCE(?, full_name),
                    gender = COALESCE(?, gender),
                    dob = COALESCE(?, dob),
                    class_name = COALESCE(?, class_name),
                    submitted_at = ?
                WHERE room_id = ? AND is_user = 1
                """,
                (
                    json_dumps(req.answers),
                    req.omr_sbd_filled,
                    req.omr_made_filled,
                    json_dumps(req.omr_meta) if req.omr_meta is not None else None,
                    str(meta["full_name"]).strip() if "full_name" in meta and meta["full_name"] is not None else None,
                    str(meta["gender"]).strip() if "gender" in meta and meta["gender"] is not None else None,
                    str(meta["dob"]).strip() if "dob" in meta and meta["dob"] is not None else None,
                    str(meta["class_name"]).strip() if "class_name" in meta and meta["class_name"] is not None else None,
                    now,
                    room_id,
                ),
            )

    return _finalize_and_grade_room(room_id, now_ts=now, access_code=req.access_code)


@app.post("/api/homework/unlock")
def unlock_solo_homework(
    req: UnlockHomeworkRequest,
    authorization: str | None = Header(default=None),
) -> dict[str, Any]:
    """verify csprng access code via sha-256 + hmac-sha256 + aes-256-gcm and open private solo room (0 bots)."""
    uid: str | None = None
    with connect_db(_db_path) as conn:
        auth_user = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if auth_user and not is_admin_username(auth_user["username"]):
            raise HTTPException(status_code=403, detail="Phòng Thi Riêng chỉ dành cho tài khoản quản trị.")
        uid = auth_user["id"] if auth_user else None

    try:
        _, manifest, payload, k_enc = unlock_homework_by_code(
            req.access_code,
            batches_dir=_homework_batches_dir,
        )
    except HomeworkExpiredError as exc:
        raise HTTPException(status_code=410, detail=str(exc)) from exc
    except HomeworkAuthError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc

    now = time.time()
    hw_id = str(manifest["hw_id"])
    subject = str(payload["subject"])
    time_limit_min = int(manifest.get("time_limit_minutes", 0))
    duration_sec = time_limit_min * 60 if time_limit_min > 0 else 0
    ends_at = (now + duration_sec) if duration_sec > 0 else 0.0
    room_id = f"hw_{uuid.uuid4().hex[:12]}"
    created_iso = datetime.now().isoformat(timespec="seconds")
    ma_de = str(payload.get("ma_de", "901"))
    sbd = f"99{random.randint(1000, 9999)}"
    session_id = f"hws_{uuid.uuid4().hex[:12]}"

    with connect_db(_db_path) as conn:
        conn.execute(
            """
            INSERT INTO rooms (
                id, subject, mode, source_exam_id, duration_sec, started_at, ends_at,
                status, total_candidates, room_number, exam_council, exam_site,
                exam_title, created_iso, is_solo, homework_id, time_limit_minutes, user_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'active', 1, 'SOLO', ?, ?, ?, ?, 1, ?, ?, ?)
            """,
            (
                room_id,
                subject,
                "solo_homework",
                hw_id,
                duration_sec,
                now,
                ends_at,
                "TUTOR_HUB 12A1 — Bài Tập Riêng",
                "Phòng Thi Riêng (1 Thí sinh)",
                str(payload["full_title"]),
                created_iso,
                hw_id,
                time_limit_min,
                uid,
            ),
        )
        # store only answer-free payload and sealed marker in active sqlite db
        conn.execute(
            """
            INSERT INTO exam_variants (room_id, ma_de, payload_json, answer_key_json)
            VALUES (?, ?, ?, ?)
            """,
            (room_id, ma_de, json_dumps(payload), json_dumps({"sealed": True, "hw_id": hw_id})),
        )
        conn.execute(
            """
            INSERT INTO candidates (
                room_id, sbd, full_name, gender, dob, class_name, seat_no,
                is_user, tier, ma_de, planned_submit_at, status,
                answers_json, omr_sbd_filled, omr_made_filled, omr_meta_json
            ) VALUES (?, ?, ?, ?, ?, ?, 1, 1, 'user', ?, ?, 'in_progress', ?, '', '', '{}')
            """,
            (
                room_id,
                sbd,
                req.full_name.strip(),
                req.gender.strip(),
                req.dob.strip(),
                req.class_name.strip(),
                ma_de,
                ends_at,
                json_dumps({"part1": {}, "part2": {}, "part3": {}}),
            ),
        )
        conn.execute(
            """
            INSERT INTO homework_sessions (
                id, room_id, hw_id, access_code_sha256, unlocked_at, expires_at, crypto_status
            ) VALUES (?, ?, ?, ?, ?, ?, 'sealed_active')
            """,
            (
                session_id,
                room_id,
                hw_id,
                manifest["access_code_sha256"],
                now,
                manifest.get("expires_at"),
            ),
        )

    store_ephemeral_key(room_id, k_enc)
    return get_room_session(room_id)


@app.get("/api/homework-assets/{hw_id}/{rel_path:path}")
def get_homework_figure_asset(hw_id: str, rel_path: str) -> FileResponse:
    pkg_dir = find_homework_dir_by_id(hw_id, _homework_batches_dir)
    if pkg_dir is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy gói bài tập")
    fig_dir = (pkg_dir / "figures").resolve()
    target = (fig_dir / rel_path).resolve()
    if not str(target).startswith(str(fig_dir)) or not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail="Không tìm thấy hình bài tập")
    return FileResponse(target)


@app.get("/api/homework-pdf/{hw_id}")
def get_homework_printable_pdf(hw_id: str) -> FileResponse:
    pkg_dir = find_homework_dir_by_id(hw_id, _homework_batches_dir)
    if pkg_dir is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy gói bài tập")
    pdf_path = (pkg_dir / "exam_printable.pdf").resolve()
    if not str(pdf_path).startswith(str(pkg_dir.resolve())) or not pdf_path.exists():
        raise HTTPException(status_code=404, detail="Không tìm thấy bản PDF bài tập")
    return FileResponse(pdf_path, media_type="application/pdf")


@app.get("/api/rooms/{room_id}/results")
def get_room_results(room_id: str) -> dict[str, Any]:
    with connect_db(_db_path) as conn:
        room = conn.execute("SELECT status FROM rooms WHERE id = ?", (room_id,)).fetchone()
        if not room:
            raise HTTPException(status_code=404, detail="Không tìm thấy phòng thi")
        if room["status"] != "completed":
            raise HTTPException(status_code=403, detail="Phòng thi chưa kết thúc — không được phép xem đáp án")
        return _load_completed_results(conn, room_id)


@app.get("/api/progress")
def get_progress(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    # combine persisted user snapshots with sqlite history (scoped to user when authenticated)
    allowed_room_ids: set[str] | None = None
    with connect_db(_db_path) as conn:
        auth_user = authenticate_bearer_token(conn, authorization, db_path=_db_path, touch_daily=False)
        if auth_user:
            allowed_room_ids = {
                r["id"]
                for r in conn.execute("SELECT id FROM rooms WHERE user_id = ?", (auth_user["id"],)).fetchall()
            }

    root = (_reports_root or REPORTS_DIR).resolve()
    snap_root = root / "user_snapshots"
    fs_records: list[dict[str, Any]] = []
    if snap_root.exists():
        for jf in sorted(snap_root.rglob("metrics_*.json")):
            try:
                rec = json.loads(jf.read_text(encoding="utf-8"))
                if allowed_room_ids is not None and rec.get("room_id") not in allowed_room_ids:
                    continue
                pdf_guess = jf.with_name(jf.name.replace("metrics_", "report_").replace(".json", ".pdf"))
                rec["json_rel_path"] = jf.relative_to(root).as_posix()
                rec["pdf_url"] = f"/api/reports/{pdf_guess.relative_to(root).as_posix()}" if pdf_guess.exists() else None
                fs_records.append(rec)
            except Exception:
                continue

    fs_records.sort(key=lambda r: r.get("generated_at", ""))

    # aggregate per subject part accuracy & topic mastery
    by_subject: dict[str, dict[str, Any]] = {}
    for rec in fs_records:
        subj = rec.get("subject", "T12")
        bucket = by_subject.setdefault(
            subj,
            {
                "attempts": 0,
                "scores": [],
                "p1_correct": 0,
                "p1_total": 0,
                "p2_correct": 0,
                "p2_total": 0,
                "p3_correct": 0,
                "p3_total": 0,
                "topics": {},
            },
        )
        bucket["attempts"] += 1
        bucket["scores"].append(float(rec.get("total_score", 0.0)))
        sm = rec.get("summary", {})
        bucket["p1_correct"] += int(sm.get("p1_correct", 0))
        bucket["p1_total"] += int(sm.get("p1_total", 0))
        bucket["p2_correct"] += int(sm.get("p2_sub_correct", 0))
        bucket["p2_total"] += int(sm.get("p2_sub_total", 0))
        bucket["p3_correct"] += int(sm.get("p3_correct", 0))
        bucket["p3_total"] += int(sm.get("p3_total", 0))

        for t_code, t_val in (rec.get("topic_accuracy") or {}).items():
            tb = bucket["topics"].setdefault(
                t_code,
                {"code": t_code, "name": t_val.get("name", t_code), "correct": 0, "total": 0, "history": []},
            )
            tb["correct"] += int(t_val.get("correct", 0))
            tb["total"] += int(t_val.get("total", 0))
            tb["history"].append(float(t_val.get("accuracy", 0.0)))

    subject_summaries: dict[str, Any] = {}
    for subj, b in by_subject.items():
        topics_list = []
        for t in sorted(b["topics"].values(), key=lambda x: x["code"]):
            acc = round((t["correct"] / t["total"]) * 100.0, 1) if t["total"] else 0.0
            delta = round(t["history"][-1] - t["history"][0], 1) if len(t["history"]) >= 2 else 0.0
            topics_list.append(
                {
                    "code": t["code"],
                    "name": t["name"],
                    "correct": t["correct"],
                    "total": t["total"],
                    "accuracy": acc,
                    "delta": delta,
                }
            )
        subject_summaries[subj] = {
            "attempts": b["attempts"],
            "avg_score": round(sum(b["scores"]) / len(b["scores"]), 2) if b["scores"] else 0.0,
            "best_score": round(max(b["scores"]), 2) if b["scores"] else 0.0,
            "latest_score": round(b["scores"][-1], 2) if b["scores"] else 0.0,
            "score_delta": round(b["scores"][-1] - b["scores"][0], 2) if len(b["scores"]) >= 2 else 0.0,
            "part_accuracy": {
                "part1": round((b["p1_correct"] / b["p1_total"]) * 100.0, 1) if b["p1_total"] else 0.0,
                "part2": round((b["p2_correct"] / b["p2_total"]) * 100.0, 1) if b["p2_total"] else 0.0,
                "part3": round((b["p3_correct"] / b["p3_total"]) * 100.0, 1) if b["p3_total"] else 0.0,
            },
            "topics": topics_list,
        }

    return {
        "snapshots": fs_records,
        "by_subject": subject_summaries,
        "total_snapshots": len(fs_records),
    }


@app.get("/api/assets/{subject}/{rel_path:path}")
def get_figure_asset(subject: str, rel_path: str) -> FileResponse:
    repo = get_repo()
    if subject not in repo.sources:
        raise HTTPException(status_code=404, detail="Môn học không tồn tại")
    fig_dir = repo.sources[subject].figures_dir.resolve()
    target = (fig_dir / rel_path).resolve()
    if not str(target).startswith(str(fig_dir)) or not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail="Không tìm thấy hình vẽ")
    return FileResponse(target)


@app.get("/api/source-pdf/{subject}/{exam_code}")
def get_source_mock_pdf(subject: str, exam_code: str) -> FileResponse:
    repo = get_repo()
    exam_id = f"{subject}_{exam_code}"
    if exam_id not in repo.exams:
        raise HTTPException(status_code=404, detail="Không tìm thấy đề PDF gốc")
    pdf_path = Path(repo.exams[exam_id]["source_pdf_path"]).resolve()
    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="File PDF nguồn không tồn tại")
    return FileResponse(pdf_path, media_type="application/pdf")


@app.get("/api/reports/{subpath:path}")
def get_report_file(subpath: str) -> FileResponse:
    root = (_reports_root or REPORTS_DIR).resolve()
    target = (root / subpath).resolve()
    if not str(target).startswith(str(root)) or not target.exists():
        raise HTTPException(status_code=404, detail="Không tìm thấy file báo cáo")
    media = "application/pdf" if target.suffix.lower() == ".pdf" else "application/json"
    return FileResponse(target, media_type=media)


# serve built frontend if dist exists
_FRONTEND_DIST = BASE_DIR / "frontend" / "dist"
if _FRONTEND_DIST.exists():
    app.mount("/", StaticFiles(directory=str(_FRONTEND_DIST), html=True), name="frontend")

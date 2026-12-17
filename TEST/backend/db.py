from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

BASE_DIR = Path(__file__).resolve().parent.parent


def _resolve_default_db_path() -> Path:
    explicit = os.environ.get("TRAM_LUYEN_THI_DB_PATH", "").strip()
    if explicit:
        return Path(explicit).resolve()
    data_dir = os.environ.get("TRAM_LUYEN_THI_DATA_DIR", "").strip()
    if data_dir:
        return Path(data_dir).resolve() / "tram_luyen_thi.db"
    return BASE_DIR / "data" / "tram_luyen_thi.db"


DEFAULT_DB_PATH = _resolve_default_db_path()


def get_db_path(custom_path: Path | None = None) -> Path:
    path = custom_path or DEFAULT_DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


@contextmanager
def connect_db(db_path: Path | None = None) -> Iterator[sqlite3.Connection]:
    path = get_db_path(db_path)
    conn = sqlite3.connect(str(path), timeout=30.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: Path | None = None) -> None:
    # init sqlite schema for room, variant, candidate, snapshot
    with connect_db(db_path) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS rooms (
                id TEXT PRIMARY KEY,
                subject TEXT NOT NULL,
                mode TEXT NOT NULL,
                source_exam_id TEXT NOT NULL,
                duration_sec INTEGER NOT NULL,
                started_at REAL NOT NULL,
                ends_at REAL NOT NULL,
                status TEXT NOT NULL DEFAULT 'active',
                total_candidates INTEGER NOT NULL,
                room_number TEXT NOT NULL,
                exam_council TEXT NOT NULL,
                exam_site TEXT NOT NULL,
                exam_title TEXT NOT NULL,
                created_iso TEXT NOT NULL,
                room_summary_pdf TEXT,
                room_summary_json TEXT,
                user_snapshot_pdf TEXT,
                user_snapshot_json TEXT
            );

            CREATE TABLE IF NOT EXISTS exam_variants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id TEXT NOT NULL,
                ma_de TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                answer_key_json TEXT NOT NULL,
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE,
                UNIQUE(room_id, ma_de)
            );

            CREATE TABLE IF NOT EXISTS candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id TEXT NOT NULL,
                sbd TEXT NOT NULL,
                full_name TEXT NOT NULL DEFAULT '',
                gender TEXT NOT NULL DEFAULT '',
                dob TEXT NOT NULL DEFAULT '',
                class_name TEXT NOT NULL DEFAULT '',
                seat_no INTEGER NOT NULL,
                is_user INTEGER NOT NULL DEFAULT 0,
                tier TEXT NOT NULL DEFAULT 'user',
                ma_de TEXT NOT NULL,
                planned_submit_at REAL NOT NULL,
                submitted_at REAL,
                status TEXT NOT NULL DEFAULT 'in_progress',
                answers_json TEXT,
                omr_sbd_filled TEXT,
                omr_made_filled TEXT,
                omr_meta_json TEXT,
                score_p1 REAL,
                score_p2 REAL,
                score_p3 REAL,
                total_score REAL,
                rank INTEGER,
                omr_warnings_json TEXT,
                grading_detail_json TEXT,
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE,
                UNIQUE(room_id, sbd)
            );

            CREATE TABLE IF NOT EXISTS history_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room_id TEXT NOT NULL,
                created_iso TEXT NOT NULL,
                date_path TEXT NOT NULL,
                subject TEXT NOT NULL,
                ma_de TEXT NOT NULL,
                sbd TEXT NOT NULL,
                source_exam_id TEXT NOT NULL,
                total_score REAL NOT NULL,
                score_p1 REAL NOT NULL,
                score_p2 REAL NOT NULL,
                score_p3 REAL NOT NULL,
                rank INTEGER NOT NULL,
                total_candidates INTEGER NOT NULL,
                percentile REAL NOT NULL,
                topic_accuracy_json TEXT NOT NULL,
                pdf_path TEXT NOT NULL,
                json_path TEXT NOT NULL,
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS homework_sessions (
                id TEXT PRIMARY KEY,
                room_id TEXT NOT NULL,
                hw_id TEXT NOT NULL,
                access_code_sha256 TEXT NOT NULL,
                unlocked_at REAL NOT NULL,
                expires_at TEXT,
                crypto_status TEXT NOT NULL DEFAULT 'sealed_active',
                submitted_at REAL,
                FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                username TEXT NOT NULL UNIQUE,
                display_name TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                password_salt TEXT NOT NULL,
                coins INTEGER NOT NULL DEFAULT 0,
                rank_points INTEGER NOT NULL DEFAULT 0,
                total_points REAL NOT NULL DEFAULT 0.0,
                exams_completed INTEGER NOT NULL DEFAULT 0,
                total_study_sec INTEGER NOT NULL DEFAULT 0,
                questions_answered INTEGER NOT NULL DEFAULT 0,
                high_score_count INTEGER NOT NULL DEFAULT 0,
                perfect_scores INTEGER NOT NULL DEFAULT 0,
                omr_clean_count INTEGER NOT NULL DEFAULT 0,
                current_streak INTEGER NOT NULL DEFAULT 0,
                longest_streak INTEGER NOT NULL DEFAULT 0,
                last_login_date TEXT,
                daily_coin_date TEXT,
                daily_coin_exams INTEGER NOT NULL DEFAULT 0,
                last_active_at REAL NOT NULL,
                created_iso TEXT NOT NULL,
                profile_json TEXT NOT NULL DEFAULT '{}'
            );

            CREATE TABLE IF NOT EXISTS user_sessions (
                token_hash TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                created_at REAL NOT NULL,
                expires_at REAL NOT NULL,
                last_seen_at REAL NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS user_activity_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                event_type TEXT NOT NULL,
                detail_json TEXT NOT NULL DEFAULT '{}',
                created_iso TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS weekly_seasons (
                week_key TEXT PRIMARY KEY,
                multiplier INTEGER NOT NULL,
                multiplier_label TEXT NOT NULL,
                created_iso TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS weekly_payouts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                week_key TEXT NOT NULL,
                rank_pos INTEGER NOT NULL,
                tier_id TEXT NOT NULL,
                base_coins INTEGER NOT NULL,
                multiplier INTEGER NOT NULL,
                tier_bonus INTEGER NOT NULL,
                total_coins INTEGER NOT NULL,
                created_iso TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                UNIQUE(user_id, week_key)
            );

            CREATE TABLE IF NOT EXISTS mailbox_messages (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                mail_key TEXT NOT NULL,
                category TEXT NOT NULL,
                title TEXT NOT NULL,
                body TEXT NOT NULL,
                coins_reward INTEGER NOT NULL DEFAULT 0,
                streak_day INTEGER NOT NULL DEFAULT 0,
                multiplier INTEGER NOT NULL DEFAULT 1,
                meta_json TEXT NOT NULL DEFAULT '{}',
                is_read INTEGER NOT NULL DEFAULT 0,
                claimed INTEGER NOT NULL DEFAULT 0,
                claimed_iso TEXT,
                created_iso TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                UNIQUE(user_id, mail_key)
            );

            CREATE TABLE IF NOT EXISTS user_exam_unlocks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                exam_id TEXT NOT NULL,
                cost_paid INTEGER NOT NULL,
                unlocked_iso TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                UNIQUE(user_id, exam_id)
            );

            CREATE TABLE IF NOT EXISTS coin_transfers (
                id TEXT PRIMARY KEY,
                sender_id TEXT NOT NULL,
                recipient_id TEXT NOT NULL,
                amount INTEGER NOT NULL,
                fee INTEGER NOT NULL,
                total_debit INTEGER NOT NULL,
                fee_recipient_id TEXT,
                note TEXT NOT NULL DEFAULT '',
                created_iso TEXT NOT NULL,
                FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (recipient_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_candidates_room_sbd ON candidates(room_id, sbd);
            CREATE INDEX IF NOT EXISTS idx_history_subject_date ON history_snapshots(subject, created_iso);
            CREATE INDEX IF NOT EXISTS idx_homework_sessions_hw ON homework_sessions(hw_id, room_id);
            CREATE INDEX IF NOT EXISTS idx_sessions_user ON user_sessions(user_id);
            CREATE INDEX IF NOT EXISTS idx_activity_user_time ON user_activity_log(user_id, id DESC);
            CREATE INDEX IF NOT EXISTS idx_mailbox_user_created ON mailbox_messages(user_id, created_iso DESC);
            CREATE INDEX IF NOT EXISTS idx_unlocks_user ON user_exam_unlocks(user_id, exam_id);
            CREATE INDEX IF NOT EXISTS idx_transfers_sender ON coin_transfers(sender_id, created_iso DESC);
            """
        )

        # additive migration for existing sqlite databases
        existing_cols = {
            row["name"] for row in conn.execute("PRAGMA table_info(rooms)").fetchall()
        }
        migrations = [
            ("is_solo", "INTEGER NOT NULL DEFAULT 0"),
            ("homework_id", "TEXT"),
            ("time_limit_minutes", "INTEGER"),
            ("solo_report_pdf", "TEXT"),
            ("solo_report_json", "TEXT"),
            ("user_id", "TEXT"),
        ]
        for col_name, col_def in migrations:
            if col_name not in existing_cols:
                conn.execute(f"ALTER TABLE rooms ADD COLUMN {col_name} {col_def}")

        user_cols = {
            row["name"] for row in conn.execute("PRAGMA table_info(users)").fetchall()
        }
        if "is_unlimited_coins" not in user_cols:
            conn.execute("ALTER TABLE users ADD COLUMN is_unlimited_coins INTEGER NOT NULL DEFAULT 0")


def json_dumps(data: Any) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def json_loads(raw: str | None, default: Any = None) -> Any:
    if not raw:
        return default
    return json.loads(raw)

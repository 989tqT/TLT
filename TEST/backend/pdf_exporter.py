from __future__ import annotations

import json
import os
import re
import shutil
from datetime import datetime
from io import BytesIO
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from reportlab.lib import colors  # noqa: E402
from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfbase import pdfmetrics  # noqa: E402
from reportlab.pdfbase.ttfonts import TTFont  # noqa: E402
from reportlab.platypus import (  # noqa: E402
    Image as RLImage,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BASE_DIR = Path(__file__).resolve().parent.parent


def _resolve_default_reports_dir() -> Path:
    explicit = os.environ.get("TRAM_LUYEN_THI_REPORTS_DIR", "").strip()
    if explicit:
        return Path(explicit).resolve()
    data_dir = os.environ.get("TRAM_LUYEN_THI_DATA_DIR", "").strip()
    if data_dir:
        return Path(data_dir).resolve() / "reports"
    return BASE_DIR / "reports"


REPORTS_DIR = _resolve_default_reports_dir()

_FONTS_REGISTERED = False
FONT_REG = "VN-Sans"
FONT_BOLD = "VN-Sans-Bold"
FONT_SERIF = "VN-Serif"
FONT_SERIF_BOLD = "VN-Serif-Bold"


def _register_vietnamese_fonts() -> None:
    global _FONTS_REGISTERED, FONT_REG, FONT_BOLD, FONT_SERIF, FONT_SERIF_BOLD
    if _FONTS_REGISTERED:
        return

    win_fonts = Path(r"C:\Windows\Fonts")
    linux_font_dirs = [
        Path("/usr/share/fonts/truetype/dejavu"),
        Path("/usr/share/fonts/truetype/liberation"),
        Path("/usr/share/fonts/truetype/noto"),
        Path("/usr/share/fonts"),
    ]
    # check windows and linux vietnamese-capable truetype fonts
    candidates_sans = [
        (win_fonts / "arial.ttf", win_fonts / "arialbd.ttf"),
        (win_fonts / "segoeui.ttf", win_fonts / "segoeuib.ttf"),
        (win_fonts / "tahoma.ttf", win_fonts / "tahomabd.ttf"),
        *(
            pair
            for d in linux_font_dirs
            for pair in (
                (d / "DejaVuSans.ttf", d / "DejaVuSans-Bold.ttf"),
                (d / "LiberationSans-Regular.ttf", d / "LiberationSans-Bold.ttf"),
                (d / "NotoSans-Regular.ttf", d / "NotoSans-Bold.ttf"),
            )
        ),
    ]
    candidates_serif = [
        (win_fonts / "times.ttf", win_fonts / "timesbd.ttf"),
        (win_fonts / "arial.ttf", win_fonts / "arialbd.ttf"),
        *(
            pair
            for d in linux_font_dirs
            for pair in (
                (d / "DejaVuSerif.ttf", d / "DejaVuSerif-Bold.ttf"),
                (d / "LiberationSerif-Regular.ttf", d / "LiberationSerif-Bold.ttf"),
                (d / "DejaVuSans.ttf", d / "DejaVuSans-Bold.ttf"),
            )
        ),
    ]

    sans_loaded = False
    for reg_p, bold_p in candidates_sans:
        if reg_p.exists() and bold_p.exists():
            pdfmetrics.registerFont(TTFont(FONT_REG, str(reg_p)))
            pdfmetrics.registerFont(TTFont(FONT_BOLD, str(bold_p)))
            sans_loaded = True
            break

    serif_loaded = False
    for reg_p, bold_p in candidates_serif:
        if reg_p.exists() and bold_p.exists():
            pdfmetrics.registerFont(TTFont(FONT_SERIF, str(reg_p)))
            pdfmetrics.registerFont(TTFont(FONT_SERIF_BOLD, str(bold_p)))
            serif_loaded = True
            break

    if not sans_loaded:
        FONT_REG = "Helvetica"
        FONT_BOLD = "Helvetica-Bold"
    if not serif_loaded:
        FONT_SERIF = FONT_REG
        FONT_SERIF_BOLD = FONT_BOLD

    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    _FONTS_REGISTERED = True


def _clean_latex_for_pdf(text: str) -> str:
    # make simple readable text for pdf tables without broken xml tags
    if not text:
        return ""
    s = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace("$", "")
    s = re.sub(r"\\dfrac\{([^}]*)\}\{([^}]*)\}", r"(\1)/(\2)", s)
    s = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"(\1)/(\2)", s)
    s = s.replace(r"\Rightarrow", "=>").replace(r"\Leftrightarrow", "<=>").replace(r"\approx", "≈")
    s = s.replace(r"\cdot", "·").replace(r"\times", "×").replace(r"\le", "≤").replace(r"\ge", "≥")
    s = s.replace(r"\ne", "≠").replace(r"\infty", "∞").replace(r"\pi", "π").replace(r"\sqrt", "√")
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\vec\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = s.replace("{", "").replace("}", "").replace("**", "").replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _make_histogram_png(stats: dict[str, Any], user_score: float | None) -> BytesIO:
    _register_vietnamese_fonts()
    hist = stats.get("histogram", [])
    labels = [h["label"] for h in hist]
    counts = [h["count"] for h in hist]

    fig, ax = plt.subplots(figsize=(6.8, 2.5), dpi=180)
    bars = ax.bar(labels, counts, color="#1D4ED8", alpha=0.84, width=0.68, edgecolor="#1E3A8A")
    ax.set_title("Phổ điểm toàn phòng thi", fontsize=10.5, fontweight="bold", color="#111827")
    ax.set_xlabel("Khoảng điểm", fontsize=8.5, color="#374151")
    ax.set_ylabel("Số thí sinh", fontsize=8.5, color="#374151")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)
    max_cnt = max(counts) if counts else 1
    ax.set_ylim(0, max_cnt * 1.28 + 1.2)
    ax.tick_params(axis="x", labelsize=8)
    ax.tick_params(axis="y", labelsize=8)

    for bar, cnt in zip(bars, counts):
        if cnt > 0:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                cnt + max_cnt * 0.03 + 0.1,
                str(cnt),
                ha="center",
                va="bottom",
                fontsize=7.5,
                color="#111827",
            )

    if user_score is not None:
        bin_idx = min(9, max(0, int(user_score)))
        bars[bin_idx].set_color("#B91C1C")
        bars[bin_idx].set_edgecolor("#7F1D1D")
        ax.annotate(
            f"Bạn: {user_score:.2f}đ",
            xy=(bin_idx, counts[bin_idx]),
            xytext=(bin_idx, max_cnt * 1.05 + 0.5),
            ha="center",
            fontsize=8,
            fontweight="bold",
            color="#B91C1C",
            arrowprops={"arrowstyle": "->", "color": "#B91C1C", "lw": 1.1},
        )

    fig.tight_layout()
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=180)
    plt.close(fig)
    buf.seek(0)
    return buf


def _make_progress_and_topic_png(
    history_points: list[dict[str, Any]],
    topic_accuracy: dict[str, dict[str, Any]],
) -> BytesIO:
    _register_vietnamese_fonts()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.7), dpi=180)

    # left: score trend over time
    if history_points:
        x_labels = [p["label"] for p in history_points[-10:]]
        y_scores = [p["total_score"] for p in history_points[-10:]]
        ax1.plot(range(len(x_labels)), y_scores, marker="o", color="#1D4ED8", linewidth=2.0, markersize=5)
        ax1.fill_between(range(len(x_labels)), y_scores, alpha=0.12, color="#1D4ED8")
        ax1.set_xticks(range(len(x_labels)))
        ax1.set_xticklabels(x_labels, rotation=28, ha="right", fontsize=7)
        for i, yv in enumerate(y_scores):
            ax1.text(i, min(10.0, yv + 0.35), f"{yv:.2f}", ha="center", fontsize=7, color="#1E3A8A")
    ax1.set_ylim(0, 10.6)
    ax1.set_title("Xu hướng tiến bộ theo thời gian", fontsize=9.5, fontweight="bold", color="#111827")
    ax1.set_ylabel("Tổng điểm", fontsize=8)
    ax1.grid(True, linestyle="--", alpha=0.35)

    # right: topic mastery horizontal bars
    topics = list(topic_accuracy.values())
    if topics:
        t_labels = [t["code"] for t in topics]
        t_vals = [t["accuracy"] for t in topics]
        t_colors = ["#15803D" if v >= 75 else ("#B45309" if v >= 50 else "#B91C1C") for v in t_vals]
        y_pos = range(len(t_labels))
        ax2.barh(y_pos, t_vals, color=t_colors, alpha=0.86, height=0.6)
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels(t_labels, fontsize=8)
        ax2.invert_yaxis()
        for i, v in enumerate(t_vals):
            ax2.text(min(100, v + 2), i, f"{v:.0f}%", va="center", fontsize=7.5, color="#111827")
    ax2.set_xlim(0, 114)
    ax2.set_title("Độ chính xác theo chuyên đề", fontsize=9.5, fontweight="bold", color="#111827")
    ax2.set_xlabel("Tỉ lệ đúng (%)", fontsize=8)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    fig.tight_layout()
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=180)
    plt.close(fig)
    buf.seek(0)
    return buf


def _styles() -> dict[str, ParagraphStyle]:
    _register_vietnamese_fonts()
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "VNTitle",
            parent=base["Normal"],
            fontName=FONT_SERIF_BOLD,
            fontSize=14,
            leading=18,
            alignment=1,
            textColor=colors.HexColor("#111827"),
            spaceAfter=4,
        ),
        "subtitle": ParagraphStyle(
            "VNSubtitle",
            parent=base["Normal"],
            fontName=FONT_REG,
            fontSize=9.5,
            leading=13,
            alignment=1,
            textColor=colors.HexColor("#4B5563"),
            spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "VNH2",
            parent=base["Normal"],
            fontName=FONT_BOLD,
            fontSize=10.5,
            leading=14,
            textColor=colors.HexColor("#1E3A8A"),
            spaceBefore=8,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "VNBody",
            parent=base["Normal"],
            fontName=FONT_REG,
            fontSize=8.8,
            leading=12.5,
            textColor=colors.HexColor("#111827"),
        ),
        "small": ParagraphStyle(
            "VNSmall",
            parent=base["Normal"],
            fontName=FONT_REG,
            fontSize=7.8,
            leading=10.5,
            textColor=colors.HexColor("#374151"),
        ),
        "warn": ParagraphStyle(
            "VNWarn",
            parent=base["Normal"],
            fontName=FONT_BOLD,
            fontSize=8.5,
            leading=12,
            textColor=colors.HexColor("#B91C1C"),
        ),
    }


def export_room_and_user_reports(
    room_meta: dict[str, Any],
    graded_bundle: dict[str, Any],
    prior_history: list[dict[str, Any]],
    reports_root: Path | None = None,
    now_dt: datetime | None = None,
) -> dict[str, Any]:
    _register_vietnamese_fonts()
    dt = now_dt or datetime.now()
    root = reports_root or REPORTS_DIR

    subject = room_meta["subject"]
    user_row = graded_bundle["user"]
    if user_row is None:
        raise ValueError("graded room must include user candidate")

    date_dash = dt.strftime("%Y-%m-%d")
    time_hms = dt.strftime("%H%M%S")
    yyyy, mm_s, dd = dt.strftime("%Y"), dt.strftime("%m"), dt.strftime("%d")

    room_dir = root / "room_summaries"
    snap_dir = root / "user_snapshots" / yyyy / mm_s / dd
    room_dir.mkdir(parents=True, exist_ok=True)
    snap_dir.mkdir(parents=True, exist_ok=True)

    room_stem = f"room_{date_dash}_{time_hms}_{subject}"
    room_pdf_path = room_dir / f"{room_stem}.pdf"
    room_json_path = room_dir / f"{room_stem}.json"

    user_ma_de = user_row["ma_de"]
    snap_pdf_path = snap_dir / f"report_{time_hms}_{subject}_{user_ma_de}.pdf"
    snap_json_path = snap_dir / f"metrics_{time_hms}_{subject}_{user_ma_de}.json"

    # write json payloads first
    room_json_payload = {
        "room": room_meta,
        "generated_at": dt.isoformat(timespec="seconds"),
        "stats": graded_bundle["stats"],
        "candidates_by_sbd": [
            {
                "sbd": c["sbd"],
                "full_name": c["full_name"],
                "class_name": c["class_name"],
                "ma_de": c["ma_de"],
                "is_user": c["is_user"],
                "score_p1": c["score_p1"],
                "score_p2": c["score_p2"],
                "score_p3": c["score_p3"],
                "total_score": c["total_score"],
                "rank": c["rank"],
                "omr_warnings": c["omr_warnings"],
            }
            for c in graded_bundle["graded_by_sbd"]
        ],
    }
    room_json_path.write_text(json.dumps(room_json_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    snap_json_payload = {
        "room_id": room_meta["id"],
        "generated_at": dt.isoformat(timespec="seconds"),
        "date_path": f"{yyyy}/{mm_s}/{dd}",
        "subject": subject,
        "source_exam_id": room_meta["source_exam_id"],
        "is_solo": bool(room_meta.get("is_solo")),
        "homework_id": room_meta.get("homework_id"),
        "elapsed_sec": int(room_meta.get("elapsed_sec", 0)),
        "sbd": user_row["sbd"],
        "full_name": user_row["full_name"],
        "ma_de": user_ma_de,
        "score_p1": user_row["score_p1"],
        "score_p2": user_row["score_p2"],
        "score_p3": user_row["score_p3"],
        "total_score": user_row["total_score"],
        "rank": user_row["rank"],
        "total_candidates": graded_bundle["stats"]["total_candidates"],
        "percentile": graded_bundle["user_percentile"],
        "summary": user_row["summary"],
        "omr_warnings": user_row["omr_warnings"],
        "topic_accuracy": user_row["topic_accuracy"],
        "details": user_row["details"],
        "room_mean": graded_bundle["stats"]["mean"],
        "room_median": graded_bundle["stats"]["median"],
    }
    snap_json_path.write_text(json.dumps(snap_json_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # build pdf 1: room summary
    _build_room_summary_pdf(room_pdf_path, room_meta, graded_bundle, dt)

    # build pdf 2: personal snapshot + progress trend
    trend_points = [
        {
            "label": f"{h['date_path'][5:]}",
            "total_score": float(h["total_score"]),
        }
        for h in prior_history
        if h.get("subject") == subject
    ]
    trend_points.append({"label": f"{mm_s}/{dd}*", "total_score": float(user_row["total_score"])})
    _build_user_snapshot_pdf(snap_pdf_path, room_meta, graded_bundle, trend_points, dt)

    solo_pdf_path: Path | None = None
    solo_json_path: Path | None = None
    hw_id = room_meta.get("homework_id")
    if hw_id or room_meta.get("is_solo"):
        solo_dir = root / "solo_homework" / f"{yyyy}{mm_s}{dd}"
        solo_dir.mkdir(parents=True, exist_ok=True)
        safe_hw = re.sub(r"[^A-Za-z0-9._-]", "_", str(hw_id or room_meta["source_exam_id"]))
        solo_stem = f"{safe_hw}_{time_hms}_{user_row['sbd']}"
        solo_pdf_path = solo_dir / f"{solo_stem}.pdf"
        solo_json_path = solo_dir / f"{solo_stem}.json"
        shutil.copy2(snap_pdf_path, solo_pdf_path)
        solo_json_path.write_text(json.dumps(snap_json_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "room_summary_pdf": str(room_pdf_path),
        "room_summary_json": str(room_json_path),
        "user_snapshot_pdf": str(snap_pdf_path),
        "user_snapshot_json": str(snap_json_path),
        "solo_report_pdf": str(solo_pdf_path) if solo_pdf_path else None,
        "solo_report_json": str(solo_json_path) if solo_json_path else None,
        "date_path": f"{yyyy}/{mm_s}/{dd}",
    }


def _build_room_summary_pdf(
    pdf_path: Path,
    room_meta: dict[str, Any],
    graded_bundle: dict[str, Any],
    dt: datetime,
) -> None:
    st = _styles()
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title=f"Báo cáo Phòng thi {room_meta['subject']}",
    )
    elems: list[Any] = []
    stats = graded_bundle["stats"]
    user_row = graded_bundle["user"]

    elems.append(Paragraph("BÁO CÁO TỔNG KẾT TRẠM LUYỆN THI — CUỐI HỌC KÌ I 2026–2027", st["title"]))
    elems.append(
        Paragraph(
            f"{room_meta['exam_title']} | Phòng thi số: {room_meta['room_number']} | "
            f"Ngày giờ: {dt.strftime('%d/%m/%Y %H:%M:%S')} | Hội đồng: {room_meta['exam_council']}",
            st["subtitle"],
        )
    )

    # stats summary strip
    stat_data = [
        ["Tổng thí sinh", "Điểm TB", "Trung vị", "Độ lệch chuẩn", "Cao nhất", "Thấp nhất", "Hạng của bạn"],
        [
            str(stats["total_candidates"]),
            f"{stats['mean']:.2f}",
            f"{stats['median']:.2f}",
            f"{stats['stdev']:.2f}",
            f"{stats['max']:.2f}",
            f"{stats['min']:.2f}",
            f"#{user_row['rank']}/{stats['total_candidates']} (Top {graded_bundle['user_percentile']}%)",
        ],
    ]
    stat_tbl = Table(stat_data, colWidths=[24 * mm, 21 * mm, 21 * mm, 25 * mm, 21 * mm, 21 * mm, 49 * mm])
    stat_tbl.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, 0), FONT_BOLD),
                ("FONTNAME", (0, 1), (-1, 1), FONT_BOLD),
                ("FONTSIZE", (0, 0), (-1, -1), 8.2),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#EFF6FF")),
                ("TEXTCOLOR", (0, 1), (-1, 1), colors.HexColor("#111827")),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#BFDBFE")),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elems.append(stat_tbl)
    elems.append(Spacer(1, 5 * mm))

    hist_buf = _make_histogram_png(stats, user_row["total_score"])
    elems.append(RLImage(hist_buf, width=176 * mm, height=64 * mm))
    elems.append(Spacer(1, 4 * mm))

    elems.append(Paragraph("BẢNG ĐIỂM CHI TIẾT TOÀN PHÒNG THI (SẮP XẾP TUẦN TỰ THEO SỐ BÁO DANH)", st["h2"]))

    rows = [["SBD", "Họ và tên", "Mã đề", "P.I", "P.II", "P.III", "Tổng", "Hạng", "Ghi chú"]]
    user_row_idx = -1
    for i, c in enumerate(graded_bundle["graded_by_sbd"], start=1):
        notes: list[str] = []
        if c["is_user"]:
            notes.append("THÍ SINH CHÍNH")
            user_row_idx = i
        if c["omr_warnings"]:
            notes.append(f"Cảnh báo OMR ({len(c['omr_warnings'])})")
        rows.append(
            [
                c["sbd"],
                Paragraph(_clean_latex_for_pdf(c["full_name"] or "(Chưa ghi họ tên)"), st["small"]),
                c["ma_de"],
                f"{c['score_p1']:.2f}",
                f"{c['score_p2']:.2f}",
                f"{c['score_p3']:.2f}",
                f"{c['total_score']:.2f}",
                f"#{c['rank']}",
                Paragraph("; ".join(notes) if notes else "Hợp lệ", st["small"]),
            ]
        )

    tbl = Table(
        rows,
        colWidths=[18 * mm, 42 * mm, 14 * mm, 13 * mm, 13 * mm, 13 * mm, 15 * mm, 13 * mm, 41 * mm],
        repeatRows=1,
    )
    t_style = [
        ("FONTNAME", (0, 0), (-1, 0), FONT_BOLD),
        ("FONTNAME", (0, 1), (-1, -1), FONT_REG),
        ("FONTSIZE", (0, 0), (-1, -1), 7.8),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#111827")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("ALIGN", (2, 0), (7, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D1D5DB")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F9FAFB")]),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    if user_row_idx > 0:
        t_style.extend(
            [
                ("BACKGROUND", (0, user_row_idx), (-1, user_row_idx), colors.HexColor("#FEF3C7")),
                ("FONTNAME", (0, user_row_idx), (-1, user_row_idx), FONT_BOLD),
                ("TEXTCOLOR", (0, user_row_idx), (-1, user_row_idx), colors.HexColor("#92400E")),
            ]
        )
    tbl.setStyle(TableStyle(t_style))
    elems.append(tbl)
    doc.build(elems)


def _build_user_snapshot_pdf(
    pdf_path: Path,
    room_meta: dict[str, Any],
    graded_bundle: dict[str, Any],
    trend_points: list[dict[str, Any]],
    dt: datetime,
) -> None:
    st = _styles()
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title=f"Snapshot Cá nhân {room_meta['subject']}",
    )
    elems: list[Any] = []
    u = graded_bundle["user"]
    stats = graded_bundle["stats"]

    elems.append(Paragraph("PHIẾU BÁO ĐIỂM & PHÂN TÍCH TIẾN BỘ CÁ NHÂN (2026–2027)", st["title"]))
    elems.append(
        Paragraph(
            f"Thí sinh: {u['full_name'] or '(Chưa ghi họ tên)'} | SBD: {u['sbd']} | Mã đề: {u['ma_de']} | "
            f"Môn: {room_meta['subject']} ({room_meta['source_exam_id']}) | {dt.strftime('%d/%m/%Y %H:%M:%S')}",
            st["subtitle"],
        )
    )

    score_data = [
        ["Phần I (TN)", "Phần II (Đ/S)", "Phần III (TLN)", "TỔNG ĐIỂM", "Xếp hạng phòng", "So với TB phòng"],
        [
            f"{u['score_p1']:.2f}đ ({u['summary']['p1_correct']}/{u['summary']['p1_total']})",
            f"{u['score_p2']:.2f}đ ({u['summary']['p2_sub_correct']}/{u['summary']['p2_sub_total']} ý)",
            f"{u['score_p3']:.2f}đ ({u['summary']['p3_correct']}/{u['summary']['p3_total']})",
            f"{u['total_score']:.2f} / 10,00",
            f"#{u['rank']}/{stats['total_candidates']} (Top {graded_bundle['user_percentile']}%)",
            f"{u['total_score'] - stats['mean']:+.2f}đ (TB: {stats['mean']:.2f})",
        ],
    ]
    sc_tbl = Table(score_data, colWidths=[30 * mm, 32 * mm, 30 * mm, 29 * mm, 33 * mm, 28 * mm])
    sc_tbl.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, -1), FONT_BOLD),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#111827")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#F0FDF4")),
                ("BACKGROUND", (3, 1), (3, 1), colors.HexColor("#DBEAFE")),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elems.append(sc_tbl)

    if u["omr_warnings"]:
        elems.append(Spacer(1, 3 * mm))
        elems.append(Paragraph("CẢNH BÁO KIỂM ĐỊNH PHIẾU OMR:", st["warn"]))
        for w in u["omr_warnings"]:
            elems.append(Paragraph(f"• {_clean_latex_for_pdf(w)}", st["small"]))

    elems.append(Spacer(1, 4 * mm))
    chart_buf = _make_progress_and_topic_png(trend_points, u["topic_accuracy"])
    elems.append(RLImage(chart_buf, width=180 * mm, height=68 * mm))

    elems.append(Paragraph("PHÂN TÍCH ĐIỂM MẠNH / YẾU THEO MA TRẬN CHUYÊN ĐỀ", st["h2"]))
    t_rows = [["Mã", "Chuyên đề (theo 00_MATRIX_SPEC.md)", "Đúng / Tổng", "Tỉ lệ (%)", "Đánh giá"]]
    for t in u["topic_accuracy"].values():
        acc = t["accuracy"]
        verdict = "Vững chắc" if acc >= 80 else ("Cần củng cố" if acc >= 55 else "Ưu tiên ôn lại")
        t_rows.append(
            [
                t["code"],
                Paragraph(_clean_latex_for_pdf(t["name"]), st["small"]),
                f"{t['correct']}/{t['total']}",
                f"{acc:.1f}%",
                verdict,
            ]
        )
    t_tbl = Table(t_rows, colWidths=[16 * mm, 96 * mm, 22 * mm, 20 * mm, 28 * mm], repeatRows=1)
    t_tbl.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, 0), FONT_BOLD),
                ("FONTNAME", (0, 1), (-1, -1), FONT_REG),
                ("FONTSIZE", (0, 0), (-1, -1), 7.8),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ALIGN", (0, 0), (0, -1), "CENTER"),
                ("ALIGN", (2, 0), (4, -1), "CENTER"),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D1D5DB")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("TOPPADDING", (0, 0), (-1, -1), 3.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
            ]
        )
    )
    elems.append(t_tbl)

    # list wrong / incomplete questions with concise solutions
    wrong_rows = [["Câu", "Bạn tô", "Đáp án đúng", "Chuyên đề & Hướng dẫn giải rút gọn"]]
    for q_no, item in u["details"]["part1"].items():
        if not item["is_correct"]:
            sel = ",".join(item["selected"]) if item["selected"] else "(Trống)"
            wrong_rows.append(
                [
                    f"P.I C{q_no}",
                    sel,
                    item["correct"],
                    Paragraph(f"[{item['topic']}] {_clean_latex_for_pdf(item['explanation'])[:220]}", st["small"]),
                ]
            )
    for q_no, item in u["details"]["part2"].items():
        if item["correct_count"] < 4:
            u_str = "-".join(item["subitems"][l]["selected"] or "_" for l in ["a", "b", "c", "d"])
            k_str = "-".join(item["subitems"][l]["correct"] for l in ["a", "b", "c", "d"])
            wrong_rows.append(
                [
                    f"P.II C{q_no}",
                    u_str,
                    k_str,
                    Paragraph(f"[{item['topic']}] {_clean_latex_for_pdf(item['explanation'])[:240]}", st["small"]),
                ]
            )
    for q_no, item in u["details"]["part3"].items():
        if not item["is_correct"]:
            u_str = item["input"] or "(Trống)"
            wrong_rows.append(
                [
                    f"P.III C{q_no}",
                    u_str,
                    item["correct"],
                    Paragraph(f"[{item['topic']}] {_clean_latex_for_pdf(item['explanation'])[:220]}", st["small"]),
                ]
            )

    elems.append(Paragraph(f"DANH SÁCH CÂU SAI / CHƯA TRỌN ĐIỂM ({len(wrong_rows) - 1} câu)", st["h2"]))
    if len(wrong_rows) == 1:
        elems.append(Paragraph("Xuất sắc! Bạn đạt trọn vẹn 10,00 điểm không sai câu nào.", st["body"]))
    else:
        w_tbl = Table(wrong_rows, colWidths=[18 * mm, 22 * mm, 22 * mm, 120 * mm], repeatRows=1)
        w_tbl.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (-1, 0), FONT_BOLD),
                    ("FONTNAME", (0, 1), (-1, -1), FONT_REG),
                    ("FONTSIZE", (0, 0), (-1, -1), 7.6),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#991B1B")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("ALIGN", (0, 0), (2, -1), "CENTER"),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#FECACA")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FEF2F2")]),
                    ("TOPPADDING", (0, 0), (-1, -1), 3.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
                ]
            )
        )
        elems.append(w_tbl)

    doc.build(elems)

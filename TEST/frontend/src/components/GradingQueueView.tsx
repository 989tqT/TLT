import React, { useEffect, useMemo, useState } from 'react'
import {
  AlertTriangle,
  Award,
  CheckCircle2,
  Download,
  FileText,
  ListOrdered,
  RotateCcw,
  SearchCheck,
  TrendingUp,
  XCircle,
} from 'lucide-react'
import type { OmrAdminMeta, RoomResultsResponse, UserAnswers } from '../types'
import { MathText } from '../utils/mathRender'
import { OmrSheetPane } from './OmrSheetPane'

interface GradingQueueViewProps {
  results: RoomResultsResponse
  userAnswers: UserAnswers
  omrMeta: OmrAdminMeta
  onBackToLobby: () => void
  onOpenProgress: () => void
}

export const GradingQueueView: React.FC<GradingQueueViewProps> = ({
  results,
  userAnswers,
  omrMeta,
  onBackToLobby,
  onOpenProgress,
}) => {
  const total = results.graded_by_sbd.length
  const isSolo = Boolean(results.room.is_solo)
  const [scannedCount, setScannedCount] = useState<number>(0)
  const [activeTab, setActiveTab] = useState<'scoreboard' | 'review'>(isSolo ? 'review' : 'scoreboard')
  const [sortMode, setSortMode] = useState<'sbd' | 'rank'>('sbd')
  const [reviewFilter, setReviewFilter] = useState<'all' | 'wrong'>('all')

  // animate transparent sequential sbd grading queue (scales cleanly up to 1000+ candidates)
  useEffect(() => {
    setScannedCount(0)
    if (total === 0) return
    const stepSize = Math.max(1, Math.ceil(total / 42))
    const stepMs = Math.max(25, Math.min(70, Math.floor(1100 / Math.ceil(total / stepSize))))
    const timer = window.setInterval(() => {
      setScannedCount((prev) => {
        if (prev >= total) {
          window.clearInterval(timer)
          return total
        }
        return Math.min(total, prev + stepSize)
      })
    }, stepMs)
    return () => window.clearInterval(timer)
  }, [results.room.id, total])

  const isDoneScanning = scannedCount >= total
  const displayedRows = useMemo(() => {
    if (!isDoneScanning) {
      return results.graded_by_sbd.slice(0, scannedCount)
    }
    return sortMode === 'sbd' ? results.graded_by_sbd : results.ranked
  }, [isDoneScanning, scannedCount, sortMode, results])

  const u = results.user
  const exam = results.exam_payload
  const details = u.details

  return (
    <div className="min-h-screen bg-[#E9ECEF] pb-12">
      {/* Top completion bar */}
      <header className="sticky top-0 z-20 bg-white border-b border-slate-300 shadow-sm safe-pt safe-px">
        <div className="max-w-[1440px] mx-auto px-3 sm:px-4 py-2.5 sm:py-3 flex flex-wrap items-center justify-between gap-2.5">
          <div className="min-w-0">
            <div className="text-[11px] sm:text-xs font-semibold text-blue-700 uppercase">
              Kết quả Phòng thi {results.room.room_number} • {results.room.subject} ({results.room.source_exam_id})
            </div>
            <h1 className="text-base sm:text-lg font-bold text-slate-900">
              {isSolo
                ? `Hoàn tất chấm Bài Tập Riêng (${results.room.homework_id || results.room.source_exam_id}) — Đã giải mã đáp án`
                : isDoneScanning
                  ? `Đã hoàn tất chấm ${total}/${total} thí sinh theo thứ tự SBD`
                  : `Đang quét & chấm tuần tự theo SBD: ${scannedCount}/${total} phiếu...`}
            </h1>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            {!isDoneScanning && (
              <button
                type="button"
                onClick={() => setScannedCount(total)}
                className="px-3 py-1.5 text-xs font-semibold rounded border border-slate-300 bg-white hover:bg-slate-100 text-slate-700"
              >
                Hiển thị toàn bộ ngay
              </button>
            )}
            <button
              type="button"
              onClick={onOpenProgress}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold rounded border border-blue-300 bg-blue-50 text-blue-900 hover:bg-blue-100"
            >
              <TrendingUp className="w-4 h-4" />
              <span>Biểu đồ Tiến bộ</span>
            </button>
            <button
              type="button"
              onClick={onBackToLobby}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold rounded bg-slate-900 text-white hover:bg-slate-800"
            >
              <RotateCcw className="w-4 h-4" />
              <span>Tạo phòng thi mới</span>
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-[1440px] mx-auto px-3 sm:px-4 pt-4 sm:pt-5 space-y-4 sm:space-y-5 safe-px safe-pb">
        {/* Progress bar while scanning */}
        {!isDoneScanning && (
          <div className="bg-white border border-slate-300 rounded-md p-4">
            <div className="flex justify-between text-xs font-medium text-slate-700 mb-1.5 tabular-nums">
              <span>Hàng đợi quét OMR & đối chiếu đáp án theo đúng Mã đề của từng SBD</span>
              <span>
                {scannedCount}/{total} ({Math.round((scannedCount / Math.max(1, total)) * 100)}%)
              </span>
            </div>
            <div className="w-full h-2.5 bg-slate-200 rounded-full overflow-hidden">
              <div
                className="h-full bg-blue-700 transition-all duration-75"
                style={{ width: `${(scannedCount / Math.max(1, total)) * 100}%` }}
              />
            </div>
          </div>
        )}

        {/* Executive Score & Report Exports (shown once scanning finishes) */}
        {isDoneScanning && (
          <>
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
              {/* User summary card */}
              <div className="lg:col-span-7 bg-white border border-slate-300 rounded-md p-4">
                <div className="flex flex-wrap items-start justify-between gap-3 border-b border-slate-200 pb-3 mb-3">
                  <div>
                    <div className="text-xs text-slate-500">Thí sinh chính • SBD {u.sbd} • Mã đề {u.ma_de}</div>
                    <div className="text-lg font-bold text-slate-900">{u.full_name || '(Chưa ghi họ tên)'}</div>
                  </div>
                  <div className="text-right">
                    <div className="text-xs text-slate-500">Tổng điểm (thang 10)</div>
                    <div data-testid="user-total-score" className="text-3xl font-extrabold text-blue-800 font-mono tabular-nums">
                      {u.total_score.toFixed(2)}
                    </div>
                  </div>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5 text-center tabular-nums">
                  <div className="p-2.5 rounded bg-slate-50 border border-slate-200">
                    <div className="text-[11px] text-slate-500">Phần I (TN)</div>
                    <div className="text-base font-bold text-slate-900">{u.score_p1.toFixed(2)}đ</div>
                    <div className="text-[11px] text-slate-600">
                      {u.summary.p1_correct}/{u.summary.p1_total} câu
                    </div>
                  </div>
                  <div className="p-2.5 rounded bg-slate-50 border border-slate-200">
                    <div className="text-[11px] text-slate-500">Phần II (Đ/S)</div>
                    <div className="text-base font-bold text-slate-900">{u.score_p2.toFixed(2)}đ</div>
                    <div className="text-[11px] text-slate-600">
                      {u.summary.p2_sub_correct}/{u.summary.p2_sub_total} ý
                    </div>
                  </div>
                  <div className="p-2.5 rounded bg-slate-50 border border-slate-200">
                    <div className="text-[11px] text-slate-500">Phần III (TLN)</div>
                    <div className="text-base font-bold text-slate-900">{u.score_p3.toFixed(2)}đ</div>
                    <div className="text-[11px] text-slate-600">
                      {u.summary.p3_correct}/{u.summary.p3_total} câu
                    </div>
                  </div>
                  <div className="p-2.5 rounded bg-blue-50 border border-blue-200">
                    <div className="text-[11px] text-blue-800">Xếp hạng phòng</div>
                    <div className="text-base font-bold text-blue-900">
                      #{u.rank}/{results.stats.total_candidates}
                    </div>
                    <div className="text-[11px] text-blue-700">Top {results.user_percentile}%</div>
                  </div>
                </div>

                {/* OMR Administrative Audit */}
                <div className="mt-3 pt-3 border-t border-slate-200">
                  {u.omr_warnings.length === 0 ? (
                    <div className="flex items-center gap-2 text-xs text-emerald-800 bg-emerald-50 border border-emerald-200 px-3 py-2 rounded">
                      <CheckCircle2 className="w-4 h-4 shrink-0" />
                      <span>
                        Kiểm định OMR hợp lệ 100%: Mục 7 SBD ({u.omr_sbd_filled}), Mục 8 Mã đề ({u.omr_made_filled}) và định dạng Phần III đúng quy chế.
                      </span>
                    </div>
                  ) : (
                    <div className="text-xs text-amber-900 bg-amber-50 border border-amber-300 px-3 py-2 rounded space-y-1">
                      <div className="font-bold flex items-center gap-1.5">
                        <AlertTriangle className="w-4 h-4 shrink-0 text-amber-700" />
                        <span>Cảnh báo kiểm định OMR ({u.omr_warnings.length} mục):</span>
                      </div>
                      <ul className="list-disc pl-5 space-y-0.5">
                        {u.omr_warnings.map((w, i) => (
                          <li key={i}>{w}</li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              </div>

              {/* Room stats + PDF download panel */}
              <div className="lg:col-span-5 bg-white border border-slate-300 rounded-md p-4 flex flex-col justify-between">
                <div>
                  <div className="text-sm font-bold text-slate-900 mb-2">Thống kê Phòng thi & Báo cáo PDF đã xuất</div>
                  <div className="grid grid-cols-3 sm:grid-cols-5 gap-1.5 text-center text-xs tabular-nums mb-3">
                    <div className="p-2 rounded bg-slate-50 border border-slate-200">
                      <div className="text-[10px] text-slate-500">TB</div>
                      <div className="font-bold">{results.stats.mean.toFixed(2)}</div>
                    </div>
                    <div className="p-2 rounded bg-slate-50 border border-slate-200">
                      <div className="text-[10px] text-slate-500">Trung vị</div>
                      <div className="font-bold">{results.stats.median.toFixed(2)}</div>
                    </div>
                    <div className="p-2 rounded bg-slate-50 border border-slate-200">
                      <div className="text-[10px] text-slate-500">ĐLC</div>
                      <div className="font-bold">{results.stats.stdev.toFixed(2)}</div>
                    </div>
                    <div className="p-2 rounded bg-slate-50 border border-slate-200">
                      <div className="text-[10px] text-slate-500">Cao nhất</div>
                      <div className="font-bold text-emerald-700">{results.stats.max.toFixed(2)}</div>
                    </div>
                    <div className="p-2 rounded bg-slate-50 border border-slate-200">
                      <div className="text-[10px] text-slate-500">Thấp nhất</div>
                      <div className="font-bold text-red-700">{results.stats.min.toFixed(2)}</div>
                    </div>
                  </div>
                </div>

                <div className="space-y-2">
                  {results.reports.room_summary_pdf_url && (
                    <a
                      href={results.reports.room_summary_pdf_url}
                      target="_blank"
                      rel="noreferrer"
                      data-testid="link-room-pdf"
                      className="flex items-center justify-between gap-2 px-3 py-2 rounded border border-blue-300 bg-blue-50 hover:bg-blue-100 text-blue-950 text-xs font-semibold"
                    >
                      <span className="flex items-center gap-2">
                        <FileText className="w-4 h-4 text-blue-700" />
                        <span>PDF Tổng kết Toàn Phòng Thi (100% thí sinh)</span>
                      </span>
                      <Download className="w-4 h-4 shrink-0" />
                    </a>
                  )}
                  {results.reports.user_snapshot_pdf_url && (
                    <a
                      href={results.reports.user_snapshot_pdf_url}
                      target="_blank"
                      rel="noreferrer"
                      data-testid="link-user-pdf"
                      className="flex items-center justify-between gap-2 px-3 py-2 rounded border border-emerald-300 bg-emerald-50 hover:bg-emerald-100 text-emerald-950 text-xs font-semibold"
                    >
                      <span className="flex items-center gap-2">
                        <Award className="w-4 h-4 text-emerald-700" />
                        <span>Báo cáo PDF Cá Nhân + Xu hướng Tiến bộ</span>
                      </span>
                      <Download className="w-4 h-4 shrink-0" />
                    </a>
                  )}
                  {results.exam_reward && (
                    <div className="px-3 py-2 rounded border border-amber-300 bg-amber-50 text-xs text-amber-950 flex flex-wrap items-center justify-between gap-2">
                      <span className="font-semibold">
                        Thưởng hoàn thành ca thi:{' '}
                        <strong className="text-amber-800">+{results.exam_reward.coins_earned} Xu</strong> •{' '}
                        <strong className="text-blue-800">+{results.exam_reward.rp_earned} RP</strong>
                        {results.exam_reward.new_tier.id === 'unranked' && (
                          <span className="ml-1 text-[10px] font-normal text-slate-600">
                            (đạt 100 tổng điểm để lên BXH &amp; nhận RP)
                          </span>
                        )}
                        {results.exam_reward.rank_up && (
                          <span className="ml-1.5 px-1.5 py-0.5 rounded bg-emerald-600 text-white text-[10px] font-bold">
                            {results.exam_reward.old_tier.id === 'unranked'
                              ? `MỞ KHÓA HẠNG ${results.exam_reward.new_tier.name.toUpperCase()}!`
                              : `THĂNG HẠNG ${results.exam_reward.new_tier.name.toUpperCase()}!`}
                          </span>
                        )}
                      </span>
                      {results.exam_reward.daily_cap_reached && (
                        <span className="text-[10px] text-amber-700">
                          (Đã đạt mốc {results.exam_reward.daily_coin_exams_max} bài nhận Xu/ngày)
                        </span>
                      )}
                    </div>
                  )}
                </div>
              </div>
            </div>

            {/* Tabs: Scoreboard vs Post-Exam Review */}
            <div className="flex items-center gap-2 border-b border-slate-300 overflow-x-auto touch-scroll">
              <button
                type="button"
                data-testid="tab-scoreboard"
                onClick={() => setActiveTab('scoreboard')}
                className={`inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 text-xs sm:text-sm font-semibold border-b-2 -mb-px whitespace-nowrap shrink-0 ${
                  activeTab === 'scoreboard'
                    ? 'border-blue-700 text-blue-800 bg-white rounded-t'
                    : 'border-transparent text-slate-600 hover:text-slate-900'
                }`}
              >
                <ListOrdered className="w-4 h-4" />
                <span>Bảng điểm Phòng thi ({total} thí sinh)</span>
              </button>
              <button
                type="button"
                data-testid="tab-review"
                onClick={() => setActiveTab('review')}
                className={`inline-flex items-center gap-1.5 px-3 sm:px-4 py-2 text-xs sm:text-sm font-semibold border-b-2 -mb-px whitespace-nowrap shrink-0 ${
                  activeTab === 'review'
                    ? 'border-blue-700 text-blue-800 bg-white rounded-t'
                    : 'border-transparent text-slate-600 hover:text-slate-900'
                }`}
              >
                <SearchCheck className="w-4 h-4" />
                <span>Soi lỗi Đề + Phiếu OMR + Lời giải chi tiết</span>
              </button>
            </div>
          </>
        )}

        {/* TAB 1: SCOREBOARD */}
        {(activeTab === 'scoreboard' || !isDoneScanning) && (
          <div className="bg-white border border-slate-300 rounded-md overflow-hidden">
            <div className="px-4 py-2.5 border-b border-slate-200 flex flex-wrap items-center justify-between gap-2 bg-slate-50">
              <div className="text-sm font-bold text-slate-900">
                Danh sách Chấm bài {sortMode === 'sbd' ? 'tuần tự theo SBD tăng dần' : 'theo Bảng xếp hạng (Rank)'}
              </div>
              {isDoneScanning && (
                <div className="inline-flex rounded border border-slate-300 overflow-hidden text-xs font-semibold">
                  <button
                    type="button"
                    onClick={() => setSortMode('sbd')}
                    className={`px-3 py-1 ${sortMode === 'sbd' ? 'bg-slate-900 text-white' : 'bg-white text-slate-700'}`}
                  >
                    Theo SBD
                  </button>
                  <button
                    type="button"
                    onClick={() => setSortMode('rank')}
                    className={`px-3 py-1 border-l border-slate-300 ${
                      sortMode === 'rank' ? 'bg-blue-700 text-white' : 'bg-white text-slate-700'
                    }`}
                  >
                    Theo Hạng
                  </button>
                </div>
              )}
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-xs text-left">
                <thead className="bg-slate-900 text-white">
                  <tr>
                    <th className="px-3 py-2 text-center">#</th>
                    <th className="px-3 py-2">SBD</th>
                    <th className="px-3 py-2">Họ và tên</th>
                    <th className="px-3 py-2 text-center">Mã đề</th>
                    <th className="px-3 py-2 text-center">P.I</th>
                    <th className="px-3 py-2 text-center">P.II</th>
                    <th className="px-3 py-2 text-center">P.III</th>
                    <th className="px-3 py-2 text-center">Tổng điểm</th>
                    <th className="px-3 py-2 text-center">Hạng</th>
                    <th className="px-3 py-2">Ghi chú OMR</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-200 tabular-nums">
                  {displayedRows.map((c) => (
                    <tr
                      key={c.sbd}
                      className={
                        c.is_user
                          ? 'bg-amber-50 font-semibold text-amber-950'
                          : 'hover:bg-slate-50 text-slate-800'
                      }
                    >
                      <td className="px-3 py-1.5 text-center font-mono text-slate-500">{c.queue_order}</td>
                      <td className="px-3 py-1.5 font-mono font-bold">{c.sbd}</td>
                      <td className="px-3 py-1.5">
                        {c.full_name || '(Chưa ghi họ tên)'}
                        {c.is_user && (
                          <span className="ml-2 px-1.5 py-0.5 text-[10px] rounded bg-amber-600 text-white font-bold">
                            BẠN
                          </span>
                        )}
                      </td>
                      <td className="px-3 py-1.5 text-center font-mono">{c.ma_de}</td>
                      <td className="px-3 py-1.5 text-center font-mono">{c.score_p1.toFixed(2)}</td>
                      <td className="px-3 py-1.5 text-center font-mono">{c.score_p2.toFixed(2)}</td>
                      <td className="px-3 py-1.5 text-center font-mono">{c.score_p3.toFixed(2)}</td>
                      <td className="px-3 py-1.5 text-center font-mono font-bold text-blue-900">
                        {c.total_score.toFixed(2)}
                      </td>
                      <td className="px-3 py-1.5 text-center font-mono font-bold">#{c.rank}</td>
                      <td className="px-3 py-1.5 text-[11px]">
                        {c.omr_warnings.length > 0 ? (
                          <span className="text-red-700 font-medium">{c.omr_warnings.length} cảnh báo OMR</span>
                        ) : (
                          <span className="text-emerald-700">Hợp lệ</span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* TAB 2: POST-EXAM SIDE-BY-SIDE REVIEW */}
        {isDoneScanning && activeTab === 'review' && details && (
          <div className="grid grid-cols-1 xl:grid-cols-12 gap-4 items-start">
            {/* Left: Question + Correct Answer + Detailed Explanation */}
            <div className="xl:col-span-7 bg-white border border-slate-300 rounded-md p-4 space-y-5">
              <div className="flex items-center justify-between border-b border-slate-200 pb-3">
                <h2 className="text-sm font-bold text-slate-900">Soi lỗi chi tiết từng câu & Lời giải chuẩn</h2>
                <div className="inline-flex rounded border border-slate-300 overflow-hidden text-xs font-semibold">
                  <button
                    type="button"
                    onClick={() => setReviewFilter('all')}
                    className={`px-2.5 py-1 ${reviewFilter === 'all' ? 'bg-slate-900 text-white' : 'bg-white text-slate-700'}`}
                  >
                    Tất cả
                  </button>
                  <button
                    type="button"
                    onClick={() => setReviewFilter('wrong')}
                    className={`px-2.5 py-1 border-l border-slate-300 ${
                      reviewFilter === 'wrong' ? 'bg-red-700 text-white' : 'bg-white text-slate-700'
                    }`}
                  >
                    Chỉ câu sai / thiếu
                  </button>
                </div>
              </div>

              {/* Part I review */}
              <div className="space-y-3">
                <h3 className="text-xs font-bold uppercase text-blue-900">Phần I — Trắc nghiệm 4 lựa chọn</h3>
                {exam.part1.map((q) => {
                  const d = details.part1[String(q.number)]
                  if (!d || (reviewFilter === 'wrong' && d.is_correct)) return null
                  return (
                    <div
                      key={q.id}
                      className={`p-3 rounded border text-sm ${
                        d.is_correct ? 'border-emerald-200 bg-emerald-50/30' : 'border-red-200 bg-red-50/40'
                      }`}
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2 mb-1">
                        <span className="font-bold">
                          Câu {q.number} <span className="text-xs font-normal text-slate-500">[{d.topic} • {d.level}]</span>
                        </span>
                        <span
                          className={`inline-flex items-center gap-1 text-xs font-bold px-2 py-0.5 rounded ${
                            d.is_correct ? 'bg-emerald-100 text-emerald-800' : 'bg-red-100 text-red-800'
                          }`}
                        >
                          {d.is_correct ? <CheckCircle2 className="w-3.5 h-3.5" /> : <XCircle className="w-3.5 h-3.5" />}
                          Bạn tô: {d.selected.join(',') || 'Trống'} | Đáp án: {d.correct} (+{d.points.toFixed(2)}đ)
                        </span>
                      </div>
                      <MathText text={q.stem} className="text-[13.5px] mb-1.5" />
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-1 text-[13px] mb-2">
                        {q.options.map((opt) => {
                          const isKey = opt.label === d.correct
                          const isPicked = d.selected.includes(opt.label)
                          return (
                            <div
                              key={opt.label}
                              className={`px-2 py-1 rounded border flex items-baseline gap-1.5 ${
                                isKey
                                  ? 'bg-emerald-100 border-emerald-400 font-semibold text-emerald-950'
                                  : isPicked
                                    ? 'bg-red-100 border-red-400 text-red-950'
                                    : 'bg-white border-slate-200'
                              }`}
                            >
                              <span className="font-bold">{opt.label}.</span>
                              <MathText text={opt.text} />
                            </div>
                          )
                        })}
                      </div>
                      <div className="text-xs bg-white border border-slate-200 rounded p-2 text-slate-700">
                        <strong className="text-slate-900">Lời giải: </strong>
                        <MathText text={d.explanation} className="inline" />
                      </div>
                    </div>
                  )
                })}
              </div>

              {/* Part II review */}
              <div className="space-y-3">
                <h3 className="text-xs font-bold uppercase text-blue-900">Phần II — Đúng / Sai (Lũy tiến 0,1 / 0,25 / 0,5 / 1,0)</h3>
                {exam.part2.map((q) => {
                  const d = details.part2[String(q.number)]
                  if (!d || (reviewFilter === 'wrong' && d.correct_count === 4)) return null
                  return (
                    <div
                      key={q.id}
                      className={`p-3 rounded border text-sm ${
                        d.correct_count === 4 ? 'border-emerald-200 bg-emerald-50/30' : 'border-amber-300 bg-amber-50/30'
                      }`}
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2 mb-1">
                        <span className="font-bold">Câu {q.number}</span>
                        <span className="text-xs font-bold px-2 py-0.5 rounded bg-slate-900 text-white font-mono">
                          Đúng {d.correct_count}/4 ý (+{d.points.toFixed(2)}đ)
                        </span>
                      </div>
                      <MathText text={q.stem} className="text-[13.5px] mb-2" />
                      <div className="space-y-1.5 mb-2">
                        {q.subitems.map((sub) => {
                          const sd = d.subitems[sub.label]
                          return (
                            <div
                              key={sub.label}
                              className={`px-2.5 py-1.5 rounded border text-[13px] flex flex-wrap items-baseline justify-between gap-2 ${
                                sd.is_correct ? 'bg-emerald-50 border-emerald-300' : 'bg-red-50 border-red-300'
                              }`}
                            >
                              <div className="flex items-baseline gap-1.5 flex-1 min-w-0">
                                <span className="font-bold">{sub.label})</span>
                                <MathText text={sub.text} />
                              </div>
                              <span className="text-[11px] font-mono font-bold shrink-0">
                                Bạn: {sd.selected ?? '_'} | Chuẩn: {sd.correct}
                              </span>
                            </div>
                          )
                        })}
                      </div>
                      <div className="text-xs bg-white border border-slate-200 rounded p-2 text-slate-700">
                        <strong className="text-slate-900">Lời giải: </strong>
                        <MathText text={d.explanation} />
                      </div>
                    </div>
                  )
                })}
              </div>

              {/* Part III review */}
              <div className="space-y-3">
                <h3 className="text-xs font-bold uppercase text-blue-900">Phần III — Trả lời ngắn</h3>
                {exam.part3.map((q) => {
                  const d = details.part3[String(q.number)]
                  if (!d || (reviewFilter === 'wrong' && d.is_correct)) return null
                  return (
                    <div
                      key={q.id}
                      className={`p-3 rounded border text-sm ${
                        d.is_correct ? 'border-emerald-200 bg-emerald-50/30' : 'border-red-200 bg-red-50/40'
                      }`}
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2 mb-1">
                        <span className="font-bold">
                          Câu {q.number} <span className="text-xs font-normal text-slate-500">[{d.topic} • {d.level}]</span>
                        </span>
                        <span
                          className={`text-xs font-bold font-mono px-2 py-0.5 rounded ${
                            d.is_correct ? 'bg-emerald-100 text-emerald-800' : 'bg-red-100 text-red-800'
                          }`}
                        >
                          Bạn điền: {d.input || 'Trống'} | Chuẩn: {d.correct} (+{d.points.toFixed(2)}đ)
                        </span>
                      </div>
                      <MathText text={q.stem} className="text-[13.5px] mb-2" />
                      <div className="text-xs bg-white border border-slate-200 rounded p-2 text-slate-700">
                        <strong className="text-slate-900">Lời giải: </strong>
                        <MathText text={d.explanation} className="inline" />
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>

            {/* Right: Locked OMR sheet highlighted in green/red */}
            <div className="xl:col-span-5 border border-slate-300 rounded-md overflow-hidden h-[540px] sm:h-[620px] xl:h-[82dvh] xl:sticky xl:top-[76px]">
              <OmrSheetPane
                subjectName={exam.subject_name}
                part1Count={exam.part1.length}
                part2Count={exam.part2.length}
                part3Count={exam.part3.length}
                expectedSbd={u.sbd}
                expectedMaDe={u.ma_de}
                omrSbdFilled={u.omr_sbd_filled}
                omrMadeFilled={u.omr_made_filled}
                omrMeta={omrMeta}
                answers={userAnswers}
                locked
                reviewDetails={details}
                onChangeSbdFilled={() => {}}
                onChangeMadeFilled={() => {}}
                onChangeMeta={() => {}}
                onChangeAnswers={() => {}}
              />
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

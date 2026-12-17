import React, { useEffect, useMemo, useState } from 'react'
import { ArrowLeft, Calendar, Download, FolderOpen, RefreshCw, TrendingUp } from 'lucide-react'
import { fetchProgress } from '../api'
import type { ProgressResponse, SubjectCode } from '../types'

interface ProgressDashboardProps {
  onBack: () => void
  onOpenRoomResult?: (roomId: string) => void
}

export const ProgressDashboard: React.FC<ProgressDashboardProps> = ({ onBack, onOpenRoomResult }) => {
  const [data, setData] = useState<ProgressResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [subjectFilter, setSubjectFilter] = useState<'ALL' | SubjectCode>('ALL')

  const load = async () => {
    setLoading(true)
    setError(null)
    try {
      const res = await fetchProgress()
      setData(res)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Không tải được lịch sử tiến bộ')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void load()
  }, [])

  const filteredSnapshots = useMemo(() => {
    if (!data) return []
    if (subjectFilter === 'ALL') return data.snapshots
    return data.snapshots.filter((s) => s.subject === subjectFilter)
  }, [data, subjectFilter])

  const activeSubjectSummary = useMemo(() => {
    if (!data) return null
    if (subjectFilter !== 'ALL') return data.by_subject[subjectFilter] || null
    if (data.snapshots.length === 0) return null
    const scores = data.snapshots.map((s) => s.total_score)
    let p1c = 0, p1t = 0, p2c = 0, p2t = 0, p3c = 0, p3t = 0
    const topicMap: Record<string, { code: string; name: string; correct: number; total: number; history: number[] }> = {}
    for (const s of data.snapshots) {
      p1c += s.summary?.p1_correct ?? 0
      p1t += s.summary?.p1_total ?? 0
      p2c += s.summary?.p2_sub_correct ?? 0
      p2t += s.summary?.p2_sub_total ?? 0
      p3c += s.summary?.p3_correct ?? 0
      p3t += s.summary?.p3_total ?? 0
      for (const [k, tv] of Object.entries(s.topic_accuracy || {})) {
        const key = `${s.subject}:${k}`
        if (!topicMap[key]) {
          topicMap[key] = { code: `${s.subject} ${k}`, name: tv.name, correct: 0, total: 0, history: [] }
        }
        topicMap[key].correct += tv.correct
        topicMap[key].total += tv.total
        topicMap[key].history.push(tv.accuracy)
      }
    }
    return {
      attempts: data.snapshots.length,
      avg_score: Number((scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(2)),
      best_score: Math.max(...scores),
      latest_score: scores[scores.length - 1],
      score_delta: scores.length >= 2 ? Number((scores[scores.length - 1] - scores[0]).toFixed(2)) : 0,
      part_accuracy: {
        part1: p1t ? Number(((p1c / p1t) * 100).toFixed(1)) : 0,
        part2: p2t ? Number(((p2c / p2t) * 100).toFixed(1)) : 0,
        part3: p3t ? Number(((p3c / p3t) * 100).toFixed(1)) : 0,
      },
      topics: Object.values(topicMap).map((t) => ({
        code: t.code,
        name: t.name,
        correct: t.correct,
        total: t.total,
        accuracy: t.total ? Number(((t.correct / t.total) * 100).toFixed(1)) : 0,
        delta: t.history.length >= 2 ? Number((t.history[t.history.length - 1] - t.history[0]).toFixed(1)) : 0,
      })),
    }
  }, [data, subjectFilter])

  // svg line chart coordinates
  const chartGeom = useMemo(() => {
    const pts = filteredSnapshots.slice(-15)
    const w = 680
    const h = 225
    const padL = 46
    const padR = 52
    const padT = 20
    const padB = 34
    const innerW = w - padL - padR
    const innerH = h - padT - padB

    const coords = pts.map((p, idx) => {
      const x = pts.length === 1 ? padL + innerW / 2 : padL + (idx / (pts.length - 1)) * innerW
      const yUser = padT + innerH * (1 - Math.min(10, Math.max(0, p.total_score)) / 10)
      const yMean = padT + innerH * (1 - Math.min(10, Math.max(0, p.room_mean ?? 0)) / 10)
      return { x, yUser, yMean, snap: p }
    })

    const userPath = coords.map((c, i) => `${i === 0 ? 'M' : 'L'} ${c.x.toFixed(1)} ${c.yUser.toFixed(1)}`).join(' ')
    const meanPath = coords.map((c, i) => `${i === 0 ? 'M' : 'L'} ${c.x.toFixed(1)} ${c.yMean.toFixed(1)}`).join(' ')
    return { w, h, padL, padR, padT, padB, innerW, innerH, coords, userPath, meanPath }
  }, [filteredSnapshots])

  return (
    <div className="min-h-app-dvh bg-[#E9ECEF] pb-10 sm:pb-12 safe-pb">
      <header className="bg-white border-b border-slate-300 sticky top-0 z-20 safe-pt safe-px">
        <div className="max-w-[1320px] mx-auto px-3 sm:px-4 py-2.5 sm:py-3 flex flex-wrap items-center justify-between gap-2.5">
          <div className="flex items-start gap-3 min-w-0">
            <button
              type="button"
              onClick={onBack}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded border border-slate-300 text-xs font-semibold text-slate-700 hover:bg-slate-100 shrink-0"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>Quay lại</span>
            </button>
            <div className="min-w-0">
              <h1 className="text-sm sm:text-base font-bold text-slate-900 flex items-center gap-1.5 break-words">
                <TrendingUp className="w-4 h-4 text-blue-700 shrink-0" />
                <span>Thống kê Tiến bộ Cá nhân</span>
              </h1>
              <p className="text-xs text-slate-500">
                Tổng hợp tự động lịch sử luyện thi, độ chính xác từng phần và tiến độ theo chuyên đề
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2">
            <div className="inline-flex rounded border border-slate-300 overflow-hidden text-xs font-semibold">
              {(['ALL', 'T12', 'VL12'] as const).map((code) => (
                <button
                  key={code}
                  type="button"
                  onClick={() => setSubjectFilter(code)}
                  className={`px-3 py-1.5 border-r last:border-r-0 border-slate-300 ${
                    subjectFilter === code ? 'bg-slate-900 text-white' : 'bg-white text-slate-700 hover:bg-slate-100'
                  }`}
                >
                  {code === 'ALL' ? 'Tất cả môn' : code === 'T12' ? 'Toán 12' : 'Vật lý 12'}
                </button>
              ))}
            </div>
            <button
              type="button"
              onClick={() => void load()}
              className="p-1.5 rounded border border-slate-300 bg-white hover:bg-slate-100 text-slate-700"
              title="Làm mới dữ liệu"
            >
              <RefreshCw className="w-4 h-4" />
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-[1320px] mx-auto px-3 sm:px-4 pt-4 sm:pt-5 space-y-4 sm:space-y-5 safe-px">
        {loading && <div className="bg-white border border-slate-300 rounded-md p-6 text-sm text-slate-600">Đang tải lịch sử luyện thi...</div>}
        {error && <div className="bg-red-50 border border-red-300 rounded-md p-4 text-sm text-red-800">{error}</div>}

        {!loading && data && filteredSnapshots.length === 0 && (
          <div className="bg-white border border-slate-300 rounded-md p-8 text-center space-y-2">
            <FolderOpen className="w-8 h-8 text-slate-400 mx-auto" />
            <div className="font-bold text-slate-900">Chưa có bài thi nào cho bộ lọc này</div>
            <p className="text-xs text-slate-600">
              Hoàn tất một ca thi thử để hệ thống tự động lưu báo cáo PDF và cập nhật biểu đồ tiến bộ.
            </p>
          </div>
        )}

        {!loading && data && filteredSnapshots.length > 0 && (
          <>
            {/* Trend chart + Part I/II/III accuracy */}
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
              <div className="lg:col-span-8 bg-white border border-slate-300 rounded-md p-4">
                <div className="flex items-center justify-between mb-2">
                  <h2 className="text-sm font-bold text-slate-900">Biểu đồ Biến thiên Điểm số theo Thời gian</h2>
                  <div className="flex items-center gap-3 text-[11px]">
                    <span className="inline-flex items-center gap-1">
                      <span className="w-3 h-0.5 bg-blue-700 inline-block" /> Điểm của bạn
                    </span>
                    <span className="inline-flex items-center gap-1 text-slate-500">
                      <span className="w-3 h-0.5 border-t border-dashed border-slate-500 inline-block" /> Trung bình phòng
                    </span>
                  </div>
                </div>

                <svg viewBox={`0 0 ${chartGeom.w} ${chartGeom.h}`} className="w-full h-auto">
                  {[0, 2, 4, 6, 8, 10].map((tick) => {
                    const y = chartGeom.padT + chartGeom.innerH * (1 - tick / 10)
                    return (
                      <g key={tick}>
                        <line
                          x1={chartGeom.padL}
                          y1={y}
                          x2={chartGeom.w - chartGeom.padR}
                          y2={y}
                          stroke="#E2E8F0"
                          strokeDasharray="3 3"
                        />
                        <text x={chartGeom.padL - 8} y={y + 3} textAnchor="end" fontSize="10" fill="#64748B">
                          {tick}
                        </text>
                      </g>
                    )
                  })}

                  {chartGeom.coords.length > 1 && (
                    <>
                      <path d={chartGeom.meanPath} fill="none" stroke="#94A3B8" strokeWidth="1.5" strokeDasharray="4 4" />
                      <path d={chartGeom.userPath} fill="none" stroke="#1D4ED8" strokeWidth="2.5" />
                    </>
                  )}

                  {chartGeom.coords.map((c, idx) => (
                    <g key={idx}>
                      <circle cx={c.x} cy={c.yUser} r="4.5" fill="#1D4ED8" stroke="#FFFFFF" strokeWidth="1.5" />
                      <text x={c.x} y={c.yUser - 8} textAnchor="middle" fontSize="10" fontWeight="bold" fill="#1E3A8A">
                        {c.snap.total_score.toFixed(2)}
                      </text>
                      <text
                        x={c.x}
                        y={chartGeom.h - 10}
                        textAnchor="middle"
                        fontSize="9.5"
                        fill="#475569"
                      >
                        {c.snap.date_path.slice(5)} ({c.snap.subject})
                      </text>
                    </g>
                  ))}
                </svg>
              </div>

              <div className="lg:col-span-4 bg-white border border-slate-300 rounded-md p-4 space-y-3">
                <h2 className="text-sm font-bold text-slate-900">Độ chính xác từng Phần</h2>
                {activeSubjectSummary && (
                  <>
                    <div className="grid grid-cols-3 gap-2 text-center tabular-nums">
                      <div className="p-2 rounded bg-slate-50 border border-slate-200">
                        <div className="text-[10px] text-slate-500">Số ca thi</div>
                        <div className="text-base font-bold">{activeSubjectSummary.attempts}</div>
                      </div>
                      <div className="p-2 rounded bg-slate-50 border border-slate-200">
                        <div className="text-[10px] text-slate-500">Điểm TB</div>
                        <div className="text-base font-bold text-blue-800">{activeSubjectSummary.avg_score.toFixed(2)}</div>
                      </div>
                      <div className="p-2 rounded bg-slate-50 border border-slate-200">
                        <div className="text-[10px] text-slate-500">Cao nhất</div>
                        <div className="text-base font-bold text-emerald-700">{activeSubjectSummary.best_score.toFixed(2)}</div>
                      </div>
                    </div>

                    {(
                      [
                        ['Phần I (TN 4 lựa chọn)', activeSubjectSummary.part_accuracy.part1],
                        ['Phần II (Đúng / Sai)', activeSubjectSummary.part_accuracy.part2],
                        ['Phần III (Trả lời ngắn)', activeSubjectSummary.part_accuracy.part3],
                      ] as const
                    ).map(([label, pct]) => (
                      <div key={label} className="space-y-1">
                        <div className="flex justify-between text-xs">
                          <span className="font-medium text-slate-700">{label}</span>
                          <span className="font-mono font-bold tabular-nums">{pct.toFixed(1)}%</span>
                        </div>
                        <div className="w-full h-2 bg-slate-200 rounded-full overflow-hidden">
                          <div
                            className={`h-full ${pct >= 75 ? 'bg-emerald-600' : pct >= 50 ? 'bg-blue-600' : 'bg-amber-600'}`}
                            style={{ width: `${Math.min(100, pct)}%` }}
                          />
                        </div>
                      </div>
                    ))}
                  </>
                )}
              </div>
            </div>

            {/* Topic matrix mastery */}
            {activeSubjectSummary && activeSubjectSummary.topics.length > 0 && (
              <div className="bg-white border border-slate-300 rounded-md p-4">
                <h2 className="text-sm font-bold text-slate-900 mb-3">
                  Tỉ lệ chính xác &amp; Cải thiện theo Chuyên đề Ma trận ({subjectFilter === 'ALL' ? 'Tổng hợp' : subjectFilter})
                </h2>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                  {activeSubjectSummary.topics.map((t) => (
                    <div key={t.code} className="p-2.5 rounded border border-slate-200 bg-slate-50/70">
                      <div className="flex items-center justify-between text-xs mb-1">
                        <span className="font-semibold text-slate-800 truncate pr-2">
                          <span className="font-mono text-blue-800 mr-1.5">{t.code}</span>
                          {t.name}
                        </span>
                        <span className="font-mono font-bold shrink-0 tabular-nums">
                          {t.accuracy.toFixed(1)}% ({t.correct}/{t.total})
                          {t.delta !== 0 && (
                            <span className={`ml-1.5 ${t.delta > 0 ? 'text-emerald-700' : 'text-red-700'}`}>
                              {t.delta > 0 ? `+${t.delta}%` : `${t.delta}%`}
                            </span>
                          )}
                        </span>
                      </div>
                      <div className="w-full h-2 bg-slate-200 rounded-full overflow-hidden">
                        <div
                          className={`h-full ${
                            t.accuracy >= 75 ? 'bg-emerald-600' : t.accuracy >= 50 ? 'bg-amber-500' : 'bg-red-600'
                          }`}
                          style={{ width: `${Math.min(100, t.accuracy)}%` }}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Snapshots archive table */}
            <div className="bg-white border border-slate-300 rounded-md overflow-hidden">
              <div className="px-4 py-2.5 bg-slate-50 border-b border-slate-200 text-sm font-bold text-slate-900 flex items-center gap-2">
                <Calendar className="w-4 h-4 text-slate-600" />
                <span>Lịch sử các Ca thi đã Hoàn tất ({filteredSnapshots.length} bài thi)</span>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-xs text-left">
                  <thead className="bg-slate-900 text-white">
                    <tr>
                      <th className="px-3 py-2">Ngày thi</th>
                      <th className="px-3 py-2">Môn / Đề gốc</th>
                      <th className="px-3 py-2 text-center">SBD / Mã đề</th>
                      <th className="px-3 py-2 text-center">P.I / P.II / P.III</th>
                      <th className="px-3 py-2 text-center">Tổng điểm</th>
                      <th className="px-3 py-2 text-center">Hạng</th>
                      <th className="px-3 py-2 text-right">Báo cáo</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-200 tabular-nums">
                    {[...filteredSnapshots].reverse().map((s) => (
                      <tr key={`${s.room_id}-${s.generated_at}`} className="hover:bg-slate-50">
                        <td className="px-3 py-2 font-mono text-slate-700">
                          <div>{s.date_path.split('/').reverse().join('/')}</div>
                          <div className="text-[10px] text-slate-400">{s.generated_at.slice(11)}</div>
                        </td>
                        <td className="px-3 py-2">
                          <span className="font-bold text-slate-900">{s.subject}</span>
                          <span className="text-slate-500 ml-1.5">({s.source_exam_id})</span>
                        </td>
                        <td className="px-3 py-2 text-center font-mono">
                          {s.sbd} / <strong>{s.ma_de}</strong>
                        </td>
                        <td className="px-3 py-2 text-center font-mono">
                          {s.score_p1.toFixed(2)} / {s.score_p2.toFixed(2)} / {s.score_p3.toFixed(2)}
                        </td>
                        <td className="px-3 py-2 text-center font-mono font-bold text-blue-900">
                          {s.total_score.toFixed(2)}
                        </td>
                        <td className="px-3 py-2 text-center font-mono">
                          #{s.rank}/{s.total_candidates} (Top {s.percentile}%)
                        </td>
                        <td className="px-3 py-2 text-right space-x-2">
                          {onOpenRoomResult && (
                            <button
                              type="button"
                              onClick={() => onOpenRoomResult(s.room_id)}
                              className="text-blue-700 hover:underline font-semibold"
                            >
                              Xem phòng
                            </button>
                          )}
                          {s.pdf_url && (
                            <a
                              href={s.pdf_url}
                              target="_blank"
                              rel="noreferrer"
                              className="inline-flex items-center gap-1 px-2 py-1 rounded bg-emerald-50 border border-emerald-300 text-emerald-900 hover:bg-emerald-100 font-semibold"
                            >
                              <Download className="w-3 h-3" /> PDF
                            </a>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </>
        )}
      </main>
    </div>
  )
}

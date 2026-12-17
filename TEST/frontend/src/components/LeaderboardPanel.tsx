import React, { useMemo, useState } from 'react'
import { Award, Clock, Coins, Crown, Info, RefreshCw, Trophy, X } from 'lucide-react'
import type { LeaderboardEntry, LeaderboardResponse } from '../types'
import { RankBadge } from './RankBadge'
import { StreakFlame } from './StreakFlame'

interface LeaderboardPanelProps {
  data: LeaderboardResponse | null
  activeCategory: string
  onChangeCategory: (cat: string) => void
  onRefresh?: () => void
}

function formatCountdown(secs: number): string {
  const s = Math.max(0, secs)
  const d = Math.floor(s / 86400)
  const h = Math.floor((s % 86400) / 3600)
  if (d > 0) return `${d} ngày ${h} giờ`
  const m = Math.floor((s % 3600) / 60)
  return `${h} giờ ${m} phút`
}

function formatMetric(cat: string, item: LeaderboardEntry): string {
  switch (cat) {
    case 'rank_points':
      return `${item.rank_points} RP`
    case 'total_points':
      return `${item.total_points.toFixed(1)}đ`
    case 'exams_completed':
      return `${item.exams_completed} đề`
    case 'study_minutes': {
      const m = Math.round(item.study_minutes)
      if (m >= 60) return `${Math.floor(m / 60)}g${m % 60}p`
      return `${m} phút`
    }
    case 'avg_score':
      return item.exams_completed > 0 ? `${item.avg_score.toFixed(2)}đ` : '—'
    case 'current_streak':
      return `${item.current_streak} ngày`
    case 'high_score_count':
      return `${item.high_score_count} lần`
    case 'omr_clean_count':
      return `${item.omr_clean_count} phiếu`
    default:
      return `${item.metric_value}`
  }
}

export const LeaderboardPanel: React.FC<LeaderboardPanelProps> = ({
  data,
  activeCategory,
  onChangeCategory,
  onRefresh,
}) => {
  const [modalOpen, setModalOpen] = useState(false)

  const topEntries = useMemo(() => (data?.entries ?? []).slice(0, 7), [data])
  const userInTop = topEntries.some((e) => e.is_current_user)
  const pinnedUser = !userInTop ? data?.current_user_entry ?? null : null
  const activeCatMeta = data?.categories.find((c) => c.id === activeCategory)

  const mult = data?.season.multiplier ?? 1
  const multBadgeCls =
    mult >= 8
      ? 'bg-red-600 text-white'
      : mult >= 5
        ? 'bg-purple-700 text-white'
        : mult >= 2
          ? 'bg-amber-500 text-slate-950'
          : 'bg-slate-800 text-white'

  return (
    <section
      data-testid="leaderboard-panel"
      className="bg-white border border-slate-300 rounded-md p-4 shadow-sm space-y-3"
    >
      {/* Header */}
      <div className="flex items-center justify-between border-b border-slate-200 pb-2.5 gap-2">
        <div className="min-w-0">
          <h2 className="text-sm font-bold text-slate-900 flex items-center gap-1.5">
            <Trophy className="w-4 h-4 text-amber-600 shrink-0" />
            <span>Bảng Xếp Hạng Tuần</span>
          </h2>
          {data && (
            <div className="flex items-center gap-1.5 text-[10px] text-emerald-700 font-semibold mt-0.5">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 inline-block" />
              <span>
                Thời gian thực • {data.total_real_users ?? data.entries.length} thí sinh thật
              </span>
            </div>
          )}
        </div>
        <div className="flex items-center gap-1.5 shrink-0">
          {onRefresh && (
            <button
              type="button"
              data-testid="btn-refresh-leaderboard"
              onClick={onRefresh}
              title="Cập nhật bảng xếp hạng ngay"
              className="p-1 rounded border border-slate-200 hover:bg-slate-100 text-slate-600"
            >
              <RefreshCw className="w-3.5 h-3.5" />
            </button>
          )}
          <button
            type="button"
            data-testid="btn-leaderboard-details"
            onClick={() => setModalOpen(true)}
            className="inline-flex items-center gap-1 text-[11px] font-semibold text-blue-700 hover:underline"
          >
            <Info className="w-3.5 h-3.5" />
            <span>Hạng &amp; Thưởng Xu</span>
          </button>
        </div>
      </div>

      {/* Weekly multiplier + payout countdown strip */}
      {data && (
        <div className="rounded border border-amber-300 bg-amber-50/90 px-2.5 py-2 flex flex-wrap items-center justify-between gap-2 text-[11px]">
          <div className="flex items-center gap-1.5 font-bold text-amber-950">
            <span
              data-testid="weekly-multiplier-badge"
              className={`px-1.5 py-0.5 rounded font-mono text-[10px] font-extrabold ${multBadgeCls}`}
            >
              ×{mult} XU
            </span>
            <span>{data.season.multiplier_label}</span>
          </div>
          <div className="flex items-center gap-1 text-amber-900 font-mono">
            <Clock className="w-3 h-3" />
            <span>Phát thưởng: {formatCountdown(data.season.seconds_until_payout)}</span>
          </div>
        </div>
      )}

      {/* 8 Leaderboard Category Tabs */}
      {data && (
        <div className="flex flex-wrap gap-1" role="tablist" aria-label="Danh mục bảng xếp hạng">
          {data.categories.map((cat) => (
            <button
              key={cat.id}
              type="button"
              role="tab"
              aria-selected={activeCategory === cat.id}
              data-testid={`lb-tab-${cat.id}`}
              onClick={() => onChangeCategory(cat.id)}
              title={cat.desc}
              className={`px-2 py-1 rounded text-[11px] font-semibold border transition-colors ${
                activeCategory === cat.id
                  ? 'bg-slate-900 text-white border-slate-900'
                  : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
              }`}
            >
              {cat.label}
            </button>
          ))}
        </div>
      )}

      {activeCatMeta && (
        <p className="text-[11px] text-slate-500">{activeCatMeta.desc}</p>
      )}

      {/* Top rows */}
      {!data ? (
        <div className="py-5 text-center text-xs text-slate-500">Đang tải bảng xếp hạng...</div>
      ) : topEntries.length === 0 ? (
        <div className="py-5 text-center text-xs text-slate-500">
          Chưa có thí sinh nào trên bảng xếp hạng. Hãy hoàn thành ca thi đầu tiên để lên bảng!
        </div>
      ) : (
        <div className="space-y-1.5">
          {topEntries.map((item) => (
            <div
              key={item.id}
              className={`px-2.5 py-1.5 rounded border flex items-center justify-between gap-2 text-xs ${
                item.is_current_user
                  ? 'border-blue-500 bg-blue-50/90 ring-1 ring-blue-300'
                  : item.position === 1
                    ? 'border-amber-300 bg-amber-50/50'
                    : 'border-slate-200 bg-slate-50/60'
              }`}
            >
              <div className="flex items-center gap-2 min-w-0">
                <span
                  className={`w-5 text-center font-mono font-extrabold text-[11px] shrink-0 ${
                    item.position === 1
                      ? 'text-amber-600'
                      : item.position === 2
                        ? 'text-slate-500'
                        : item.position === 3
                          ? 'text-amber-800'
                          : 'text-slate-400'
                  }`}
                >
                  {item.position === 1 ? <Crown className="w-3.5 h-3.5 mx-auto text-amber-500" /> : `#${item.position}`}
                </span>
                <RankBadge tierId={item.rank_tier.id} size={22} title={item.rank_tier.name} className="shrink-0" />
                <div className="min-w-0">
                  <div className="font-bold text-slate-900 truncate flex items-center gap-1">
                    <span className="truncate">{item.display_name}</span>
                    {item.is_current_user && (
                      <span className="px-1 py-0.2 rounded bg-blue-700 text-white text-[9px] font-bold shrink-0">
                        BẠN
                      </span>
                    )}
                  </div>
                  <div className="text-[10px] text-slate-500 flex items-center gap-1.5">
                    <span style={{ color: item.rank_tier.color }} className="font-semibold">
                      {item.rank_tier.name}
                    </span>
                    <span>•</span>
                    <span className="inline-flex items-center gap-0.5 text-amber-700 font-mono">
                      +{item.projected_weekly_coins} Xu/tuần
                    </span>
                  </div>
                </div>
              </div>

              <div className="text-right shrink-0 flex items-center gap-1">
                {activeCategory === 'current_streak' && (
                  <StreakFlame stage={item.flame.stage} streak={item.current_streak} size={18} />
                )}
                <span className="font-mono font-bold text-slate-900 tabular-nums">
                  {formatMetric(activeCategory, item)}
                </span>
              </div>
            </div>
          ))}

          {/* Pinned current user row if outside top 7 */}
          {pinnedUser && (
            <div className="pt-1.5 mt-1.5 border-t border-dashed border-slate-300">
              <div className="px-2.5 py-1.5 rounded border border-blue-500 bg-blue-50 flex items-center justify-between gap-2 text-xs">
                <div className="flex items-center gap-2 min-w-0">
                  <span className="w-6 text-center font-mono font-bold text-blue-800 text-[11px] shrink-0">
                    #{pinnedUser.position}
                  </span>
                  <RankBadge tierId={pinnedUser.rank_tier.id} size={22} title={pinnedUser.rank_tier.name} />
                  <div className="min-w-0">
                    <div className="font-bold text-blue-950 truncate">
                      {pinnedUser.display_name}{' '}
                      <span className="px-1 rounded bg-blue-700 text-white text-[9px]">BẠN</span>
                    </div>
                    <div className="text-[10px] text-blue-800">
                      {pinnedUser.rank_tier.name} • Dự kiến +{pinnedUser.projected_weekly_coins} Xu cuối tuần
                    </div>
                  </div>
                </div>
                <span className="font-mono font-bold text-blue-950 tabular-nums shrink-0">
                  {formatMetric(activeCategory, pinnedUser)}
                </span>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Full Leaderboard + Rank Tier Guide + Weekly Coin Rules Modal */}
      {modalOpen && data && (
        <div className="fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-2.5 sm:p-4 safe-pt safe-pb">
          <div className="bg-white border border-slate-300 rounded-lg max-w-3xl w-full max-h-[90dvh] flex flex-col shadow-xl overflow-hidden">
            <div className="px-5 py-3.5 border-b border-slate-200 flex items-center justify-between bg-slate-50">
              <div className="flex items-center gap-2">
                <Trophy className="w-5 h-5 text-amber-600" />
                <div>
                  <h3 className="text-sm font-bold text-slate-900">
                    Hệ thống Bậc Hạng &amp; Cơ cấu Phát thưởng Xu Tuần ({data.season.week_key})
                  </h3>
                  <p className="text-[11px] text-slate-600">
                    Tuần này quay trúng <strong>{data.season.multiplier_label}</strong> • Tự động gửi vào Hộp thư khi kết thúc tuần
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setModalOpen(false)}
                className="p-1.5 rounded hover:bg-slate-200 text-slate-600"
                aria-label="Đóng"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="p-3.5 sm:p-5 overflow-y-auto touch-scroll space-y-5 text-xs">
              {/* 8 Competitive Rank Tiers */}
              <div>
                <h4 className="font-bold text-slate-900 mb-2 flex items-center gap-1.5">
                  <Award className="w-4 h-4 text-blue-700" />
                  <span>8 Bậc Hạng Chuẩn Thi Đấu &amp; Phụ cấp Xu Tuần</span>
                </h4>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                  {data.rank_tiers.map((t) => (
                    <div
                      key={t.id}
                      className="p-2.5 rounded border border-slate-200 bg-slate-50/70 flex flex-col items-center text-center gap-1"
                    >
                      <RankBadge tierId={t.id} size={36} title={t.name} />
                      <div className="font-bold text-slate-900">{t.name}</div>
                      <div className="text-[10px] font-mono text-slate-500">
                        {t.en} • ≥ {t.min_rp} RP
                      </div>
                      <div className="text-[10px] font-semibold text-amber-700">
                        Phụ cấp: +{t.stipend} Xu/tuần
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Weekly Payout Table with anti-inflation explanation */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="border border-slate-200 rounded p-3">
                  <h4 className="font-bold text-slate-900 mb-2 flex items-center gap-1.5">
                    <Coins className="w-4 h-4 text-amber-600" />
                    <span>Thưởng Thứ hạng Tuần (Đang áp dụng ×{mult})</span>
                  </h4>
                  <table className="w-full text-[11px] tabular-nums">
                    <thead>
                      <tr className="border-b border-slate-200 text-slate-500">
                        <th className="py-1 text-left">Thứ hạng</th>
                        <th className="py-1 text-right">Xu gốc</th>
                        <th className="py-1 text-right">Tuần này (×{mult})</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-100">
                      {data.weekly_payout_table.map((row, idx) => (
                        <tr key={idx}>
                          <td className="py-1 font-semibold text-slate-800">
                            {row.to_rank
                              ? row.from_rank === row.to_rank
                                ? `Hạng #${row.from_rank}`
                                : `Hạng #${row.from_rank} – #${row.to_rank}`
                              : `Hạng #${row.from_rank}+ (có thi)`}
                          </td>
                          <td className="py-1 text-right font-mono text-slate-600">{row.base_coins} Xu</td>
                          <td className="py-1 text-right font-mono font-bold text-amber-700">
                            +{row.boosted_coins} Xu
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>

                <div className="border border-slate-200 rounded p-3 bg-slate-50/70 space-y-2">
                  <h4 className="font-bold text-slate-900">Cơ chế Cân bằng &amp; Chống Lạm phát Xu</h4>
                  <ul className="list-disc pl-4 space-y-1 text-[11px] text-slate-700">
                    <li>
                      Mỗi đầu tuần mới, hệ thống quay ngẫu nhiên hệ số thưởng theo phân phối hiếm: <strong>×1 (40%)</strong>,{' '}
                      <strong>×2 (28%)</strong>, <strong>×3 (16%)</strong>, <strong>×5 (10%)</strong>,{' '}
                      <strong>×8 (4%)</strong>, và <strong>Jackpot ×10 (2%)</strong>.
                    </li>
                    <li>
                      Hệ số nhân chỉ áp dụng cho <strong>Xu thứ hạng gốc</strong>; phụ cấp bậc hạng giữ mức cố định để tránh lạm phát ở bậc cao.
                    </li>
                    <li>
                      Luyện thi mỗi ngày được cộng tối đa <strong>4 bài nhận Xu/ngày</strong> (chống spam nộp bài trắng).
                    </li>
                    <li>
                      Điểm danh Hộp thư xoay vòng 7 ngày cố định (<strong>10 → 40 Xu</strong>, tổng 143 Xu/tuần) + thưởng cột mốc chuỗi lớn.
                    </li>
                  </ul>
                </div>
              </div>

              {/* Complete Leaderboard Table */}
              <div>
                <h4 className="font-bold text-slate-900 mb-2">
                  Toàn bộ Bảng Xếp hạng — {activeCatMeta?.label} ({data.entries.length} thí sinh)
                </h4>
                <div className="border border-slate-200 rounded overflow-x-auto touch-scroll">
                  <table className="w-full text-[11px] tabular-nums">
                    <thead className="bg-slate-900 text-white">
                      <tr>
                        <th className="px-2.5 py-1.5 text-center">#</th>
                        <th className="px-2.5 py-1.5 text-left">Thí sinh</th>
                        <th className="px-2.5 py-1.5 text-left">Bậc Hạng</th>
                        <th className="px-2.5 py-1.5 text-right">{activeCatMeta?.label}</th>
                        <th className="px-2.5 py-1.5 text-right">Dự kiến Xu tuần</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-200">
                      {data.entries.map((item) => (
                        <tr key={item.id} className={item.is_current_user ? 'bg-blue-50 font-bold' : 'bg-white'}>
                          <td className="px-2.5 py-1.5 text-center font-mono">#{item.position}</td>
                          <td className="px-2.5 py-1.5">
                            {item.display_name}
                            {item.is_current_user && (
                              <span className="ml-1.5 px-1 rounded bg-blue-700 text-white text-[9px]">BẠN</span>
                            )}
                          </td>
                          <td className="px-2.5 py-1.5">
                            <span className="inline-flex items-center gap-1">
                              <RankBadge tierId={item.rank_tier.id} size={18} />
                              <span>{item.rank_tier.name}</span>
                            </span>
                          </td>
                          <td className="px-2.5 py-1.5 text-right font-mono font-semibold">
                            {formatMetric(activeCategory, item)}
                          </td>
                          <td className="px-2.5 py-1.5 text-right font-mono text-amber-700 font-semibold">
                            +{item.projected_weekly_coins} Xu
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </section>
  )
}

import React, { useEffect, useState } from 'react'
import {
  Activity,
  Award,
  BookOpen,
  Calendar,
  CheckCircle2,
  Clock,
  Coins,
  KeyRound,
  Lock,
  Save,
  Settings,
  Shield,
  Target,
  Trophy,
  User,
  X,
} from 'lucide-react'
import { changeAccountPassword, fetchProfileDetail, patchUserProfile } from '../api'
import type { ProfileDetailResponse, SubjectCode, UserProfile } from '../types'
import { formatCompactNumber, formatExactNumber, formatStudyDuration } from '../utils/formatNumber'
import type { ProfileTabId } from './ProfileMenu'
import { RankBadge } from './RankBadge'
import { StreakFlame } from './StreakFlame'

interface ProfileModalProps {
  initialTab: ProfileTabId
  user: UserProfile
  onClose: () => void
  onUserUpdated: (user: UserProfile) => void
}

const EVENT_LABELS: Record<string, string> = {
  register: 'Đăng ký tài khoản',
  login: 'Đăng nhập hệ thống',
  submit_exam: 'Hoàn thành bài thi',
  claim_mail: 'Nhận quà Hộp thư',
  unlock_exam: 'Mở khóa gói đề',
  transfer_coins: 'Chuyển Xu',
  profile_update: 'Cập nhật hồ sơ & cài đặt',
  change_password: 'Đổi mật khẩu',
  weekly_payout: 'Nhận thưởng BXH tuần',
}

export const ProfileModal: React.FC<ProfileModalProps> = ({
  initialTab,
  user,
  onClose,
  onUserUpdated,
}) => {
  const [tab, setTab] = useState<ProfileTabId>(initialTab)
  const [detail, setDetail] = useState<ProfileDetailResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [loadError, setLoadError] = useState<string | null>(null)

  // settings form state
  const prof = (detail?.user.profile || user.profile || {}) as Record<string, unknown>
  const [displayName, setDisplayName] = useState(user.display_name)
  const [bio, setBio] = useState(String(prof.bio || ''))
  const [targetScore, setTargetScore] = useState(String(prof.target_score || '9.0'))
  const [defaultSubject, setDefaultSubject] = useState<SubjectCode>(
    prof.default_subject === 'VL12' ? 'VL12' : 'T12'
  )
  const [defaultSolo, setDefaultSolo] = useState(Boolean(prof.default_solo_mode))
  const [defaultShuffle, setDefaultShuffle] = useState(Boolean(prof.default_shuffle))
  const [defaultMutate, setDefaultMutate] = useState(Boolean(prof.default_mutate))
  const [savingSettings, setSavingSettings] = useState(false)
  const [settingsMsg, setSettingsMsg] = useState<string | null>(null)
  const [settingsErr, setSettingsErr] = useState<string | null>(null)

  // password form state
  const [curPassword, setCurPassword] = useState('')
  const [newPassword, setNewPassword] = useState('')
  const [confirmPassword, setConfirmPassword] = useState('')
  const [savingPassword, setSavingPassword] = useState(false)
  const [passwordMsg, setPasswordMsg] = useState<string | null>(null)
  const [passwordErr, setPasswordErr] = useState<string | null>(null)

  useEffect(() => {
    setTab(initialTab)
  }, [initialTab])

  useEffect(() => {
    let active = true
    setLoading(true)
    setLoadError(null)
    fetchProfileDetail()
      .then((res) => {
        if (!active) return
        setDetail(res)
        setDisplayName(res.user.display_name)
        const p = (res.user.profile || {}) as Record<string, unknown>
        setBio(String(p.bio || ''))
        setTargetScore(String(p.target_score || '9.0'))
        setDefaultSubject(p.default_subject === 'VL12' ? 'VL12' : 'T12')
        setDefaultSolo(Boolean(p.default_solo_mode))
        setDefaultShuffle(Boolean(p.default_shuffle))
        setDefaultMutate(Boolean(p.default_mutate))
      })
      .catch((err) => {
        if (!active) return
        setLoadError(err instanceof Error ? err.message : 'Không tải được dữ liệu hồ sơ')
      })
      .finally(() => {
        if (active) setLoading(false)
      })
    return () => {
      active = false
    }
  }, [])

  const u = detail?.user ?? user
  const lb = detail?.leaderboard_status
  const acad = detail?.academics
  const econ = detail?.economy

  const handleSaveSettings = async (e: React.FormEvent) => {
    e.preventDefault()
    setSavingSettings(true)
    setSettingsMsg(null)
    setSettingsErr(null)
    try {
      const cleanName = displayName.trim()
      if (cleanName.length < 2) {
        setSettingsErr('Tên hiển thị phải có ít nhất 2 ký tự.')
        return
      }
      const res = await patchUserProfile({
        display_name: cleanName,
        profile: {
          bio: bio.trim().slice(0, 160),
          target_score: targetScore.trim().slice(0, 8),
          default_subject: defaultSubject,
          default_solo_mode: defaultSolo,
          default_shuffle: defaultShuffle,
          default_mutate: defaultMutate,
        },
      })
      onUserUpdated(res.user)
      setDetail((prev) => (prev ? { ...prev, user: res.user } : prev))
      setSettingsMsg('Đã lưu cài đặt hồ sơ và tùy chọn phòng thi.')
    } catch (err) {
      setSettingsErr(err instanceof Error ? err.message : 'Không thể lưu cài đặt')
    } finally {
      setSavingSettings(false)
    }
  }

  const handleChangePassword = async (e: React.FormEvent) => {
    e.preventDefault()
    setPasswordMsg(null)
    setPasswordErr(null)
    if (newPassword.length < 4) {
      setPasswordErr('Mật khẩu mới phải có ít nhất 4 ký tự.')
      return
    }
    if (newPassword !== confirmPassword) {
      setPasswordErr('Mật khẩu xác nhận không khớp.')
      return
    }
    setSavingPassword(true)
    try {
      await changeAccountPassword({
        current_password: curPassword,
        new_password: newPassword,
      })
      setCurPassword('')
      setNewPassword('')
      setConfirmPassword('')
      setPasswordMsg('Đã cập nhật mật khẩu thành công.')
    } catch (err) {
      setPasswordErr(err instanceof Error ? err.message : 'Đổi mật khẩu thất bại')
    } finally {
      setSavingPassword(false)
    }
  }

  const coinsCompact = u.is_unlimited_coins ? '∞' : formatCompactNumber(u.coins)
  const coinsExact = u.is_unlimited_coins ? 'Không giới hạn' : `${formatExactNumber(u.coins)} Xu`
  const joinDate = u.created_iso ? u.created_iso.slice(0, 10).split('-').reverse().join('/') : '—'

  return (
    <div
      data-testid="profile-modal"
      className="fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-2.5 sm:p-4 safe-pt safe-pb"
    >
      <div className="bg-white border border-slate-300 rounded-lg max-w-4xl w-full max-h-[92dvh] flex flex-col shadow-xl overflow-hidden">
        {/* Top bar */}
        <div className="px-4 sm:px-5 py-3.5 border-b border-slate-200 bg-slate-50 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <RankBadge tierId={u.rank_tier.id} size={40} title={u.rank_tier.name} className="shrink-0" />
            <div className="min-w-0">
              <div className="flex flex-wrap items-center gap-2">
                <h2 className="text-base font-bold text-slate-900 truncate">{u.display_name}</h2>
                <span className="text-xs font-mono text-slate-500">@{u.username}</span>
                {u.is_admin && (
                  <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-red-100 border border-red-200 text-red-800 text-[10px] font-bold">
                    <Shield className="w-3 h-3" />
                    Quản trị viên (Ẩn trên BXH)
                  </span>
                )}
              </div>
              <div className="text-[11px] text-slate-600 flex flex-wrap items-center gap-2 mt-0.5">
                <span className="font-semibold" style={{ color: u.rank_tier.color }}>
                  {u.rank_tier.name}
                  {u.rank_tier.id !== 'unranked' ? ` (${formatCompactNumber(u.rank_points)} RP)` : ''}
                </span>
                <span>•</span>
                <span className="inline-flex items-center gap-1">
                  <Calendar className="w-3 h-3 text-slate-400" />
                  Tham gia: {joinDate}
                </span>
                {u.last_login_date && (
                  <>
                    <span>•</span>
                    <span>Đăng nhập gần nhất: {u.last_login_date.split('-').reverse().join('/')}</span>
                  </>
                )}
              </div>
            </div>
          </div>

          <button
            type="button"
            data-testid="btn-close-profile"
            onClick={onClose}
            className="p-1.5 rounded hover:bg-slate-200 text-slate-600 shrink-0"
            aria-label="Đóng hồ sơ"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Navigation tabs */}
        <div className="px-3 sm:px-5 border-b border-slate-200 bg-white flex items-center gap-0.5 sm:gap-1 overflow-x-auto">
          {[
            { id: 'overview' as ProfileTabId, label: 'Tổng quan Hồ sơ', shortLabel: 'Hồ sơ', icon: User },
            { id: 'unlocks' as ProfileTabId, label: 'Kho đề & Hoạt động', shortLabel: 'Kho đề', icon: KeyRound },
            { id: 'settings' as ProfileTabId, label: 'Cài đặt', shortLabel: 'Cài đặt', icon: Settings },
          ].map((item) => {
            const Icon = item.icon
            const active = tab === item.id
            return (
              <button
                key={item.id}
                type="button"
                data-testid={`profile-tab-${item.id}`}
                onClick={() => setTab(item.id)}
                className={`inline-flex items-center gap-1.5 px-2.5 sm:px-3.5 py-2.5 text-xs font-bold border-b-2 transition-colors whitespace-nowrap ${
                  active
                    ? 'border-blue-700 text-blue-800'
                    : 'border-transparent text-slate-600 hover:text-slate-900'
                }`}
              >
                <Icon className="w-3.5 h-3.5 shrink-0" />
                <span className="hidden sm:inline">{item.label}</span>
                <span className="sm:hidden">{item.shortLabel}</span>
              </button>
            )
          })}
        </div>

        {/* Body */}
        <div className="p-4 sm:p-5 overflow-y-auto touch-scroll space-y-5 text-xs">
          {loadError && (
            <div className="rounded border border-red-300 bg-red-50 px-3 py-2 text-red-800">{loadError}</div>
          )}

          {loading && !detail ? (
            <div className="py-10 text-center text-slate-500">Đang tải thông số hồ sơ...</div>
          ) : tab === 'overview' ? (
            <>
              {/* 4 KPI cards */}
              <div className="grid grid-cols-2 lg:grid-cols-4 gap-3">
                <div className="rounded-md border border-amber-200 bg-amber-50/70 p-3">
                  <div className="text-[11px] font-semibold text-amber-900 flex items-center justify-between">
                    <span>Số dư Xu</span>
                    <Coins className="w-4 h-4 text-amber-600" />
                  </div>
                  <div
                    data-testid="profile-coins-compact"
                    className="text-xl font-mono font-extrabold text-amber-800 mt-1 tabular-nums"
                  >
                    {coinsCompact} Xu
                  </div>
                  <div className="text-[10px] font-mono text-amber-900/80 mt-0.5 truncate" title={coinsExact}>
                    {coinsExact}
                  </div>
                </div>

                <div className="rounded-md border border-slate-200 bg-slate-50 p-3">
                  <div className="text-[11px] font-semibold text-slate-700 flex items-center justify-between">
                    <span>Bậc Hạng &amp; RP</span>
                    <Award className="w-4 h-4 text-blue-700" />
                  </div>
                  <div
                    data-testid="profile-rank-name"
                    className="text-lg font-extrabold mt-1 truncate"
                    style={{ color: u.rank_tier.color }}
                  >
                    {u.rank_tier.name}
                  </div>
                  <div className="text-[10px] text-slate-600 font-mono mt-0.5">
                    {u.rank_tier.id === 'unranked'
                      ? `${u.total_points.toFixed(1)}/100đ để vào BXH`
                      : `${formatCompactNumber(u.rank_points)} RP (${formatExactNumber(u.rank_points)})`}
                  </div>
                </div>

                <div className="rounded-md border border-slate-200 bg-slate-50 p-3">
                  <div className="text-[11px] font-semibold text-slate-700 flex items-center justify-between">
                    <span>Tổng Điểm &amp; Số Đề</span>
                    <BookOpen className="w-4 h-4 text-emerald-700" />
                  </div>
                  <div className="text-xl font-mono font-extrabold text-slate-900 mt-1 tabular-nums">
                    {u.total_points.toFixed(2)}đ
                  </div>
                  <div className="text-[10px] text-slate-600 mt-0.5">
                    {u.exams_completed} bài thi • TB {u.avg_score.toFixed(2)}đ/đề
                  </div>
                </div>

                <div className="rounded-md border border-slate-200 bg-slate-50 p-3">
                  <div className="text-[11px] font-semibold text-slate-700 flex items-center justify-between">
                    <span>Chuỗi Điểm Danh</span>
                    <StreakFlame stage={u.flame.stage} streak={u.current_streak} size={18} />
                  </div>
                  <div className="text-xl font-mono font-extrabold text-orange-700 mt-1 tabular-nums">
                    {u.current_streak} ngày
                  </div>
                  <div className="text-[10px] text-slate-600 mt-0.5">
                    Kỷ lục: {u.longest_streak} ngày • {u.flame.label}
                  </div>
                </div>
              </div>

              {/* Rank / Leaderboard qualification bar */}
              <div className="rounded-md border border-slate-200 bg-white p-3.5 space-y-2">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="font-bold text-slate-900 flex items-center gap-1.5">
                    <Trophy className="w-4 h-4 text-amber-600" />
                    <span>Trạng thái Bảng Xếp Hạng &amp; Tiến trình Bậc Hạng</span>
                  </div>
                  <span className="text-[11px] font-mono font-semibold text-slate-600">
                    {lb?.is_hidden_admin
                      ? 'Tài khoản quản trị — ẩn khỏi BXH công khai'
                      : lb?.qualified
                        ? `Đang xếp Hạng #${lb.current_rank ?? '—'} / ${lb.total_ranked_players} thí sinh`
                        : `Cần thêm ${(lb?.points_needed ?? u.points_to_rank ?? 100).toFixed(2)} điểm để vào BXH (mốc 100đ)`}
                  </span>
                </div>
                <div className="w-full h-2.5 rounded-full bg-slate-200 overflow-hidden">
                  <div
                    className="h-full rounded-full transition-all"
                    style={{
                      width: `${Math.min(100, Math.max(2, u.rank_tier.progress_pct ?? 0))}%`,
                      backgroundColor: u.rank_tier.color,
                    }}
                  />
                </div>
                <div className="flex justify-between text-[11px] text-slate-500">
                  <span>
                    {u.rank_tier.id === 'unranked'
                      ? `Tổng điểm hiện tại: ${u.total_points.toFixed(2)} / 100,00 điểm`
                      : `Bậc hiện tại: ${u.rank_tier.name} (${formatCompactNumber(u.rank_points)} RP)`}
                  </span>
                  <span>
                    {u.rank_tier.id === 'unranked'
                      ? 'Mở khóa: Bậc Đồng + nhận RP'
                      : u.rank_tier.next_name
                        ? `Tiếp theo: ${u.rank_tier.next_name} (còn ${formatCompactNumber(u.rank_tier.rp_to_next ?? 0)} RP)`
                        : 'Đã đạt bậc hạng cao nhất'}
                  </span>
                </div>
              </div>

              {/* Detailed metrics 2-column grid */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="rounded-md border border-slate-200 p-3.5 space-y-2.5">
                  <h3 className="font-bold text-slate-900 flex items-center gap-1.5 border-b border-slate-100 pb-2">
                    <Target className="w-4 h-4 text-blue-700" />
                    <span>Thông số Học tập &amp; Làm bài</span>
                  </h3>
                  <dl className="divide-y divide-slate-100 text-[11px]">
                    {[
                      ['Số bài thi đã hoàn thành', `${acad?.exams_completed ?? u.exams_completed} đề`],
                      ['Tổng điểm tích lũy', `${(acad?.total_points ?? u.total_points).toFixed(2)} điểm`],
                      ['Điểm trung bình', `${(acad?.avg_score ?? u.avg_score).toFixed(2)} điểm/đề`],
                      ['Điểm cao nhất / thấp nhất', `${(acad?.best_score ?? 0).toFixed(2)}đ / ${(acad?.worst_score ?? 0).toFixed(2)}đ`],
                      ['Số bài đạt ≥ 8,50 điểm', `${acad?.high_score_count ?? u.high_score_count} bài`],
                      ['Số bài đạt điểm 10 tuyệt đối', `${acad?.perfect_scores ?? u.perfect_scores} bài`],
                      ['Tổng câu hỏi đã trả lời', `${formatCompactNumber(acad?.questions_answered ?? u.questions_answered)} câu`],
                      ['Tổng thời gian luyện thi', formatStudyDuration(acad?.total_study_sec ?? u.total_study_sec)],
                      ['Thời gian trung bình / đề', formatStudyDuration(acad?.avg_study_sec_per_exam ?? 0)],
                      ['Mục tiêu cá nhân', `${String((u.profile as Record<string, unknown>)?.target_score || '9.0')} điểm`],
                    ].map(([k, v]) => (
                      <div key={k} className="py-1.5 flex items-center justify-between gap-2">
                        <dt className="text-slate-600">{k}</dt>
                        <dd className="font-mono font-bold text-slate-900 text-right">{v}</dd>
                      </div>
                    ))}
                  </dl>
                </div>

                <div className="space-y-4">
                  {/* Per-subject breakdown */}
                  <div className="rounded-md border border-slate-200 p-3.5 space-y-2.5">
                    <h3 className="font-bold text-slate-900 flex items-center gap-1.5 border-b border-slate-100 pb-2">
                      <BookOpen className="w-4 h-4 text-emerald-700" />
                      <span>Kết quả theo Môn &amp; Phần thi</span>
                    </h3>
                    <div className="grid grid-cols-2 gap-2">
                      {[
                        { code: 'T12', name: 'Toán 12', accent: 'border-blue-200 bg-blue-50/50 text-blue-900' },
                        { code: 'VL12', name: 'Vật lý 12', accent: 'border-emerald-200 bg-emerald-50/50 text-emerald-900' },
                      ].map((s) => {
                        const st = acad?.by_subject?.[s.code]
                        return (
                          <div key={s.code} className={`rounded border p-2.5 ${s.accent}`}>
                            <div className="font-bold text-xs">{s.name}</div>
                            <div className="mt-1 space-y-0.5 text-[11px] font-mono">
                              <div>Số đề: <strong>{st?.attempts ?? 0}</strong></div>
                              <div>TB: <strong>{(st?.avg_score ?? 0).toFixed(2)}đ</strong></div>
                              <div>Cao nhất: <strong>{(st?.best_score ?? 0).toFixed(2)}đ</strong></div>
                            </div>
                          </div>
                        )
                      })}
                    </div>
                    <div className="grid grid-cols-3 gap-2 pt-1 text-center text-[11px]">
                      <div className="rounded bg-slate-50 border border-slate-200 py-1.5">
                        <div className="text-slate-500">TB Phần I</div>
                        <div className="font-mono font-bold text-slate-900">
                          {(acad?.part_averages?.p1 ?? 0).toFixed(2)}đ
                        </div>
                      </div>
                      <div className="rounded bg-slate-50 border border-slate-200 py-1.5">
                        <div className="text-slate-500">TB Phần II</div>
                        <div className="font-mono font-bold text-slate-900">
                          {(acad?.part_averages?.p2 ?? 0).toFixed(2)}đ
                        </div>
                      </div>
                      <div className="rounded bg-slate-50 border border-slate-200 py-1.5">
                        <div className="text-slate-500">TB Phần III</div>
                        <div className="font-mono font-bold text-slate-900">
                          {(acad?.part_averages?.p3 ?? 0).toFixed(2)}đ
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Economy breakdown */}
                  <div className="rounded-md border border-slate-200 p-3.5 space-y-2">
                    <h3 className="font-bold text-slate-900 flex items-center gap-1.5 border-b border-slate-100 pb-2">
                      <Coins className="w-4 h-4 text-amber-600" />
                      <span>Kinh tế Xu &amp; Giao dịch</span>
                    </h3>
                    <dl className="divide-y divide-slate-100 text-[11px]">
                      {[
                        ['Số dư hiện tại', `${coinsCompact} Xu (${coinsExact})`],
                        ['Tổng Xu đã nhận từ Hộp thư', `+${formatCompactNumber(econ?.mail_coins_claimed ?? 0)} Xu`],
                        ['Xu đã chi mở khóa đề', `${formatCompactNumber(econ?.coins_spent_unlocks ?? 0)} Xu`],
                        ['Xu đã gửi / đã nhận (P2P)', `${formatCompactNumber(econ?.coins_sent ?? 0)} / ${formatCompactNumber(econ?.coins_received ?? 0)} Xu`],
                        ['Hạn mức bài nhận Xu hôm nay', `${econ?.daily_coin_exams_used ?? u.daily_coin_exams_used ?? 0} / ${econ?.daily_coin_exams_max ?? 4} đề`],
                      ].map(([k, v]) => (
                        <div key={k} className="py-1.5 flex items-center justify-between gap-2">
                          <dt className="text-slate-600">{k}</dt>
                          <dd className="font-mono font-bold text-slate-900 text-right">{v}</dd>
                        </div>
                      ))}
                    </dl>
                  </div>
                </div>
              </div>

              {/* Recent Exams */}
              {detail && detail.recent_exams.length > 0 && (
                <div className="rounded-md border border-slate-200 p-3.5 space-y-2">
                  <h3 className="font-bold text-slate-900 flex items-center gap-1.5">
                    <Clock className="w-4 h-4 text-slate-600" />
                    <span>Bài thi hoàn thành gần đây ({detail.recent_exams.length})</span>
                  </h3>
                  <div className="overflow-x-auto">
                    <table className="w-full text-[11px] tabular-nums">
                      <thead>
                        <tr className="border-b border-slate-200 text-slate-500 text-left">
                          <th className="py-1.5 pr-2">Môn / Đề</th>
                          <th className="py-1.5 px-2 text-right">P.I</th>
                          <th className="py-1.5 px-2 text-right">P.II</th>
                          <th className="py-1.5 px-2 text-right">P.III</th>
                          <th className="py-1.5 px-2 text-right">Tổng</th>
                          <th className="py-1.5 pl-2 text-right">Thời gian</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-slate-100">
                        {detail.recent_exams.map((ex) => (
                          <tr key={ex.room_id}>
                            <td className="py-1.5 pr-2 font-semibold text-slate-800">
                              {ex.subject} • {ex.source_exam_id}
                            </td>
                            <td className="py-1.5 px-2 text-right font-mono">{ex.score_p1.toFixed(2)}</td>
                            <td className="py-1.5 px-2 text-right font-mono">{ex.score_p2.toFixed(2)}</td>
                            <td className="py-1.5 px-2 text-right font-mono">{ex.score_p3.toFixed(2)}</td>
                            <td className="py-1.5 px-2 text-right font-mono font-bold text-blue-800">
                              {ex.total_score.toFixed(2)}đ
                            </td>
                            <td className="py-1.5 pl-2 text-right font-mono text-slate-500">
                              {ex.created_iso.replace('T', ' ').slice(0, 16)}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              )}
            </>
          ) : tab === 'unlocks' ? (
            <div className="space-y-4">
              <div className="rounded-md border border-slate-200 p-4 space-y-2.5">
                <h3 className="font-bold text-slate-900 flex items-center gap-1.5">
                  <KeyRound className="w-4 h-4 text-blue-700" />
                  <span>Gói đề đã mở khóa vĩnh viễn</span>
                </h3>
                {!detail?.unlocked_packs.length ? (
                  <p className="text-slate-500 py-3">
                    Bạn chưa mở khóa gói đề trả phí nào. Hoàn thành các đề thi thử để tích Xu mở khóa gói đề Quảng Ninh (1 Xu) hoặc Bộ đề Ôn tập 178 câu (5 Xu).
                  </p>
                ) : (
                  <div className="space-y-2">
                    {detail.unlocked_packs.map((pk) => (
                      <div
                        key={pk.id}
                        className="rounded border border-emerald-200 bg-emerald-50/60 px-3 py-2 flex items-center justify-between gap-2"
                      >
                        <div>
                          <div className="font-bold text-emerald-950">{pk.title}</div>
                          <div className="text-[10px] font-mono text-emerald-800">
                            Mở khóa ngày {pk.unlocked_iso.replace('T', ' ').slice(0, 16)}
                          </div>
                        </div>
                        <span className="px-2 py-0.5 rounded bg-emerald-700 text-white font-mono text-[10px] font-bold">
                          {pk.cost_paid} Xu • Vĩnh viễn
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              <div className="rounded-md border border-slate-200 p-4 space-y-2.5">
                <h3 className="font-bold text-slate-900 flex items-center gap-1.5">
                  <Activity className="w-4 h-4 text-slate-700" />
                  <span>Nhật ký hoạt động gần đây</span>
                </h3>
                {!detail?.recent_activity.length ? (
                  <p className="text-slate-500">Chưa có hoạt động nào được ghi nhận.</p>
                ) : (
                  <div className="divide-y divide-slate-100">
                    {detail.recent_activity.map((act, idx) => (
                      <div key={idx} className="py-2 flex items-center justify-between gap-2">
                        <span className="font-semibold text-slate-800">
                          {EVENT_LABELS[act.event_type] || act.event_type}
                        </span>
                        <span className="text-[10px] font-mono text-slate-500">
                          {act.created_iso.replace('T', ' ').slice(0, 16)}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
              {/* Profile & Exam Preferences */}
              <form
                onSubmit={handleSaveSettings}
                className="rounded-md border border-slate-200 p-4 space-y-3"
              >
                <h3 className="font-bold text-slate-900 flex items-center gap-1.5 border-b border-slate-100 pb-2">
                  <Settings className="w-4 h-4 text-blue-700" />
                  <span>Hồ sơ &amp; Tùy chọn phòng thi mặc định</span>
                </h3>

                {settingsErr && (
                  <div className="rounded border border-red-300 bg-red-50 px-3 py-2 text-red-800">
                    {settingsErr}
                  </div>
                )}
                {settingsMsg && (
                  <div
                    data-testid="settings-save-success"
                    className="rounded border border-emerald-300 bg-emerald-50 px-3 py-2 text-emerald-900 flex items-center gap-1.5 font-semibold"
                  >
                    <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0" />
                    <span>{settingsMsg}</span>
                  </div>
                )}

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Tên hiển thị</label>
                  <input
                    type="text"
                    data-testid="settings-input-displayname"
                    value={displayName}
                    onChange={(e) => setDisplayName(e.target.value)}
                    maxLength={48}
                    className="w-full rounded border border-slate-300 px-3 py-2 text-sm sm:text-xs text-slate-900"
                  />
                </div>

                <div className="grid grid-cols-2 gap-2.5">
                  <div>
                    <label className="block font-bold text-slate-700 mb-1">Mục tiêu điểm số</label>
                    <input
                      type="text"
                      value={targetScore}
                      onChange={(e) => setTargetScore(e.target.value)}
                      placeholder="VD: 9.0"
                      className="w-full rounded border border-slate-300 px-3 py-2 text-sm sm:text-xs font-mono"
                    />
                  </div>
                  <div>
                    <label className="block font-bold text-slate-700 mb-1">Môn ưu tiên</label>
                    <select
                      value={defaultSubject}
                      onChange={(e) => setDefaultSubject(e.target.value as SubjectCode)}
                      className="w-full rounded border border-slate-300 px-2.5 py-2 text-sm sm:text-xs bg-white"
                    >
                      <option value="T12">Toán 12</option>
                      <option value="VL12">Vật lý 12</option>
                    </select>
                  </div>
                </div>

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Giới thiệu ngắn / Ghi chú ôn thi</label>
                  <textarea
                    rows={2}
                    maxLength={160}
                    value={bio}
                    onChange={(e) => setBio(e.target.value)}
                    placeholder="VD: Ôn thi THPT 2027 khối A00..."
                    className="w-full rounded border border-slate-300 px-3 py-2 text-sm sm:text-xs"
                  />
                </div>

                <div className="space-y-2 pt-1">
                  <label className="flex items-center gap-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={defaultSolo}
                      onChange={(e) => setDefaultSolo(e.target.checked)}
                      className="rounded border-slate-300"
                    />
                    <span className="text-slate-700">Mặc định bật chế độ Thi 1 mình</span>
                  </label>
                  <label className="flex items-center gap-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={defaultShuffle}
                      onChange={(e) => setDefaultShuffle(e.target.checked)}
                      className="rounded border-slate-300"
                    />
                    <span className="text-slate-700">Mặc định bật Đảo câu khi mở phòng thi</span>
                  </label>
                  <label className="flex items-center gap-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={defaultMutate}
                      onChange={(e) => setDefaultMutate(e.target.checked)}
                      className="rounded border-slate-300"
                    />
                    <span className="text-slate-700">Mặc định bật Thay đổi số liệu đề</span>
                  </label>
                </div>

                <button
                  type="submit"
                  data-testid="btn-save-settings"
                  disabled={savingSettings}
                  className="w-full inline-flex items-center justify-center gap-1.5 py-2 rounded bg-blue-700 hover:bg-blue-800 text-white font-bold disabled:opacity-50"
                >
                  <Save className="w-3.5 h-3.5" />
                  <span>{savingSettings ? 'Đang lưu...' : 'Lưu cài đặt'}</span>
                </button>
              </form>

              {/* Password Change */}
              <form
                onSubmit={handleChangePassword}
                className="rounded-md border border-slate-200 p-4 space-y-3"
              >
                <h3 className="font-bold text-slate-900 flex items-center gap-1.5 border-b border-slate-100 pb-2">
                  <Lock className="w-4 h-4 text-slate-700" />
                  <span>Đổi mật khẩu tài khoản</span>
                </h3>

                {passwordErr && (
                  <div className="rounded border border-red-300 bg-red-50 px-3 py-2 text-red-800">
                    {passwordErr}
                  </div>
                )}
                {passwordMsg && (
                  <div
                    data-testid="password-save-success"
                    className="rounded border border-emerald-300 bg-emerald-50 px-3 py-2 text-emerald-900 flex items-center gap-1.5 font-semibold"
                  >
                    <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0" />
                    <span>{passwordMsg}</span>
                  </div>
                )}

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Mật khẩu hiện tại</label>
                  <input
                    type="password"
                    autoComplete="current-password"
                    value={curPassword}
                    onChange={(e) => setCurPassword(e.target.value)}
                    className="w-full rounded border border-slate-300 px-3 py-2 text-sm sm:text-xs"
                  />
                </div>
                <div>
                  <label className="block font-bold text-slate-700 mb-1">Mật khẩu mới</label>
                  <input
                    type="password"
                    autoComplete="new-password"
                    value={newPassword}
                    onChange={(e) => setNewPassword(e.target.value)}
                    placeholder="Tối thiểu 4 ký tự"
                    className="w-full rounded border border-slate-300 px-3 py-2 text-sm sm:text-xs"
                  />
                </div>
                <div>
                  <label className="block font-bold text-slate-700 mb-1">Nhập lại mật khẩu mới</label>
                  <input
                    type="password"
                    autoComplete="new-password"
                    value={confirmPassword}
                    onChange={(e) => setConfirmPassword(e.target.value)}
                    className="w-full rounded border border-slate-300 px-3 py-2 text-sm sm:text-xs"
                  />
                </div>

                <button
                  type="submit"
                  disabled={savingPassword || !curPassword || !newPassword}
                  className="w-full inline-flex items-center justify-center gap-1.5 py-2 rounded bg-slate-900 hover:bg-slate-800 text-white font-bold disabled:opacity-50"
                >
                  <Lock className="w-3.5 h-3.5" />
                  <span>{savingPassword ? 'Đang cập nhật...' : 'Cập nhật mật khẩu'}</span>
                </button>
              </form>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

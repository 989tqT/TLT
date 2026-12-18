import React, { useEffect, useRef, useState } from 'react'
import {
  ChevronDown,
  Coins,
  KeyRound,
  LogOut,
  Mail,
  Send,
  Settings,
  Shield,
  TrendingUp,
  User,
} from 'lucide-react'
import type { UserProfile } from '../types'
import { formatCompactNumber, formatExactNumber } from '../utils/formatNumber'
import { RankBadge } from './RankBadge'
import { StreakFlame } from './StreakFlame'

export type ProfileTabId = 'overview' | 'unlocks' | 'settings'

interface ProfileMenuProps {
  user: UserProfile
  onOpenProfile: (tab: ProfileTabId) => void
  onOpenProgress: () => void
  onOpenMailbox: () => void
  onOpenTransfer: () => void
  onLogout: () => void
}

export const ProfileMenu: React.FC<ProfileMenuProps> = ({
  user,
  onOpenProfile,
  onOpenProgress,
  onOpenMailbox,
  onOpenTransfer,
  onLogout,
}) => {
  const [open, setOpen] = useState(false)
  const containerRef = useRef<HTMLDivElement | null>(null)

  useEffect(() => {
    if (!open) return
    const handleOutside = (e: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setOpen(false)
      }
    }
    const handleKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setOpen(false)
    }
    document.addEventListener('mousedown', handleOutside)
    document.addEventListener('keydown', handleKey)
    return () => {
      document.removeEventListener('mousedown', handleOutside)
      document.removeEventListener('keydown', handleKey)
    }
  }, [open])

  const coinsDisplay = user.is_unlimited_coins ? '∞' : formatCompactNumber(user.coins)
  const coinsTooltip = user.is_unlimited_coins ? 'Không giới hạn Xu' : `${formatExactNumber(user.coins)} Xu`

  const runAction = (fn: () => void) => {
    setOpen(false)
    fn()
  }

  return (
    <div ref={containerRef} className="relative">
      <button
        type="button"
        data-testid="btn-profile-menu"
        aria-haspopup="menu"
        aria-expanded={open}
        onClick={() => setOpen((prev) => !prev)}
        className={`inline-flex items-center gap-2 px-2.5 py-1.5 rounded-md border text-xs transition-colors ${
          open
            ? 'border-blue-600 bg-blue-50/70 ring-1 ring-blue-300'
            : 'border-slate-300 bg-slate-50 hover:bg-slate-100'
        }`}
      >
        <RankBadge tierId={user.rank_tier.id} size={24} title={user.rank_tier.name} className="shrink-0" />
        <div className="leading-tight text-left pr-0.5 hidden sm:block">
          <div className="font-bold text-slate-900 max-w-[130px] truncate flex items-center gap-1">
            <span className="truncate">{user.display_name}</span>
            {user.is_admin && (
              <Shield className="w-3 h-3 text-red-600 shrink-0" aria-label="Quản trị viên" />
            )}
          </div>
          <div className="text-[10px] font-semibold" style={{ color: user.rank_tier.color }}>
            {user.rank_tier.name}
            {user.rank_tier.id !== 'unranked' ? ` • ${formatCompactNumber(user.rank_points)} RP` : ''}
          </div>
        </div>
        <span
          title={`Chuỗi ${user.current_streak} ngày (${user.flame.label})`}
          className="inline-flex items-center gap-0.5 pl-1.5 border-l border-slate-300 font-mono font-bold text-orange-700"
        >
          <StreakFlame stage={user.flame.stage} streak={user.current_streak} size={18} />
          <span>{user.current_streak}</span>
        </span>
        <span
          data-testid="header-coin-balance"
          title={coinsTooltip}
          className="inline-flex items-center gap-1 pl-1.5 border-l border-slate-300 font-mono font-extrabold text-amber-700 tabular-nums"
        >
          <Coins className="w-3.5 h-3.5 text-amber-500" />
          <span>{coinsDisplay}</span>
        </span>
        <ChevronDown
          className={`w-3.5 h-3.5 text-slate-500 transition-transform ${open ? 'rotate-180' : ''}`}
        />
      </button>

      {open && (
        <div
          role="menu"
          data-testid="profile-dropdown"
          className="absolute right-0 mt-2 w-72 max-w-[calc(100vw-1.5rem)] bg-white border border-slate-300 rounded-lg shadow-xl z-50 overflow-hidden text-xs"
        >
          {/* account header card */}
          <div className="p-3.5 bg-slate-50 border-b border-slate-200 space-y-2">
            <div className="flex items-center gap-2.5">
              <RankBadge tierId={user.rank_tier.id} size={34} title={user.rank_tier.name} className="shrink-0" />
              <div className="min-w-0 flex-1">
                <div className="font-bold text-slate-900 truncate flex items-center gap-1.5">
                  <span className="truncate">{user.display_name}</span>
                  {user.is_admin && (
                    <span className="px-1.5 py-0.5 rounded bg-red-100 text-red-800 text-[9px] font-bold shrink-0">
                      ADMIN
                    </span>
                  )}
                </div>
                <div className="text-[11px] font-mono text-slate-500 truncate">@{user.username}</div>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-1.5 pt-1 text-[11px]">
              <div
                title={coinsTooltip}
                className="rounded border border-amber-200 bg-amber-50/70 px-2 py-1 flex items-center justify-between"
              >
                <span className="text-amber-900">Số dư</span>
                <strong className="font-mono text-amber-800">{coinsDisplay} Xu</strong>
              </div>
              <div className="rounded border border-slate-200 bg-white px-2 py-1 flex items-center justify-between">
                <span className="text-slate-600">Bậc hạng</span>
                <strong style={{ color: user.rank_tier.color }}>{user.rank_tier.name}</strong>
              </div>
            </div>
          </div>

          {/* menu options */}
          <div className="py-1.5">
            <button
              type="button"
              role="menuitem"
              data-testid="menu-open-profile"
              onClick={() => runAction(() => onOpenProfile('overview'))}
              className="w-full px-3.5 py-2 text-left hover:bg-slate-100 flex items-center justify-between text-slate-800 font-medium"
            >
              <span className="inline-flex items-center gap-2.5">
                <User className="w-4 h-4 text-blue-700" />
                <span>Hồ sơ cá nhân</span>
              </span>
              <span className="text-[10px] text-slate-400">Chi tiết</span>
            </button>

            <button
              type="button"
              role="menuitem"
              data-testid="menu-open-progress"
              onClick={() => runAction(onOpenProgress)}
              className="w-full px-3.5 py-2 text-left hover:bg-slate-100 flex items-center justify-between text-slate-800 font-medium"
            >
              <span className="inline-flex items-center gap-2.5">
                <TrendingUp className="w-4 h-4 text-emerald-700" />
                <span>Thống kê &amp; Tiến bộ</span>
              </span>
              <span className="text-[10px] font-mono text-slate-400">{user.exams_completed} đề</span>
            </button>

            <button
              type="button"
              role="menuitem"
              data-testid="menu-open-mailbox"
              onClick={() => runAction(onOpenMailbox)}
              className="w-full px-3.5 py-2 text-left hover:bg-slate-100 flex items-center justify-between text-slate-800 font-medium"
            >
              <span className="inline-flex items-center gap-2.5">
                <Mail className="w-4 h-4 text-blue-600" />
                <span>Hộp thư &amp; Điểm danh</span>
              </span>
              {user.claimable_mail_count > 0 ? (
                <span className="px-1.5 py-0.5 rounded-full bg-red-600 text-white text-[10px] font-mono font-bold">
                  {user.claimable_mail_count}
                </span>
              ) : (
                <span className="text-[10px] text-slate-400">Chuỗi {user.current_streak}d</span>
              )}
            </button>

            <button
              type="button"
              role="menuitem"
              data-testid="menu-open-transfer"
              onClick={() => runAction(onOpenTransfer)}
              className="w-full px-3.5 py-2 text-left hover:bg-slate-100 flex items-center justify-between text-slate-800 font-medium"
            >
              <span className="inline-flex items-center gap-2.5">
                <Send className="w-4 h-4 text-amber-600" />
                <span>Chuyển Xu</span>
              </span>
              <span className="text-[10px] text-slate-400">Phí 8%</span>
            </button>

            <button
              type="button"
              role="menuitem"
              data-testid="menu-open-unlocks"
              onClick={() => runAction(() => onOpenProfile('unlocks'))}
              className="w-full px-3.5 py-2 text-left hover:bg-slate-100 flex items-center justify-between text-slate-800 font-medium"
            >
              <span className="inline-flex items-center gap-2.5">
                <KeyRound className="w-4 h-4 text-slate-700" />
                <span>Kho đề đã mở khóa</span>
              </span>
              <span className="text-[10px] font-mono text-slate-400">
                {user.unlocked_exams?.length ? 'Đã mở' : '0'}
              </span>
            </button>

            <button
              type="button"
              role="menuitem"
              data-testid="menu-open-settings"
              onClick={() => runAction(() => onOpenProfile('settings'))}
              className="w-full px-3.5 py-2 text-left hover:bg-slate-100 flex items-center justify-between text-slate-800 font-medium"
            >
              <span className="inline-flex items-center gap-2.5">
                <Settings className="w-4 h-4 text-slate-600" />
                <span>Cài đặt tài khoản</span>
              </span>
              <span className="text-[10px] text-slate-400">Mật khẩu &amp; Đề</span>
            </button>
          </div>

          <div className="border-t border-slate-200 py-1.5 bg-slate-50/70">
            <button
              type="button"
              role="menuitem"
              data-testid="menu-logout"
              onClick={() => runAction(onLogout)}
              className="w-full px-3.5 py-2 text-left hover:bg-red-50 flex items-center gap-2.5 text-red-700 font-semibold"
            >
              <LogOut className="w-4 h-4" />
              <span>Đăng xuất</span>
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

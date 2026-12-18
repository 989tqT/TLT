import React, { useState } from 'react'
import { Check, Coins, Gift, Mail, Sparkles, X } from 'lucide-react'
import { claimMailbox } from '../api'
import type { MailboxResponse, UserProfile } from '../types'
import { formatCompactNumber, formatExactNumber } from '../utils/formatNumber'
import { StreakFlame } from './StreakFlame'

interface MailboxModalProps {
  mailbox: MailboxResponse | null
  onClose: () => void
  onUpdated: (next: MailboxResponse, coinsAdded: number, updatedUser?: UserProfile | null) => void
}

export const MailboxModal: React.FC<MailboxModalProps> = ({ mailbox, onClose, onUpdated }) => {
  const [claimingId, setClaimingId] = useState<string | null>(null)
  const [toast, setToast] = useState<string | null>(null)

  const handleClaim = async (mailId?: string) => {
    setClaimingId(mailId || 'ALL')
    setToast(null)
    try {
      const res = await claimMailbox(mailId)
      onUpdated(res.mailbox, res.coins_added, res.user)
      if (res.coins_added > 0) {
        setToast(`Đã nhận thành công +${formatCompactNumber(res.coins_added)} Xu vào tài khoản!`)
      }
    } catch (e) {
      setToast(e instanceof Error ? e.message : 'Không thể nhận thưởng lúc này')
    } finally {
      setClaimingId(null)
    }
  }

  const claimableCount = mailbox?.messages.filter((m) => !m.claimed && m.coins_reward > 0).length ?? 0

  return (
    <div
      data-testid="mailbox-modal"
      className="fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-2.5 sm:p-4 safe-pt safe-pb"
    >
      <div className="bg-white border border-slate-300 rounded-lg max-w-xl w-full max-h-[90dvh] flex flex-col shadow-xl overflow-hidden">
        {/* Header */}
        <div className="px-5 py-3.5 border-b border-slate-200 flex items-center justify-between bg-slate-50">
          <div className="flex items-center gap-2">
            <Mail className="w-5 h-5 text-blue-700" />
            <div>
              <h2 className="text-sm font-bold text-slate-900">Hộp Thư &amp; Điểm Danh Giữ Chuỗi</h2>
              <p className="text-[11px] text-slate-600">
                Đăng nhập mỗi ngày để nhận Xu và nâng cấp streak theo chu kì
              </p>
            </div>
          </div>
          <button
            type="button"
            data-testid="btn-close-mailbox"
            onClick={onClose}
            className="p-1.5 rounded hover:bg-slate-200 text-slate-600"
            aria-label="Đóng hộp thư"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="p-3.5 sm:p-5 overflow-y-auto touch-scroll space-y-4">
          {!mailbox ? (
            <div className="py-8 text-center text-xs text-slate-500">Đang tải hộp thư...</div>
          ) : (
            <>
              {/* Glowing Flame + 7-day Streak Cycle Panel */}
              <div className="rounded-lg border border-slate-800 bg-gradient-to-br from-slate-900 via-[#111C34] to-slate-900 p-4 text-white space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="flex items-center gap-3">
                    <div className="w-12 h-12 rounded-full bg-white/10 border border-white/15 flex items-center justify-center">
                      <StreakFlame stage={mailbox.flame.stage} streak={mailbox.current_streak} size={38} />
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="text-base font-extrabold tabular-nums">
                          Chuỗi {mailbox.current_streak} ngày
                        </span>
                        <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-white/15 text-amber-200">
                          {mailbox.flame.label}
                        </span>
                      </div>
                      <div className="text-[11px] text-slate-300 mt-0.5">
                        Kỷ lục: {mailbox.longest_streak} ngày • Mốc tiếp theo: {mailbox.flame.next_milestone} ngày
                      </div>
                    </div>
                  </div>

                  <div className="px-3 py-1.5 rounded-md bg-amber-400/15 border border-amber-300/40 text-right">
                    <div className="text-[10px] text-amber-200">Số dư hiện tại</div>
                    <div
                      data-testid="mailbox-coin-balance"
                      title={mailbox.is_unlimited_coins ? 'Không giới hạn Xu' : `${formatExactNumber(mailbox.coins)} Xu`}
                      className="text-base font-mono font-extrabold text-amber-300 tabular-nums flex items-center gap-1 justify-end"
                    >
                      <Coins className="w-4 h-4" />
                      {mailbox.is_unlimited_coins ? '∞ Xu' : `${formatCompactNumber(mailbox.coins)} Xu`}
                    </div>
                  </div>
                </div>

                {/* 7-day cycle strip */}
                <div className="grid grid-cols-4 sm:grid-cols-7 gap-1.5 pt-1">
                  {mailbox.daily_cycle.map((d) => {
                    const isToday = d.day === mailbox.cycle_day
                    return (
                      <div
                        key={d.day}
                        className={`rounded p-1.5 text-center border text-[10px] ${
                          isToday
                            ? 'border-amber-400 bg-amber-400/20 text-amber-100 ring-1 ring-amber-300'
                            : d.reached
                              ? 'border-emerald-400/50 bg-emerald-500/20 text-emerald-100'
                              : 'border-white/10 bg-white/5 text-slate-300'
                        }`}
                      >
                        <div className="font-semibold">N{d.day}</div>
                        <div className="font-mono font-bold mt-0.5">+{d.coins}</div>
                      </div>
                    )
                  })}
                </div>
              </div>

              {toast && (
                <div
                  data-testid="mailbox-toast"
                  className="rounded border border-emerald-300 bg-emerald-50 px-3 py-2 text-xs font-semibold text-emerald-900 flex items-center gap-2"
                >
                  <Sparkles className="w-4 h-4 text-emerald-600 shrink-0" />
                  <span>{toast}</span>
                </div>
              )}

              {/* Actions bar */}
              <div className="flex items-center justify-between">
                <span className="text-xs font-bold text-slate-800">
                  Thư thưởng ({mailbox.messages.length})
                </span>
                {claimableCount > 0 && (
                  <button
                    type="button"
                    data-testid="btn-claim-all-mail"
                    disabled={claimingId !== null}
                    onClick={() => void handleClaim()}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded bg-amber-500 hover:bg-amber-600 text-slate-950 text-xs font-bold disabled:opacity-50"
                  >
                    <Gift className="w-3.5 h-3.5" />
                    <span>Nhận tất cả ({claimableCount})</span>
                  </button>
                )}
              </div>

              {/* Message list */}
              {mailbox.messages.length === 0 ? (
                <div className="py-6 text-center text-xs text-slate-500">Hộp thư hiện đang trống.</div>
              ) : (
                <div className="space-y-2">
                  {mailbox.messages.map((m) => (
                    <div
                      key={m.id}
                      data-testid={`mail-item-${m.category}`}
                      className={`rounded border p-3 flex items-start justify-between gap-3 text-xs ${
                        m.claimed
                          ? 'border-slate-200 bg-slate-50/70 opacity-80'
                          : 'border-blue-300 bg-blue-50/40'
                      }`}
                    >
                      <div className="space-y-1 min-w-0">
                        <div className="flex flex-wrap items-center gap-1.5">
                          <span className="font-bold text-slate-900">{m.title}</span>
                          {m.multiplier > 1 && (
                            <span className="px-1.5 py-0.5 rounded bg-amber-500 text-slate-950 font-mono text-[10px] font-bold">
                              ×{m.multiplier}
                            </span>
                          )}
                        </div>
                        <p className="text-[11px] text-slate-600 leading-relaxed">{m.body}</p>
                        <div className="text-[10px] font-mono text-slate-400">
                          {m.created_iso.replace('T', ' ')}
                        </div>
                      </div>

                      <div className="shrink-0">
                        {m.claimed ? (
                          <span className="inline-flex items-center gap-1 px-2.5 py-1 rounded bg-emerald-100 text-emerald-800 text-[11px] font-semibold">
                            <Check className="w-3 h-3" /> Đã nhận
                          </span>
                        ) : m.coins_reward > 0 ? (
                          <button
                            type="button"
                            data-testid={`btn-claim-mail-${m.id}`}
                            disabled={claimingId !== null}
                            onClick={() => void handleClaim(m.id)}
                            className="inline-flex items-center gap-1 px-3 py-1.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-[11px] font-bold disabled:opacity-50 whitespace-nowrap"
                          >
                            <Coins className="w-3.5 h-3.5 text-amber-300" />
                            <span>
                              {m.meta?.grants_unlimited
                                ? 'Nhận ∞ Xu (Vô Hạn)'
                                : `Nhận +${formatCompactNumber(m.coins_reward)} Xu`}
                            </span>
                          </button>
                        ) : null}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  )
}

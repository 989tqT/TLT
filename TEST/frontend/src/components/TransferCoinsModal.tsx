import React, { useMemo, useState } from 'react'
import { AlertCircle, CheckCircle2, Coins, Send, X } from 'lucide-react'
import { transferCoins } from '../api'
import type { UserProfile } from '../types'
import { formatCompactNumber, formatExactNumber } from '../utils/formatNumber'

interface TransferCoinsModalProps {
  currentUser: UserProfile
  onClose: () => void
  onTransferred: (updatedUser: UserProfile, summaryText: string) => void
}

const FEE_RATE = 0.08
const MIN_FEE = 2
const MIN_AMOUNT = 10

function calcFee(amount: number): number {
  if (!Number.isFinite(amount) || amount < MIN_AMOUNT) return 0
  return Math.max(MIN_FEE, Math.ceil(amount * FEE_RATE))
}

export const TransferCoinsModal: React.FC<TransferCoinsModalProps> = ({
  currentUser,
  onClose,
  onTransferred,
}) => {
  const [recipient, setRecipient] = useState('')
  const [amountInput, setAmountInput] = useState('50')
  const [note, setNote] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [successMsg, setSuccessMsg] = useState<string | null>(null)

  const parsedAmount = useMemo(() => {
    const n = Number.parseInt(amountInput, 10)
    return Number.isFinite(n) && n > 0 ? n : 0
  }, [amountInput])

  const fee = useMemo(() => calcFee(parsedAmount), [parsedAmount])
  const totalDebit = parsedAmount + fee
  const isUnlimited = Boolean(currentUser.is_unlimited_coins)
  const enoughBalance = isUnlimited || currentUser.coins >= totalDebit

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setSuccessMsg(null)

    const cleanTarget = recipient.trim()
    if (cleanTarget.length < 2) {
      setError('Vui lòng nhập tên đăng nhập người nhận.')
      return
    }
    if (parsedAmount < MIN_AMOUNT) {
      setError(`Số Xu chuyển tối thiểu là ${MIN_AMOUNT} Xu.`)
      return
    }
    if (!enoughBalance) {
      setError(`Không đủ Xu (cần ${totalDebit} Xu, hiện có ${currentUser.coins} Xu).`)
      return
    }

    setSubmitting(true)
    try {
      const res = await transferCoins({
        recipient_username: cleanTarget,
        amount: parsedAmount,
        note: note.trim(),
      })
      const msg = `Đã chuyển +${formatCompactNumber(res.amount)} Xu tới @${res.recipient_username} (phí ${formatCompactNumber(res.fee)} Xu).`
      setSuccessMsg(msg)
      setRecipient('')
      setNote('')
      onTransferred(res.user, msg)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Không thể chuyển Xu lúc này')
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <div
      data-testid="transfer-modal"
      className="fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-2.5 sm:p-4 safe-pt safe-pb"
    >
      <div className="bg-white border border-slate-300 rounded-lg max-w-md w-full max-h-[90dvh] flex flex-col shadow-xl overflow-hidden">
        <div className="px-4 sm:px-5 py-3.5 border-b border-slate-200 flex items-center justify-between bg-slate-50">
          <div className="flex items-center gap-2">
            <Coins className="w-5 h-5 text-amber-600" />
            <div>
              <h2 className="text-sm font-bold text-slate-900">Chuyển xu</h2>
              <p className="text-[11px] text-slate-600">
                Số dư của bạn:{' '}
                <strong
                  className="font-mono text-amber-700"
                  title={isUnlimited ? 'Không giới hạn Xu' : `${formatExactNumber(currentUser.coins)} Xu`}
                >
                  {isUnlimited ? '∞ Xu' : `${formatCompactNumber(currentUser.coins)} Xu`}
                </strong>
              </p>
            </div>
          </div>
          <button
            type="button"
            data-testid="btn-close-transfer"
            onClick={onClose}
            className="p-1.5 rounded hover:bg-slate-200 text-slate-600"
            aria-label="Đóng cửa sổ chuyển Xu"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="p-4 sm:p-5 overflow-y-auto touch-scroll space-y-3.5 text-xs">
          {error && (
            <div
              data-testid="transfer-error"
              className="rounded border border-red-300 bg-red-50 px-3 py-2 text-xs text-red-800 flex items-center gap-2"
            >
              <AlertCircle className="w-4 h-4 shrink-0 text-red-600" />
              <span>{error}</span>
            </div>
          )}

          {successMsg && (
            <div
              data-testid="transfer-success"
              className="rounded border border-emerald-300 bg-emerald-50 px-3 py-2 text-xs font-semibold text-emerald-900 flex items-center gap-2"
            >
              <CheckCircle2 className="w-4 h-4 shrink-0 text-emerald-700" />
              <span>{successMsg}</span>
            </div>
          )}

          <div>
            <label className="block font-bold text-slate-700 mb-1">Tên đăng nhập người nhận</label>
            <input
              type="text"
              data-testid="input-transfer-recipient"
              value={recipient}
              onChange={(e) => setRecipient(e.target.value)}
              placeholder="Nhập tên đăng nhập"
              className="w-full rounded border border-slate-300 px-3 py-2 text-base sm:text-xs font-mono text-slate-900 focus:outline-none focus:border-blue-700"
            />
          </div>

          <div>
            <div className="flex items-center justify-between mb-1">
              <label className="font-bold text-slate-700">Số Xu gửi (tối thiểu {MIN_AMOUNT} Xu)</label>
              <div className="flex items-center gap-1">
                {[10, 25, 50, 100].map((preset) => (
                  <button
                    key={preset}
                    type="button"
                    onClick={() => setAmountInput(String(preset))}
                    className="px-1.5 py-0.5 rounded border border-slate-300 bg-slate-50 hover:bg-slate-100 font-mono text-[10px] font-bold text-slate-700"
                  >
                    {preset}
                  </button>
                ))}
              </div>
            </div>
            <input
              type="number"
              min={MIN_AMOUNT}
              max={1000000}
              data-testid="input-transfer-amount"
              value={amountInput}
              onChange={(e) => setAmountInput(e.target.value)}
              className="w-full rounded border border-slate-300 px-3 py-2 text-base sm:text-xs font-mono font-bold text-slate-900 focus:outline-none focus:border-blue-700"
            />
          </div>

          <div>
            <label className="block font-bold text-slate-700 mb-1">Lời nhắn (tùy chọn)</label>
            <input
              type="text"
              maxLength={120}
              data-testid="input-transfer-note"
              value={note}
              onChange={(e) => setNote(e.target.value)}
              placeholder="Nhập lời nhắn (nếu có)"
              className="w-full rounded border border-slate-300 px-3 py-2 text-base sm:text-xs text-slate-900 focus:outline-none focus:border-blue-700"
            />
          </div>

          <div className="rounded border border-slate-200 bg-slate-50 p-3 space-y-1.5 tabular-nums">
            <div className="flex justify-between text-slate-600">
              <span>Người nhận thực nhận:</span>
              <strong className="font-mono text-emerald-700">+{formatCompactNumber(parsedAmount)} Xu</strong>
            </div>
            <div className="flex justify-between text-slate-600">
              <span>Phí giao dịch (8%, tối thiểu 2 Xu):</span>
              <strong data-testid="transfer-fee-preview" className="font-mono text-amber-700">
                {formatCompactNumber(fee)} Xu
              </strong>
            </div>
            <div className="border-t border-slate-200 pt-1.5 flex justify-between font-bold text-slate-900">
              <span>Tổng trừ từ ví bạn:</span>
              <span data-testid="transfer-total-preview" className="font-mono text-blue-800">
                {isUnlimited ? '∞ (Miễn trừ giới hạn)' : `${formatCompactNumber(totalDebit)} Xu`}
              </span>
            </div>
          </div>

          <button
            type="submit"
            data-testid="btn-submit-transfer"
            disabled={submitting || parsedAmount < MIN_AMOUNT || !enoughBalance}
            className="w-full inline-flex items-center justify-center gap-1.5 py-2.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-xs sm:text-sm font-bold disabled:opacity-50"
          >
            <Send className="w-4 h-4" />
            <span>{submitting ? 'Đang chuyển Xu...' : 'Xác nhận Chuyển Xu'}</span>
          </button>
        </form>
      </div>
    </div>
  )
}

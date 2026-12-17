import React from 'react'
import { AlertTriangle, CheckCircle2, Clock, Lock, Send, Timer, Users } from 'lucide-react'

interface RoomHudBarProps {
  subjectName: string
  roomNumber: string
  sbd: string
  maDe: string
  remainingSec: number
  elapsedSec?: number
  isSolo?: boolean
  isUnlimited?: boolean
  homeworkId?: string | null
  submittedCount: number
  totalCandidates: number
  answeredCount: number
  totalQuestions: number
  omrSbdOk: boolean
  omrMadeOk: boolean
  isLocked: boolean
  onRequestSubmit: () => void
  onExitToLobby: () => void
}

function formatClock(sec: number): string {
  const s = Math.max(0, Math.floor(sec))
  const h = Math.floor(s / 3600)
  const m = Math.floor((s % 3600) / 60)
  const r = s % 60
  return [h, m, r].map((n) => String(n).padStart(2, '0')).join(':')
}

export const RoomHudBar: React.FC<RoomHudBarProps> = ({
  subjectName,
  roomNumber,
  sbd,
  maDe,
  remainingSec,
  elapsedSec = 0,
  isSolo = false,
  isUnlimited = false,
  homeworkId = null,
  submittedCount,
  totalCandidates,
  answeredCount,
  totalQuestions,
  omrSbdOk,
  omrMadeOk,
  isLocked,
  onRequestSubmit,
  onExitToLobby,
}) => {
  const isCritical = !isUnlimited && remainingSec <= 300
  const isLastMinute = !isUnlimited && remainingSec <= 60
  const isWarning = !isUnlimited && remainingSec > 300 && remainingSec <= 900

  const clockStyle = isUnlimited
    ? 'bg-emerald-900 text-white border-emerald-700'
    : isCritical
      ? 'bg-red-700 text-white border-red-800'
      : isWarning
        ? 'bg-amber-600 text-white border-amber-700'
        : 'bg-slate-900 text-white border-slate-700'

  return (
    <header className="sticky top-0 z-30 bg-white border-b border-slate-300 shadow-sm safe-pt safe-px">
      <div className="max-w-[1800px] mx-auto px-2 sm:px-4 py-1.5 sm:py-2 flex flex-wrap items-center justify-between gap-1 sm:gap-2.5">
        {/* left identity strip */}
        <div className="flex items-center gap-1 sm:gap-3 min-w-0">
          <button
            type="button"
            onClick={onExitToLobby}
            className="text-[11px] sm:text-xs font-semibold px-1.5 sm:px-2.5 py-1 sm:py-1.5 rounded border border-slate-300 text-slate-700 hover:bg-slate-100 shrink-0"
            title="Quay lại sảnh (đồng hồ vẫn chạy trên máy chủ)"
          >
            <span className="sm:hidden">Sảnh</span>
            <span className="hidden sm:inline">Sảnh thi</span>
          </button>
          <div className="flex items-center gap-1 sm:gap-2 text-xs sm:text-sm min-w-0">
            <span className="font-bold text-slate-900 truncate max-w-[68px] sm:max-w-none">{subjectName}</span>
            <span className="text-slate-300 hidden xs:inline sm:inline">|</span>
            <span className="text-slate-600 font-medium whitespace-nowrap hidden xs:inline sm:inline">P.{roomNumber.replace(/^P/i, '')}</span>
          </div>
          <div className="hidden sm:flex items-center gap-1.5 text-xs">
            <span className="px-2 py-1 rounded bg-slate-100 border border-slate-300 font-mono font-bold text-slate-900 tabular-nums">
              SBD: {sbd}
            </span>
            <span className="px-2 py-1 rounded bg-blue-50 border border-blue-300 font-mono font-bold text-blue-900 tabular-nums">
              Mã đề: {maDe}
            </span>
          </div>
        </div>

        {/* center live countdown + room pressure */}
        <div className="flex items-center gap-1.5 sm:gap-3 shrink-0">
          <div
            data-testid="room-countdown"
            className={`flex items-center gap-1 sm:gap-2 px-1.5 sm:px-3 py-1 sm:py-1.5 rounded border font-mono text-xs sm:text-base font-bold tabular-nums ${clockStyle} ${
              isLastMinute ? 'animate-pulse' : ''
            }`}
          >
            {isUnlimited ? <Timer className="w-3.5 h-3.5 sm:w-4 sm:h-4 shrink-0" /> : <Clock className="w-3.5 h-3.5 sm:w-4 sm:h-4 shrink-0" />}
            <span>{formatClock(isUnlimited ? elapsedSec : remainingSec)}</span>
            {isUnlimited && <span className="hidden sm:inline text-[11px] font-sans ml-1">Đếm xuôi (Tự do)</span>}
            {isLastMinute && <span className="hidden sm:inline text-[11px] font-sans uppercase tracking-wide ml-1">Sắp thu bài!</span>}
            {!isLastMinute && isCritical && (
              <span className="hidden md:inline text-[11px] font-sans ml-1">Còn dưới 5 phút</span>
            )}
          </div>

          {isSolo ? (
            <div
              data-testid="room-solo-badge"
              className="hidden md:flex items-center gap-1.5 text-xs px-2.5 py-1.5 rounded bg-emerald-50 border border-emerald-300 text-emerald-900 font-semibold"
            >
              <Lock className="w-3.5 h-3.5 text-emerald-700" />
              <span>Phòng riêng (1 thí sinh){homeworkId ? ` · ${homeworkId}` : ''}</span>
            </div>
          ) : (
            <div
              data-testid="room-progress"
              className="hidden lg:flex items-center gap-1.5 text-xs px-2.5 py-1.5 rounded bg-slate-100 border border-slate-200 text-slate-700 tabular-nums"
            >
              <Users className="w-3.5 h-3.5 text-slate-500" />
              <span>
                Phòng thi: <strong className="text-slate-900">{submittedCount}/{totalCandidates}</strong> thí sinh đã nộp
              </span>
            </div>
          )}

          <div className="hidden sm:flex items-center gap-1.5 text-xs px-2.5 py-1.5 rounded bg-slate-50 border border-slate-200 text-slate-700 tabular-nums">
            {omrSbdOk && omrMadeOk ? (
              <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700" />
            ) : (
              <AlertTriangle className="w-3.5 h-3.5 text-amber-600" />
            )}
            <span>
              Đã tô: <strong className="text-slate-900">{answeredCount}/{totalQuestions}</strong>
            </span>
          </div>
        </div>

        {/* right submit action */}
        <div className="flex items-center gap-1.5 shrink-0">
          <button
            type="button"
            data-testid="btn-submit-exam"
            disabled={isLocked}
            onClick={onRequestSubmit}
            className="inline-flex items-center gap-1 sm:gap-1.5 px-2 sm:px-3.5 py-1 sm:py-1.5 rounded text-xs sm:text-sm font-semibold bg-blue-700 text-white hover:bg-blue-800 disabled:opacity-50 disabled:cursor-not-allowed shadow-sm whitespace-nowrap"
          >
            <Send className="w-3 h-3 sm:w-4 sm:h-4" />
            <span className="sm:hidden">{isLocked ? 'Thu bài' : 'Nộp bài'}</span>
            <span className="hidden sm:inline">{isLocked ? 'Đang thu bài...' : 'Nộp bài sớm'}</span>
          </button>
        </div>
      </div>

      {/* Mobile compact secondary strip (SBD, Mã đề, Tô X/Y, Tiến độ phòng) */}
      <div className="sm:hidden border-t border-slate-200 bg-slate-50/90 px-2.5 py-1 flex items-center justify-between gap-2 text-[11px] tabular-nums">
        <div className="flex items-center gap-1.5">
          <span className="px-1.5 py-0.5 rounded bg-white border border-slate-300 font-mono font-bold text-slate-900">
            SBD {sbd}
          </span>
          <span className="px-1.5 py-0.5 rounded bg-blue-50 border border-blue-300 font-mono font-bold text-blue-900">
            Mã {maDe}
          </span>
        </div>
        <div className="flex items-center gap-2 text-slate-700">
          {!isSolo && (
            <span className="font-mono text-[10px] text-slate-500">
              Nộp {submittedCount}/{totalCandidates}
            </span>
          )}
          <span className="inline-flex items-center gap-1 font-semibold">
            {omrSbdOk && omrMadeOk ? (
              <CheckCircle2 className="w-3 h-3 text-emerald-700" />
            ) : (
              <AlertTriangle className="w-3 h-3 text-amber-600" />
            )}
            Tô {answeredCount}/{totalQuestions}
          </span>
        </div>
      </div>

      {isCritical && !isLocked && (
        <div className="bg-red-50 border-t border-red-200 px-4 py-1 text-center text-xs font-semibold text-red-800">
          {isLastMinute
            ? 'CẢNH BÁO 1 PHÚT CUỐI: Kiểm tra lại Mục 7 (SBD), Mục 8 (Mã đề) và các câu Phần III. Hết giờ hệ thống tự khóa phiếu và thu bài.'
            : 'Cảnh báo 5 phút cuối: Rà soát các câu chưa tô trên Phiếu Trả Lời Trắc Nghiệm.'}
        </div>
      )}
    </header>
  )
}

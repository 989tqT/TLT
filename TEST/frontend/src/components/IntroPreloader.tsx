import React from 'react'

interface IntroPreloaderProps {
  progress: number
  statusLabel: string
  fadingOut?: boolean
}

export const IntroPreloader: React.FC<IntroPreloaderProps> = ({
  progress,
  statusLabel,
  fadingOut = false,
}) => {
  return (
    <div
      data-testid="intro-preloader"
      aria-busy="true"
      aria-live="polite"
      className={`fixed inset-0 z-50 flex flex-col items-center justify-center bg-[#F4F7FC] transition-opacity duration-400 ${
        fadingOut ? 'opacity-0 pointer-events-none' : 'opacity-100'
      }`}
    >
      <div className="w-full max-w-sm px-6 text-center select-none">
        {/* 3 cartoon blue bouncing & gliding dots */}
        <div className="flex items-end justify-center gap-5 h-20 mb-5" aria-hidden="true">
          {[
            { bg: 'from-[#3B82F6] to-[#1D4ED8]', shine: 'bg-blue-200/80', delay: '0ms' },
            { bg: 'from-[#60A5FA] to-[#2563EB]', shine: 'bg-sky-100/90', delay: '150ms' },
            { bg: 'from-[#38BDF8] to-[#0284C7]', shine: 'bg-white/85', delay: '300ms' },
          ].map((dot, i) => (
            <div key={i} className="flex flex-col items-center">
              <div
                style={{ animationDelay: dot.delay }}
                className={`tlt-cartoon-dot relative w-6 h-6 rounded-full bg-gradient-to-br ${dot.bg} border-2 border-[#0F172A] shadow-[0_3px_0_#0F172A]`}
              >
                <span
                  className={`absolute top-1 left-1.5 w-2 h-1.5 rounded-full ${dot.shine} rotate-[-25deg]`}
                />
              </div>
              <div
                style={{ animationDelay: dot.delay }}
                className="tlt-cartoon-shadow mt-2.5 w-6 h-1.5 rounded-full bg-blue-900/30"
              />
            </div>
          ))}
        </div>

        <h1 className="font-serif text-xl font-bold text-slate-900 tracking-tight">
          Trạm Luyện Thi
        </h1>
        <p className="text-xs text-slate-600 mt-1">{statusLabel}</p>

        {/* Cartoon gliding progress track */}
        <div className="mt-4 h-2.5 w-full rounded-full bg-blue-100 border border-blue-300 overflow-hidden relative">
          <div
            className="h-full bg-blue-600 rounded-full transition-all duration-300 ease-out relative overflow-hidden"
            style={{ width: `${Math.max(12, Math.min(100, progress))}%` }}
          >
            <div className="tlt-glide-bar absolute inset-y-0 w-1/3 bg-white/40 skew-x-[-20deg]" />
          </div>
        </div>
        <div className="mt-1.5 text-[11px] font-mono font-semibold text-blue-800 tabular-nums">
          {Math.round(progress)}%
        </div>
      </div>
    </div>
  )
}

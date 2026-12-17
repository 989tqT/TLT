import React from 'react'
import type { FlameStageId } from '../types'

interface StreakFlameProps {
  stage: FlameStageId
  streak: number
  size?: number
  className?: string
}

const FLAME_PALETTES: Record<
  FlameStageId,
  { outer: string; mid: string; core: string; glow: string; ember: string }
> = {
  dormant: {
    outer: '#94A3B8',
    mid: '#CBD5E1',
    core: '#F1F5F9',
    glow: 'rgba(148,163,184,0.2)',
    ember: '#CBD5E1',
  },
  spark: {
    outer: '#D97706',
    mid: '#F59E0B',
    core: '#FEF3C7',
    glow: 'rgba(245,158,11,0.45)',
    ember: '#FCD34D',
  },
  blaze: {
    outer: '#DC2626',
    mid: '#F97316',
    core: '#FEF08A',
    glow: 'rgba(249,115,22,0.58)',
    ember: '#FB923C',
  },
  cobalt: {
    outer: '#1D4ED8',
    mid: '#0EA5E9',
    core: '#E0F2FE',
    glow: 'rgba(14,165,233,0.62)',
    ember: '#38BDF8',
  },
  plasma: {
    outer: '#6D28D9',
    mid: '#A855F7',
    core: '#F5D0FE',
    glow: 'rgba(168,85,247,0.64)',
    ember: '#C084FC',
  },
  phoenix: {
    outer: '#E11D48',
    mid: '#F59E0B',
    core: '#FEF9C3',
    glow: 'rgba(250,204,21,0.75)',
    ember: '#FDE047',
  },
}

export const StreakFlame: React.FC<StreakFlameProps> = ({ stage, streak, size = 28, className = '' }) => {
  const pal = FLAME_PALETTES[stage] || FLAME_PALETTES.spark
  const gid = `fl-${stage}-${size}`
  const isLit = stage !== 'dormant' && streak > 0

  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 40 40"
      className={`overflow-visible shrink-0 ${className}`}
      aria-label={`Chuỗi ${streak} ngày`}
    >
      <defs>
        <radialGradient id={`${gid}-glow`} cx="50%" cy="58%" r="50%">
          <stop offset="0%" stopColor={pal.mid} stopOpacity="0.85" />
          <stop offset="60%" stopColor={pal.outer} stopOpacity="0.32" />
          <stop offset="100%" stopColor={pal.outer} stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${gid}-outer`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={pal.mid} />
          <stop offset="100%" stopColor={pal.outer} />
        </linearGradient>
      </defs>

      {isLit && (
        <circle
          cx="20"
          cy="22"
          r="17"
          fill={`url(#${gid}-glow)`}
          className="tlt-flame-aura"
          style={{ filter: `drop-shadow(0 0 6px ${pal.glow})` }}
        />
      )}

      <g className={isLit ? 'tlt-flame-core' : ''}>
        <path
          d="M20 4c1.2 4.8 6.8 7.5 8.8 13.5 1.7 5.2-.7 12.1-5.6 15.2-1 .6-2.1 1.1-3.2 1.3-5.8 0-10.8-4.7-10.8-11 0-4.9 3-8.6 5.2-11.5.5 2.4 1.6 3.7 2.8 4.2C16.2 11.4 18 7.5 20 4z"
          fill={`url(#${gid}-outer)`}
        />
        <path
          d="M20.2 14.5c1.5 3 4.5 5 4.8 9.2.2 3.4-2.1 6.8-5.1 7.6-3.1-.6-5.3-3.4-5.1-6.9.2-2.7 1.8-4.7 3.1-6.5.4 1.4 1.2 2.2 1.8 2.4-.3-2.1-.1-4 .5-5.8z"
          fill={pal.core}
          opacity="0.92"
        />
      </g>

      {isLit && streak >= 3 && (
        <>
          <circle cx="13" cy="14" r="1.5" fill={pal.ember} className="tlt-ember-1" />
          <circle cx="27" cy="12" r="1.3" fill={pal.ember} className="tlt-ember-2" />
        </>
      )}
    </svg>
  )
}

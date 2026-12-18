import React from 'react'
import type { RankTierId } from '../types'

interface RankBadgeProps {
  tierId: RankTierId
  size?: number
  className?: string
  title?: string
}

// custom handcrafted vector emblems for 8 competitive rank tiers
export const RankBadge: React.FC<RankBadgeProps> = ({ tierId, size = 24, className = '', title }) => {
  const uid = `rb-${tierId}`

  switch (tierId) {
    case 'unranked':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Chưa xếp hạng'}>
          <path
            d="M18 3.5L29.5 8v9.5c0 7.2-4.8 12.1-11.5 14.5C11.3 29.6 6.5 24.7 6.5 17.5V8L18 3.5z"
            fill="#F1F5F9"
            stroke="#94A3B8"
            strokeWidth="1.6"
            strokeDasharray="2.4 1.8"
          />
          <line x1="12.5" y1="18" x2="23.5" y2="18" stroke="#64748B" strokeWidth="2.2" strokeLinecap="round" />
        </svg>
      )

    case 'bronze':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Đồng'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#D97706" />
              <stop offset="55%" stopColor="#9A3412" />
              <stop offset="100%" stopColor="#5C200B" />
            </linearGradient>
          </defs>
          <path d="M18 3L30 8v10c0 7.5-5.2 12.6-12 15-6.8-2.4-12-7.5-12-15V8L18 3z" fill={`url(#${uid}-g)`} stroke="#451A03" strokeWidth="1.6" />
          <path d="M18 7.5L26 11v6.5c0 5-3.4 8.6-8 10.4-4.6-1.8-8-5.4-8-10.4V11l8-3.5z" fill="none" stroke="#FDBA74" strokeWidth="1.2" opacity="0.8" />
          <polygon points="18,12 20,16.5 24.5,17 21,20 22,24.5 18,22 14,24.5 15,20 11.5,17 16,16.5" fill="#FED7AA" />
        </svg>
      )

    case 'silver':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Bạc'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#F1F5F9" />
              <stop offset="50%" stopColor="#94A3B8" />
              <stop offset="100%" stopColor="#475569" />
            </linearGradient>
          </defs>
          <path d="M18 2.5L31 7.5l-1.5 11.5C28.8 25.5 24 30.5 18 33.5 12 30.5 7.2 25.5 6.5 19L5 7.5 18 2.5z" fill={`url(#${uid}-g)`} stroke="#334155" strokeWidth="1.6" />
          <path d="M18 7l8.5 3.4-1 8.1c-.5 4.4-3.4 7.7-7.5 9.6-4.1-1.9-7-5.2-7.5-9.6l-1-8.1L18 7z" fill="#E2E8F0" opacity="0.45" />
          <path d="M18 11l4.5 7-4.5 7-4.5-7L18 11z" fill="#FFFFFF" stroke="#475569" strokeWidth="1.1" />
        </svg>
      )

    case 'gold':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Vàng'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#FEF08A" />
              <stop offset="48%" stopColor="#F59E0B" />
              <stop offset="100%" stopColor="#B45309" />
            </linearGradient>
          </defs>
          <path d="M6 10l4-4 8-3 8 3 4 4-2 11c-1 6-5.5 10.5-10 12.5C13.5 31.5 9 27 8 21L6 10z" fill={`url(#${uid}-g)`} stroke="#78350F" strokeWidth="1.6" />
          <path d="M18 7.5l7 3-1.4 9.5c-.6 4-3 7-5.6 8.5-2.6-1.5-5-4.5-5.6-8.5L11 10.5l7-3z" fill="#FEF3C7" opacity="0.4" />
          <polygon points="18,10.5 20.4,15.5 26,16.2 21.8,20 22.9,25.5 18,22.8 13.1,25.5 14.2,20 10,16.2 15.6,15.5" fill="#FFFBEB" stroke="#92400E" strokeWidth="0.9" />
        </svg>
      )

    case 'platinum':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Bạch Kim'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#CFFAFE" />
              <stop offset="50%" stopColor="#06B6D4" />
              <stop offset="100%" stopColor="#155E75" />
            </linearGradient>
          </defs>
          <polygon points="18,2 31,9 29,23 18,34 7,23 5,9" fill={`url(#${uid}-g)`} stroke="#083344" strokeWidth="1.6" />
          <polygon points="18,6.5 26.5,11.5 25,21.5 18,28.5 11,21.5 9.5,11.5" fill="none" stroke="#ECFEFF" strokeWidth="1.2" />
          <polygon points="18,10 23.5,18 18,26 12.5,18" fill="#ECFEFF" stroke="#0E7490" strokeWidth="1.1" />
        </svg>
      )

    case 'emerald':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Ngọc Lục Bảo'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#6EE7B7" />
              <stop offset="50%" stopColor="#10B981" />
              <stop offset="100%" stopColor="#065F46" />
            </linearGradient>
          </defs>
          <path d="M18 2l5 4 7 2 1 11-5 9-8 6-8-6-5-9 1-11 7-2 5-4z" fill={`url(#${uid}-g)`} stroke="#022C22" strokeWidth="1.6" />
          <polygon points="18,8 25,13 23,23 18,28 13,23 11,13" fill="#A7F3D0" opacity="0.45" />
          <polygon points="18,11 22.5,15.5 21,22 18,25 15,22 13.5,15.5" fill="#ECFDF5" stroke="#047857" strokeWidth="1.1" />
        </svg>
      )

    case 'diamond':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Kim Cương'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#DBEAFE" />
              <stop offset="45%" stopColor="#3B82F6" />
              <stop offset="100%" stopColor="#1E3A8A" />
            </linearGradient>
          </defs>
          {/* side wings */}
          <path d="M2 12l7-2-2 10-5-3zM34 12l-7-2 2 10 5-3z" fill="#60A5FA" stroke="#1E3A8A" strokeWidth="1.1" />
          <polygon points="18,2 29,12 24,27 18,34 12,27 7,12" fill={`url(#${uid}-g)`} stroke="#172554" strokeWidth="1.6" />
          <polygon points="18,6 24.5,13 18,27 11.5,13" fill="#EFF6FF" opacity="0.88" />
          <path d="M11.5 13h13M18 6v21" stroke="#2563EB" strokeWidth="1" opacity="0.7" />
        </svg>
      )

    case 'master':
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Cao Thủ'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#F5D0FE" />
              <stop offset="48%" stopColor="#9333EA" />
              <stop offset="100%" stopColor="#4C1D95" />
            </linearGradient>
          </defs>
          {/* winged silhouette */}
          <path d="M1.5 11l9-3-1.5 12-6-3.5zM34.5 11l-9-3 1.5 12 6-3.5z" fill="#C084FC" stroke="#3B0764" strokeWidth="1.1" />
          <path d="M11 6l7-4 7 4 4 7-4 13-7 8-7-8-4-13 4-7z" fill={`url(#${uid}-g)`} stroke="#2E1065" strokeWidth="1.6" />
          <path d="M13 9l5-3 5 3-2 12-3 4-3-4-2-12z" fill="#FAF5FF" opacity="0.85" />
          <circle cx="18" cy="15" r="3.2" fill="#A855F7" stroke="#581C87" strokeWidth="1" />
        </svg>
      )

    case 'challenger':
    default:
      return (
        <svg width={size} height={size} viewBox="0 0 36 36" className={className} aria-label={title || 'Thách Đấu'}>
          <defs>
            <linearGradient id={`${uid}-g`} x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#FEF08A" />
              <stop offset="45%" stopColor="#F59E0B" />
              <stop offset="100%" stopColor="#DC2626" />
            </linearGradient>
            <linearGradient id={`${uid}-c`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#E0F2FE" />
              <stop offset="100%" stopColor="#2563EB" />
            </linearGradient>
          </defs>
          {/* celestial halo wings + crown */}
          <path d="M1 12l8-5 2 5-3 10-5-3zM35 12l-8-5-2 5 3 10 5-3z" fill="#FDE047" stroke="#9A3412" strokeWidth="1.1" />
          <path d="M11 7l3-4 4 3 4-3 3 4 3 6-3 12-7 9-7-9-3-12 3-6z" fill={`url(#${uid}-g)`} stroke="#7F1D1D" strokeWidth="1.5" />
          <polygon points="18,9.5 23,16 18,27 13,16" fill={`url(#${uid}-c)`} stroke="#FEF08A" strokeWidth="1.2" />
          <polygon points="18,12 20,16 18,22 16,16" fill="#FFFFFF" opacity="0.9" />
        </svg>
      )
  }
}

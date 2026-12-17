import { useEffect, useState } from 'react'

export type DeviceTier = 'compact-phone' | 'phone' | 'tablet' | 'desktop'
export type OsFamily = 'ios' | 'android' | 'desktop'

export interface AdaptiveViewportState {
  width: number
  height: number
  tier: DeviceTier
  os: OsFamily
  isMobile: boolean
  isCompactPhone: boolean
  isTablet: boolean
  isDesktop: boolean
  isLandscape: boolean
  isTouch: boolean
  isKeyboardOpen: boolean
}

function detectOsFamily(isTouch: boolean): OsFamily {
  if (typeof navigator === 'undefined') return 'desktop'
  const ua = navigator.userAgent || ''
  if (/iPad|iPhone|iPod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) {
    return 'ios'
  }
  if (/Android/i.test(ua)) {
    return 'android'
  }
  return isTouch ? 'android' : 'desktop'
}

function readViewportMetrics(): AdaptiveViewportState {
  if (typeof window === 'undefined') {
    return {
      width: 1280,
      height: 800,
      tier: 'desktop',
      os: 'desktop',
      isMobile: false,
      isCompactPhone: false,
      isTablet: false,
      isDesktop: true,
      isLandscape: true,
      isTouch: false,
      isKeyboardOpen: false,
    }
  }

  const vv = window.visualViewport
  const width = Math.round(vv?.width ?? window.innerWidth)
  const height = Math.round(vv?.height ?? window.innerHeight)
  const fullHeight = Math.round(window.innerHeight)

  const tier: DeviceTier =
    width < 390
      ? 'compact-phone'
      : width < 640
        ? 'phone'
        : width < 1024
          ? 'tablet'
          : 'desktop'

  const isTouch =
    (typeof window.matchMedia === 'function' && window.matchMedia('(pointer: coarse)').matches) ||
    (typeof navigator !== 'undefined' && navigator.maxTouchPoints > 0)

  const isKeyboardOpen = Boolean(vv && isTouch && fullHeight - vv.height > 140)
  const os = detectOsFamily(isTouch)

  return {
    width,
    height,
    tier,
    os,
    isMobile: width < 640,
    isCompactPhone: width < 390,
    isTablet: width >= 640 && width < 1024,
    isDesktop: width >= 1024,
    isLandscape: width > height,
    isTouch,
    isKeyboardOpen,
  }
}

export function useAdaptiveViewport(): AdaptiveViewportState {
  const [state, setState] = useState<AdaptiveViewportState>(() => readViewportMetrics())

  useEffect(() => {
    let rafId = 0

    const syncMetrics = () => {
      if (rafId) window.cancelAnimationFrame(rafId)
      rafId = window.requestAnimationFrame(() => {
        const next = readViewportMetrics()
        const root = document.documentElement
        root.style.setProperty('--tlt-vw', `${next.width}px`)
        root.style.setProperty('--tlt-vh', `${next.height}px`)
        root.dataset.deviceTier = next.tier
        root.dataset.os = next.os
        setState((prev) =>
          prev.width === next.width &&
          prev.height === next.height &&
          prev.tier === next.tier &&
          prev.isLandscape === next.isLandscape &&
          prev.isTouch === next.isTouch &&
          prev.isKeyboardOpen === next.isKeyboardOpen
            ? prev
            : next
        )
      })
    }

    syncMetrics()
    window.addEventListener('resize', syncMetrics, { passive: true })
    window.addEventListener('orientationchange', syncMetrics, { passive: true })
    const vv = window.visualViewport
    vv?.addEventListener('resize', syncMetrics, { passive: true })

    return () => {
      if (rafId) window.cancelAnimationFrame(rafId)
      window.removeEventListener('resize', syncMetrics)
      window.removeEventListener('orientationchange', syncMetrics)
      vv?.removeEventListener('resize', syncMetrics)
    }
  }, [])

  return state
}

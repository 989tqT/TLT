// format large numbers into compact k/m/b/t notation with clean rounding
const COMPACT_UNITS: { threshold: number; suffix: string }[] = [
  { threshold: 1_000_000_000_000, suffix: 'T' },
  { threshold: 1_000_000_000, suffix: 'B' },
  { threshold: 1_000_000, suffix: 'M' },
  { threshold: 1_000, suffix: 'K' },
]

export function formatCompactNumber(value: number): string {
  if (!Number.isFinite(value)) return '0'
  const sign = value < 0 ? '-' : ''
  const abs = Math.abs(value)
  if (abs < 1_000) {
    return `${sign}${Math.round(abs)}`
  }

  for (let i = 0; i < COMPACT_UNITS.length; i += 1) {
    const { threshold, suffix } = COMPACT_UNITS[i]
    if (abs >= threshold) {
      const scaled = abs / threshold
      const decimals = scaled >= 100 ? 0 : 1
      let rounded = Number(scaled.toFixed(decimals))
      // promote e.g. 999.95k -> 1m instead of 1000k
      if (rounded >= 1_000 && i > 0) {
        const upper = COMPACT_UNITS[i - 1]
        const upperScaled = abs / upper.threshold
        const upperRounded = Number(upperScaled.toFixed(upperScaled >= 100 ? 0 : 1))
        const upperText = Number.isInteger(upperRounded) ? String(upperRounded) : String(upperRounded)
        return `${sign}${upperText}${upper.suffix}`
      }
      const text = Number.isInteger(rounded) ? String(rounded) : String(rounded)
      return `${sign}${text}${suffix}`
    }
  }
  return `${sign}${Math.round(abs)}`
}

export function formatExactNumber(value: number): string {
  if (!Number.isFinite(value)) return '0'
  return new Intl.NumberFormat('vi-VN').format(Math.trunc(value))
}

export function formatStudyDuration(totalSeconds: number): string {
  const sec = Math.max(0, Math.round(totalSeconds || 0))
  if (sec < 60) return `${sec} giây`
  const mins = Math.floor(sec / 60)
  if (mins < 60) return `${mins} phút`
  const hrs = Math.floor(mins / 60)
  const remMins = mins % 60
  return remMins > 0 ? `${hrs} giờ ${remMins} phút` : `${hrs} giờ`
}

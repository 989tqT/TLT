import React, { useEffect, useMemo, useRef, useState } from 'react'
import { AlertCircle, Eraser, Maximize2, Sparkles, ZoomIn, ZoomOut } from 'lucide-react'
import type {
  GradedPart1Detail,
  GradedPart2Detail,
  GradedPart3Detail,
  OmrAdminMeta,
  UserAnswers,
} from '../types'

interface OmrSheetPaneProps {
  subjectName: string
  part1Count: number
  part2Count: number
  part3Count: number
  expectedSbd: string
  expectedMaDe: string
  omrSbdFilled: string
  omrMadeFilled: string
  omrMeta: OmrAdminMeta
  answers: UserAnswers
  locked?: boolean
  reviewDetails?: {
    part1: Record<string, GradedPart1Detail>
    part2: Record<string, GradedPart2Detail>
    part3: Record<string, GradedPart3Detail>
  }
  onChangeSbdFilled: (val: string) => void
  onChangeMadeFilled: (val: string) => void
  onChangeMeta: (patch: Partial<OmrAdminMeta>) => void
  onChangeAnswers: (next: UserAnswers) => void
}

const DIGITS = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] as const
const P1_OPTS = ['A', 'B', 'C', 'D'] as const
const P2_SUBS = ['a', 'b', 'c', 'd'] as const

const PART3_COL_ALLOWED: readonly Set<string>[] = [
  new Set(['-', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']),
  new Set([',', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']),
  new Set([',', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']),
  new Set(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']),
]

function splitDigits(val: string, len: number): (string | null)[] {
  const arr: (string | null)[] = Array.from({ length: len }, () => null)
  for (let i = 0; i < Math.min(val.length, len); i++) {
    const ch = val[i]
    if (ch && ch !== ' ' && ch !== '_') arr[i] = ch
  }
  return arr
}

function joinDigits(cols: (string | null)[]): string {
  // preserve positions using space for blank middle cells, trim trailing blanks
  let last = -1
  for (let i = cols.length - 1; i >= 0; i--) {
    if (cols[i]) {
      last = i
      break
    }
  }
  if (last === -1) return ''
  return cols
    .slice(0, last + 1)
    .map((c) => c ?? '_')
    .join('')
}

function sanitizePart3Input(raw: string): { value: string; error: string | null } {
  const norm = raw.replace(/\./g, ',').replace(/\s+/g, '')
  if (!norm) return { value: '', error: null }
  if (norm.length > 4) {
    return { value: norm.slice(0, 4), error: 'Tối đa 4 ký tự' }
  }
  let commaSeen = false
  for (let i = 0; i < norm.length; i++) {
    const ch = norm[i]
    if (!PART3_COL_ALLOWED[i].has(ch)) {
      return {
        value: '',
        error:
          ch === '-'
            ? "Dấu '-' chỉ được đặt ở cột 1"
            : ch === ','
              ? "Dấu ',' chỉ được đặt ở cột 2 hoặc 3"
              : `Ký tự '${ch}' không hợp lệ tại cột ${i + 1}`,
      }
    }
    if (ch === ',') {
      if (commaSeen) return { value: '', error: 'Chỉ được tối đa 1 dấu phẩy' }
      if (i === 1 && norm[0] === '-') return { value: '', error: "Không đặt dấu ',' ngay sau dấu '-'" }
      commaSeen = true
    }
  }
  return { value: norm, error: null }
}

export const OmrSheetPane: React.FC<OmrSheetPaneProps> = ({
  subjectName,
  part1Count,
  part2Count,
  part3Count,
  expectedSbd,
  expectedMaDe,
  omrSbdFilled,
  omrMadeFilled,
  omrMeta,
  answers,
  locked = false,
  reviewDetails,
  onChangeSbdFilled,
  onChangeMadeFilled,
  onChangeMeta,
  onChangeAnswers,
}) => {
  const scrollCanvasRef = useRef<HTMLDivElement | null>(null)
  const sheetRef = useRef<HTMLDivElement | null>(null)
  const [containerWidth, setContainerWidth] = useState<number>(740)
  const [sheetHeight, setSheetHeight] = useState<number>(0)
  const [zoomMode, setZoomMode] = useState<'auto' | 'manual'>('auto')
  const [manualZoom, setManualZoom] = useState<number>(92)
  const [part3Errors, setPart3Errors] = useState<Record<string, string>>({})
  const [sbdQuickDismissed, setSbdQuickDismissed] = useState<boolean>(false)
  const [madeQuickDismissed, setMadeQuickDismissed] = useState<boolean>(false)

  useEffect(() => {
    const canvasEl = scrollCanvasRef.current
    const sheetEl = sheetRef.current
    if (!canvasEl || typeof ResizeObserver === 'undefined') return

    const ro = new ResizeObserver((entries) => {
      for (const entry of entries) {
        if (entry.target === canvasEl) {
          const w = Math.floor(entry.contentRect.width)
          if (w > 120) setContainerWidth(w)
        } else if (entry.target === sheetEl) {
          const h = Math.ceil(entry.contentRect.height)
          if (h > 100) setSheetHeight(h)
        }
      }
    })
    ro.observe(canvasEl)
    if (sheetEl) ro.observe(sheetEl)
    return () => ro.disconnect()
  }, [])

  const autoFitZoom = useMemo(() => {
    const pad = containerWidth < 460 ? 12 : 24
    const ratio = Math.floor(((containerWidth - pad) / 720) * 100)
    return Math.max(40, Math.min(108, ratio))
  }, [containerWidth])

  const effectiveZoom = zoomMode === 'auto' ? autoFitZoom : manualZoom
  const scale = effectiveZoom / 100

  const isExtendedOmr = part1Count > 40 || part2Count > 8 || part3Count > 6
  const p1Blocks = Math.max(4, Math.ceil(part1Count / 10))
  const p1TotalSlots = p1Blocks * 10
  const p2PairBlocks = Math.max(4, Math.ceil(part2Count / 2))
  const p2TotalSlots = p2PairBlocks * 2
  const p3TotalSlots = Math.max(6, part3Count)

  const jumpOmrTo = (anchorId: string) => {
    const el = document.getElementById(anchorId)
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  const sbdCols = useMemo(() => splitDigits(omrSbdFilled, 6), [omrSbdFilled])
  const madeCols = useMemo(() => splitDigits(omrMadeFilled, 3), [omrMadeFilled])

  const sbdOk = omrSbdFilled === expectedSbd
  const madeOk = omrMadeFilled === expectedMaDe

  const filledStats = useMemo(() => {
    let p1 = 0
    for (let i = 1; i <= part1Count; i++) {
      if ((answers.part1[String(i)]?.length ?? 0) > 0) p1++
    }
    let p2 = 0
    for (let i = 1; i <= part2Count; i++) {
      const sub = answers.part2[String(i)]
      if (sub && P2_SUBS.every((k) => sub[k] === 'Đ' || sub[k] === 'S')) p2++
    }
    let p3 = 0
    for (let i = 1; i <= part3Count; i++) {
      if ((answers.part3[String(i)] ?? '').trim().length > 0) p3++
    }
    return { done: p1 + p2 + p3, total: part1Count + part2Count + part3Count, p1, p2, p3 }
  }, [answers, part1Count, part2Count, part3Count])

  const toggleSbdCell = (colIdx: number, digit: string) => {
    if (locked) return
    const next = [...sbdCols]
    next[colIdx] = next[colIdx] === digit ? null : digit
    onChangeSbdFilled(joinDigits(next))
  }

  const toggleMadeCell = (colIdx: number, digit: string) => {
    if (locked) return
    const next = [...madeCols]
    next[colIdx] = next[colIdx] === digit ? null : digit
    onChangeMadeFilled(joinDigits(next))
  }

  const togglePart1 = (qNo: number, opt: 'A' | 'B' | 'C' | 'D') => {
    if (locked || qNo > part1Count) return
    const key = String(qNo)
    const cur = answers.part1[key] ?? []
    const nextChoice = cur.includes(opt) ? [] : [opt]
    onChangeAnswers({
      ...answers,
      part1: { ...answers.part1, [key]: nextChoice },
    })
  }

  const handlePart1KeyDown = (e: React.KeyboardEvent, qNo: number, optIdx: number) => {
    if (locked) return
    let targetQ = qNo
    let targetOpt = optIdx
    if (e.key === 'ArrowRight') targetOpt = (optIdx + 1) % 4
    else if (e.key === 'ArrowLeft') targetOpt = (optIdx + 3) % 4
    else if (e.key === 'ArrowDown') targetQ = Math.min(part1Count, qNo + 1)
    else if (e.key === 'ArrowUp') targetQ = Math.max(1, qNo - 1)
    else return
    e.preventDefault()
    const el = document.getElementById(`omr-p1-${targetQ}-${P1_OPTS[targetOpt]}`)
    el?.focus()
  }

  const togglePart2 = (qNo: number, sub: 'a' | 'b' | 'c' | 'd', choice: 'Đ' | 'S') => {
    if (locked || qNo > part2Count) return
    const key = String(qNo)
    const curQ = answers.part2[key] ?? { a: null, b: null, c: null, d: null }
    const nextVal = curQ[sub] === choice ? null : choice
    onChangeAnswers({
      ...answers,
      part2: {
        ...answers.part2,
        [key]: { ...curQ, [sub]: nextVal },
      },
    })
  }

  const setPart3String = (qNo: number, rawInput: string) => {
    if (locked || qNo > part3Count) return
    const key = String(qNo)
    const { value, error } = sanitizePart3Input(rawInput)
    if (error && !value && rawInput.trim() !== '') {
      setPart3Errors((prev) => ({ ...prev, [key]: error }))
      return
    }
    setPart3Errors((prev) => {
      const cp = { ...prev }
      if (error) cp[key] = error
      else delete cp[key]
      return cp
    })
    onChangeAnswers({
      ...answers,
      part3: { ...answers.part3, [key]: value },
    })
  }

  const togglePart3Bubble = (qNo: number, colIdx: number, ch: string) => {
    if (locked || qNo > part3Count) return
    if (!PART3_COL_ALLOWED[colIdx].has(ch)) return
    const key = String(qNo)
    const curVal = answers.part3[key] ?? ''
    const cols: (string | null)[] = splitDigits(curVal, 4)

    if (cols[colIdx] === ch) {
      cols[colIdx] = null
    } else {
      // ensure single comma rule across cols 1 and 2
      if (ch === ',') {
        if (colIdx === 1 && cols[2] === ',') cols[2] = null
        if (colIdx === 2 && cols[1] === ',') cols[1] = null
      }
      cols[colIdx] = ch
    }

    // compact left-aligned while preserving intended column order
    const compact = cols.filter((c): c is string => Boolean(c)).join('')
    // verify compact obeys column rules; if user clicked col 2 before col 0, keep exact sparse or compact
    const checkCompact = sanitizePart3Input(compact)
    if (!checkCompact.error) {
      setPart3Errors((prev) => {
        const cp = { ...prev }
        delete cp[key]
        return cp
      })
      onChangeAnswers({
        ...answers,
        part3: { ...answers.part3, [key]: checkCompact.value },
      })
    } else {
      // keep raw column string with warning so user sees mismatch
      const rawJoined = joinDigits(cols)
      setPart3Errors((prev) => ({ ...prev, [key]: checkCompact.error || 'Sai định dạng cột OMR' }))
      onChangeAnswers({
        ...answers,
        part3: { ...answers.part3, [key]: rawJoined },
      })
    }
  }

  return (
    <div className="flex flex-col h-full min-h-0 overflow-hidden bg-[#DCE1E7] min-w-0">
      {/* OMR utility toolbar */}
      <div className="sticky top-0 z-10 bg-white border-b border-slate-300 px-2.5 sm:px-3 py-1.5 sm:py-2 flex flex-wrap items-center justify-between gap-1.5 sm:gap-2 text-xs">
        <div className="flex items-center gap-1.5 sm:gap-2">
          <span className="font-bold text-slate-900 hidden sm:inline">Phiếu TLTN chuẩn 2026–2027</span>
          <span className="font-bold text-slate-900 sm:hidden">Phiếu OMR</span>
          <span className="px-2 py-0.5 rounded bg-slate-100 border border-slate-300 font-mono tabular-nums text-slate-800 text-[11px] sm:text-xs">
            Tô {filledStats.done}/{filledStats.total}
          </span>
          {!locked && (
            <span className="hidden xl:inline text-slate-500">
              (Nhấp ô tròn để tô 2B • Nhấp lại để tẩy)
            </span>
          )}
        </div>

        <div className="flex flex-wrap items-center gap-1 sm:gap-1.5">
          <div className="inline-flex items-center rounded border border-slate-300 bg-white">
            <button
              type="button"
              data-testid="btn-omr-autofit"
              onClick={() => setZoomMode('auto')}
              className={`px-1.5 py-1 text-[10px] font-semibold border-r border-slate-200 inline-flex items-center gap-0.5 ${
                zoomMode === 'auto' ? 'bg-blue-600 text-white' : 'text-slate-700 hover:bg-slate-100'
              }`}
              title="Tự động co vừa khít chiều rộng màn hình"
            >
              <Maximize2 className="w-3 h-3" />
              <span className="hidden sm:inline">Vừa</span>
            </button>
            <button
              type="button"
              data-testid="btn-omr-zoom-out"
              onClick={() => {
                setZoomMode('manual')
                setManualZoom(Math.max(40, effectiveZoom - 10))
              }}
              className="p-1 hover:bg-slate-100 text-slate-700"
              title="Thu nhỏ"
            >
              <ZoomOut className="w-3.5 h-3.5" />
            </button>
            <span
              data-testid="omr-zoom-pct"
              className="px-1.5 font-mono tabular-nums text-[11px] font-semibold border-x border-slate-200"
            >
              {effectiveZoom}%
            </span>
            <button
              type="button"
              data-testid="btn-omr-zoom-in"
              onClick={() => {
                setZoomMode('manual')
                setManualZoom(Math.min(150, effectiveZoom + 10))
              }}
              className="p-1 hover:bg-slate-100 text-slate-700"
              title="Phóng to"
            >
              <ZoomIn className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      </div>

      {isExtendedOmr && (
        <div className="bg-emerald-50/90 border-b border-emerald-200 px-3 py-1.5 flex flex-wrap items-center gap-1 text-[11px] font-mono">
          <span className="font-sans font-semibold text-emerald-900 mr-1">Nhảy nhanh OMR:</span>
          <button type="button" onClick={() => jumpOmrTo('omr-sec-header')} className="px-1.5 py-0.5 rounded bg-white border border-emerald-300 hover:bg-emerald-100 text-emerald-950">
            SBD/Mã
          </button>
          {Array.from({ length: Math.ceil(part1Count / 40) }, (_, g) => {
            const lo = g * 40 + 1
            const hi = Math.min(part1Count, (g + 1) * 40)
            return (
              <button
                key={g}
                type="button"
                onClick={() => jumpOmrTo(`omr-p1-block-${g * 4}`)}
                className="px-1.5 py-0.5 rounded bg-white border border-emerald-300 hover:bg-emerald-100 text-emerald-950"
              >
                P.I {lo}–{hi}
              </button>
            )
          })}
          <button type="button" onClick={() => jumpOmrTo('omr-sec-p2')} className="px-1.5 py-0.5 rounded bg-white border border-emerald-300 hover:bg-emerald-100 text-emerald-950">
            P.II (1–{part2Count})
          </button>
          <button type="button" onClick={() => jumpOmrTo('omr-sec-p3')} className="px-1.5 py-0.5 rounded bg-white border border-emerald-300 hover:bg-emerald-100 text-emerald-950">
            P.III (1–{part3Count})
          </button>
        </div>
      )}

      {/* Scrollable paper canvas with adaptive ResizeObserver auto-fit */}
      <div ref={scrollCanvasRef} className="flex-1 overflow-auto touch-scroll p-1.5 sm:p-4">
        <div
          className="mx-auto transition-[width,height] duration-100"
          style={{
            width: `${Math.round(720 * scale)}px`,
            height: sheetHeight > 0 ? `${Math.round(sheetHeight * scale)}px` : undefined,
          }}
        >
          <div
            ref={sheetRef}
            style={{
              width: '720px',
              transform: `scale(${scale})`,
              transformOrigin: 'top left',
            }}
          >
            {/* THE AUTHENTIC OMR PAPER SHEET */}
          <div
            data-testid="omr-sheet-paper"
            className="omr-paper relative border border-slate-800 px-6 py-5 text-[#111827] select-none"
          >
            {/* 4 corner OMR registration black squares */}
            <div className="absolute top-3 left-3 w-4 h-4 bg-black" aria-hidden="true" />
            <div className="absolute top-3 right-3 w-4 h-4 bg-black" aria-hidden="true" />
            <div className="absolute bottom-3 left-3 w-4 h-4 bg-black" aria-hidden="true" />
            <div className="absolute bottom-3 right-3 w-4 h-4 bg-black" aria-hidden="true" />

            {/* Sheet title */}
            <div id="omr-sec-header" className="text-center font-serif mb-2 px-6">
              <h1 className="text-[20px] font-bold tracking-wide uppercase">PHIẾU TRẢ LỜI TRẮC NGHIỆM</h1>
              <div className="mt-1 flex flex-wrap items-center justify-center gap-x-4 gap-y-1 text-[12px]">
                <label className="inline-flex items-center gap-1">
                  <span>Kỳ thi:</span>
                  <input
                    type="text"
                    disabled={locked}
                    value={omrMeta.exam_name}
                    onChange={(e) => onChangeMeta({ exam_name: e.target.value })}
                    className="border-b border-dotted border-slate-700 bg-transparent px-1 w-56 text-[12px] focus:outline-none focus:border-blue-700"
                  />
                </label>
              </div>
              <div className="mt-1 flex flex-wrap items-center justify-between gap-2 text-[12px] px-1">
                <label className="inline-flex items-center gap-1">
                  <span>Bài thi / Môn thi:</span>
                  <span className="border-b border-dotted border-slate-700 px-1.5 font-bold">{subjectName}</span>
                </label>
                <label className="inline-flex items-center gap-1">
                  <span>Ngày thi:</span>
                  <input
                    type="text"
                    disabled={locked}
                    value={omrMeta.exam_date}
                    onChange={(e) => onChangeMeta({ exam_date: e.target.value })}
                    className="border-b border-dotted border-slate-700 bg-transparent px-1 w-28 text-center text-[12px] focus:outline-none focus:border-blue-700"
                  />
                </label>
              </div>
            </div>

            {/* TOP ADMINISTRATIVE + MỤC 7 (SBD 6 cols) + MỤC 8 (MÃ ĐỀ 3 cols) */}
            <div className="grid grid-cols-12 gap-0 border-[1.5px] border-black mb-3 text-[11.5px]">
              {/* Left supervisor & score boxes */}
              <div className="col-span-2 border-r border-black flex flex-col font-serif">
                <div className="flex-1 border-b border-black p-1.5 text-center flex flex-col justify-between min-h-[78px]">
                  <span className="font-bold text-[11px]">Giám thị 01</span>
                  <span className="text-[10px] italic text-slate-400">(Ký, ghi rõ họ tên)</span>
                </div>
                <div className="flex-1 border-b border-black p-1.5 text-center flex flex-col justify-between min-h-[78px]">
                  <span className="font-bold text-[11px]">Giám thị 02</span>
                  <span className="text-[10px] italic text-slate-400">(Ký, ghi rõ họ tên)</span>
                </div>
                <div className="h-[66px] p-1.5 text-center flex flex-col justify-between">
                  <span className="font-bold text-[11px]">Điểm</span>
                  <span className="text-base font-bold text-red-700 font-mono">
                    {reviewDetails ? '' : ''}
                  </span>
                </div>
              </div>

              {/* Center items 1..6 */}
              <div className="col-span-5 border-r border-black p-2.5 flex flex-col justify-between font-serif space-y-1.5">
                <label className="flex items-baseline gap-1">
                  <span className="shrink-0">1. Hội đồng thi:</span>
                  <input
                    type="text"
                    disabled={locked}
                    value={omrMeta.council}
                    onChange={(e) => onChangeMeta({ council: e.target.value })}
                    className="w-full border-b border-dotted border-slate-700 bg-transparent text-[11.5px] focus:outline-none focus:border-blue-700"
                  />
                </label>
                <label className="flex items-baseline gap-1">
                  <span className="shrink-0">2. Điểm thi:</span>
                  <input
                    type="text"
                    disabled={locked}
                    value={omrMeta.site}
                    onChange={(e) => onChangeMeta({ site: e.target.value })}
                    className="w-full border-b border-dotted border-slate-700 bg-transparent text-[11.5px] focus:outline-none focus:border-blue-700"
                  />
                </label>
                <div className="flex items-baseline gap-2">
                  <label className="flex items-baseline gap-1 flex-1">
                    <span className="shrink-0">3. Phòng thi số:</span>
                    <input
                      type="text"
                      disabled={locked}
                      value={omrMeta.room_number}
                      onChange={(e) => onChangeMeta({ room_number: e.target.value })}
                      className="w-full border-b border-dotted border-slate-700 bg-transparent font-bold text-[11.5px] focus:outline-none"
                    />
                  </label>
                  <label className="flex items-baseline gap-1 w-20">
                    <span className="shrink-0">Lớp:</span>
                    <input
                      type="text"
                      disabled={locked}
                      value={omrMeta.class_name}
                      onChange={(e) => onChangeMeta({ class_name: e.target.value })}
                      className="w-full border-b border-dotted border-slate-700 bg-transparent text-[11.5px] focus:outline-none"
                    />
                  </label>
                </div>
                <label className="flex items-baseline gap-1">
                  <span className="shrink-0">4. Họ và tên:</span>
                  <input
                    type="text"
                    disabled={locked}
                    value={omrMeta.full_name}
                    onChange={(e) => onChangeMeta({ full_name: e.target.value })}
                    className="w-full border-b border-dotted border-slate-700 bg-transparent font-bold text-[11.5px] focus:outline-none"
                  />
                </label>
                <div className="flex items-baseline gap-1">
                  <span className="shrink-0">5. Ngày sinh:</span>
                  <input
                    type="text"
                    disabled={locked}
                    value={omrMeta.dob}
                    onChange={(e) => onChangeMeta({ dob: e.target.value })}
                    className="w-24 border-b border-dotted border-slate-700 bg-transparent text-[11.5px] focus:outline-none"
                  />
                  <select
                    disabled={locked}
                    value={omrMeta.gender}
                    onChange={(e) => onChangeMeta({ gender: e.target.value })}
                    className="border-b border-dotted border-slate-700 bg-transparent text-[11.5px] focus:outline-none"
                  >
                    <option value="">--</option>
                    <option value="Nam">Nam</option>
                    <option value="Nữ">Nữ</option>
                  </select>
                </div>
                <label className="flex items-baseline gap-1">
                  <span className="shrink-0">6. Chữ kí thí sinh:</span>
                  <input
                    type="text"
                    disabled={locked}
                    placeholder="Ký tên..."
                    value={omrMeta.signature}
                    onChange={(e) => onChangeMeta({ signature: e.target.value })}
                    className="w-full border-b border-dotted border-slate-700 bg-transparent italic text-[11.5px] focus:outline-none"
                  />
                </label>
              </div>

              {/* Mục 7: Số báo danh (6 cols × 10 rows 0-9) + hover quick-fill overlay */}
              <div className="col-span-3 border-r border-black p-2 flex flex-col items-center relative group">
                <div className="w-full flex items-center justify-between mb-1">
                  <span className="font-serif font-bold text-[11px]">7. Số báo danh</span>
                  <span
                    data-testid="omr-sbd-status"
                    className={`text-[10px] font-mono px-1 rounded ${
                      sbdOk ? 'bg-emerald-100 text-emerald-800' : 'bg-amber-100 text-amber-800'
                    }`}
                  >
                    {sbdOk ? 'Khớp' : expectedSbd}
                  </span>
                </div>

                {!locked && !sbdQuickDismissed && !sbdOk && (
                  <button
                    type="button"
                    data-testid="btn-quickfill-sbd"
                    onClick={() => {
                      onChangeSbdFilled(expectedSbd)
                      setSbdQuickDismissed(true)
                    }}
                    className="absolute inset-x-2 top-1/2 -translate-y-1/2 z-10 inline-flex items-center justify-center gap-1 px-2 py-1.5 rounded shadow-md border border-blue-500 bg-blue-600/95 text-white text-[10.5px] font-sans font-bold opacity-0 group-hover:opacity-100 group-focus-within:opacity-100 focus:opacity-100 [@media(hover:none)]:opacity-95 transition-opacity duration-150"
                    title="Tự động tô đúng Số báo danh"
                  >
                    <Sparkles className="w-3 h-3 shrink-0" />
                    <span>Tô nhanh SBD</span>
                  </button>
                )}

                {/* Top 6 digit display boxes */}
                <div className="flex items-center gap-1 mb-1.5">
                  <div className="w-3 h-3 bg-black mr-0.5 shrink-0" />
                  <div className="grid grid-cols-6 border border-black">
                    {sbdCols.map((d, ci) => (
                      <div
                        key={ci}
                        className="w-[21px] h-[22px] border-r last:border-r-0 border-black flex items-center justify-center font-mono font-bold text-[12px] bg-white"
                      >
                        {d ?? ''}
                      </div>
                    ))}
                  </div>
                </div>

                {/* 10 rows 0-9 */}
                <div className="space-y-[3px]">
                  {DIGITS.map((dg) => (
                    <div key={dg} className="flex items-center gap-1">
                      <span className="w-3.5 text-right font-mono font-bold text-[10.5px] leading-none">{dg}</span>
                      <div className="grid grid-cols-6 gap-[4px]">
                        {sbdCols.map((selectedDigit, ci) => {
                          const isFilled = selectedDigit === dg
                          return (
                            <button
                              key={ci}
                              type="button"
                              disabled={locked}
                              data-testid={`omr-sbd-c${ci}-d${dg}`}
                              aria-label={`SBD cột ${ci + 1} số ${dg}`}
                              aria-pressed={isFilled}
                              onClick={() => toggleSbdCell(ci, dg)}
                              className={`omr-bubble ${isFilled ? 'omr-bubble-filled' : ''}`}
                            />
                          )
                        })}
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Mục 8: Mã đề (3 cols × 10 rows 0-9) + hover quick-fill overlay */}
              <div className="col-span-2 p-2 flex flex-col items-center relative group">
                <div className="w-full flex items-center justify-between mb-1">
                  <span className="font-serif font-bold text-[11px]">8. Mã đề</span>
                  <span
                    data-testid="omr-made-status"
                    className={`text-[10px] font-mono px-1 rounded ${
                      madeOk ? 'bg-emerald-100 text-emerald-800' : 'bg-amber-100 text-amber-800'
                    }`}
                  >
                    {madeOk ? 'Khớp' : expectedMaDe}
                  </span>
                </div>

                {!locked && !madeQuickDismissed && !madeOk && (
                  <button
                    type="button"
                    data-testid="btn-quickfill-made"
                    onClick={() => {
                      onChangeMadeFilled(expectedMaDe)
                      setMadeQuickDismissed(true)
                    }}
                    className="absolute inset-x-1.5 top-1/2 -translate-y-1/2 z-10 inline-flex items-center justify-center gap-1 px-1.5 py-1.5 rounded shadow-md border border-blue-500 bg-blue-600/95 text-white text-[10px] font-sans font-bold opacity-0 group-hover:opacity-100 group-focus-within:opacity-100 focus:opacity-100 [@media(hover:none)]:opacity-95 transition-opacity duration-150 whitespace-nowrap"
                    title="Tự động tô đúng Mã đề"
                  >
                    <Sparkles className="w-3 h-3 shrink-0" />
                    <span>Tô nhanh</span>
                  </button>
                )}

                {/* Top 3 digit boxes */}
                <div className="flex items-center gap-1 mb-1.5">
                  <div className="w-3 h-3 bg-black mr-0.5 shrink-0" />
                  <div className="grid grid-cols-3 border border-black">
                    {madeCols.map((d, ci) => (
                      <div
                        key={ci}
                        className="w-[21px] h-[22px] border-r last:border-r-0 border-black flex items-center justify-center font-mono font-bold text-[12px] bg-white"
                      >
                        {d ?? ''}
                      </div>
                    ))}
                  </div>
                </div>

                {/* 10 rows 0-9 */}
                <div className="space-y-[3px]">
                  {DIGITS.map((dg) => (
                    <div key={dg} className="flex items-center gap-1">
                      <span className="w-3.5 text-right font-mono font-bold text-[10.5px] leading-none">{dg}</span>
                      <div className="grid grid-cols-3 gap-[4px]">
                        {madeCols.map((selectedDigit, ci) => {
                          const isFilled = selectedDigit === dg
                          return (
                            <button
                              key={ci}
                              type="button"
                              disabled={locked}
                              data-testid={`omr-made-c${ci}-d${dg}`}
                              aria-label={`Mã đề cột ${ci + 1} số ${dg}`}
                              aria-pressed={isFilled}
                              onClick={() => toggleMadeCell(ci, dg)}
                              className={`omr-bubble ${isFilled ? 'omr-bubble-filled' : ''}`}
                            />
                          )
                        })}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* PHẦN I: 4 columns × 10 questions (auto-expands cleanly for 150-question bank) */}
            <div className="mb-3">
              <div className="flex items-center justify-between mb-1">
                <span className="font-serif font-bold text-[12.5px] uppercase">PHẦN I</span>
                <span className="text-[10.5px] text-slate-600">
                  Kích hoạt: Câu 1 – Câu {part1Count}
                  {part1Count < p1TotalSlots ? ` (Câu ${part1Count + 1}–${p1TotalSlots} khóa)` : ' (Mở rộng toàn bộ)'}
                </span>
              </div>

              <div className="grid grid-cols-4 gap-2">
                {Array.from({ length: p1Blocks }, (_, blockIdx) => {
                  const startQ = blockIdx * 10 + 1
                  return (
                    <div
                      key={blockIdx}
                      id={`omr-p1-block-${blockIdx}`}
                      className="border-[1.25px] border-black p-1.5 bg-white/80"
                    >
                      {/* Header row with black fiducial + A B C D */}
                      <div className="grid grid-cols-[24px_repeat(4,1fr)] items-center mb-1.5">
                        <div className="w-3 h-3 bg-black mx-auto" />
                        {P1_OPTS.map((lbl) => (
                          <span key={lbl} className="text-center font-serif font-bold text-[11px]">
                            {lbl}
                          </span>
                        ))}
                      </div>

                      <div className="space-y-[4px]">
                        {Array.from({ length: 10 }, (_, rIdx) => {
                          const qNo = startQ + rIdx
                          const active = qNo <= part1Count
                          const key = String(qNo)
                          const selArr = answers.part1[key] ?? []
                          const rev = reviewDetails?.part1?.[key]

                          return (
                            <div
                              key={qNo}
                              className={`grid grid-cols-[24px_repeat(4,1fr)] items-center ${
                                active ? '' : 'opacity-30'
                              }`}
                            >
                              <span className="text-right pr-1.5 font-serif font-bold text-[11px] tabular-nums">
                                {qNo}
                              </span>
                              {P1_OPTS.map((opt, optIdx) => {
                                const isFilled = selArr.includes(opt)
                                let stateCls = isFilled ? 'omr-bubble-filled' : ''
                                if (rev && active) {
                                  if (isFilled && rev.correct === opt) stateCls = 'omr-bubble-correct'
                                  else if (isFilled && rev.correct !== opt) stateCls = 'omr-bubble-wrong'
                                  else if (!isFilled && rev.correct === opt) stateCls = 'omr-bubble-missed'
                                }
                                return (
                                  <div key={opt} className="flex justify-center">
                                    <button
                                      id={`omr-p1-${qNo}-${opt}`}
                                      type="button"
                                      disabled={locked || !active}
                                      data-testid={`omr-p1-q${qNo}-${opt}`}
                                      aria-label={`Phần I Câu ${qNo} phương án ${opt}`}
                                      aria-pressed={isFilled}
                                      onClick={() => togglePart1(qNo, opt)}
                                      onKeyDown={(e) => handlePart1KeyDown(e, qNo, optIdx)}
                                      className={`omr-bubble ${stateCls}`}
                                    />
                                  </div>
                                )
                              })}
                            </div>
                          )
                        })}
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>

            {/* PHẦN II: paired blocks (auto-expands cleanly for 16-question bank) */}
            <div id="omr-sec-p2" className="mb-3">
              <div className="flex items-center justify-between mb-1">
                <span className="font-serif font-bold text-[12.5px] uppercase">PHẦN II</span>
                <span className="text-[10.5px] text-slate-600">
                  Kích hoạt: Câu 1 – Câu {part2Count}
                  {part2Count < p2TotalSlots ? ` (Câu ${part2Count + 1}–${p2TotalSlots} khóa)` : ''}
                </span>
              </div>

              <div className="grid grid-cols-4 gap-2">
                {Array.from({ length: p2PairBlocks }, (_, pairIdx) => {
                  const qLeft = pairIdx * 2 + 1
                  const qRight = pairIdx * 2 + 2
                  const leftActive = qLeft <= part2Count
                  const rightActive = qRight <= part2Count

                  return (
                    <div key={pairIdx} className="border-[1.25px] border-black p-1.5 bg-white/80">
                      {/* Header row: Câu X | Câu Y */}
                      <div className="grid grid-cols-[18px_1fr_1px_1fr] items-center text-center font-serif mb-0.5">
                        <div />
                        <span className={`font-bold text-[11px] ${leftActive ? '' : 'opacity-30'}`}>Câu {qLeft}</span>
                        <div className="bg-slate-400 h-3.5" />
                        <span className={`font-bold text-[11px] ${rightActive ? '' : 'opacity-30'}`}>Câu {qRight}</span>
                      </div>

                      <div className="grid grid-cols-[18px_1fr_1fr_1px_1fr_1fr] items-center text-center text-[9.5px] font-serif mb-1">
                        <div className="w-2.5 h-2.5 bg-black mx-auto" />
                        <span className={leftActive ? '' : 'opacity-30'}>Đúng</span>
                        <span className={leftActive ? '' : 'opacity-30'}>Sai</span>
                        <div className="bg-slate-300 h-3" />
                        <span className={rightActive ? '' : 'opacity-30'}>Đúng</span>
                        <span className={rightActive ? '' : 'opacity-30'}>Sai</span>
                      </div>

                      <div className="space-y-[5px]">
                        {P2_SUBS.map((sub) => {
                          const renderPairBubbles = (qNo: number, active: boolean) => {
                            const key = String(qNo)
                            const sel = answers.part2[key]?.[sub] ?? null
                            const revSub = reviewDetails?.part2?.[key]?.subitems?.[sub]

                            return (['Đ', 'S'] as const).map((choice) => {
                              const isFilled = sel === choice
                              let stateCls = isFilled ? 'omr-bubble-filled' : ''
                              if (revSub && active) {
                                if (isFilled && revSub.correct === choice) stateCls = 'omr-bubble-correct'
                                else if (isFilled && revSub.correct !== choice) stateCls = 'omr-bubble-wrong'
                                else if (!isFilled && revSub.correct === choice) stateCls = 'omr-bubble-missed'
                              }
                              return (
                                <div key={`${qNo}-${choice}`} className={`flex justify-center ${active ? '' : 'opacity-30'}`}>
                                  <button
                                    type="button"
                                    disabled={locked || !active}
                                    data-testid={`omr-p2-q${qNo}-${sub}-${choice === 'Đ' ? 'D' : 'S'}`}
                                    aria-label={`Phần II Câu ${qNo} ý ${sub} chọn ${choice === 'Đ' ? 'Đúng' : 'Sai'}`}
                                    aria-pressed={isFilled}
                                    onClick={() => togglePart2(qNo, sub, choice)}
                                    className={`omr-bubble ${stateCls}`}
                                  />
                                </div>
                              )
                            })
                          }

                          return (
                            <div key={sub} className="grid grid-cols-[18px_1fr_1fr_1px_1fr_1fr] items-center">
                              <span className="font-serif font-bold text-[11px] text-center">{sub})</span>
                              {renderPairBubbles(qLeft, leftActive)}
                              <div className="bg-slate-300 h-4" />
                              {renderPairBubbles(qRight, rightActive)}
                            </div>
                          )
                        })}
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>

            {/* PHẦN III: 4 top char boxes + exact MOE bubble grid (expands cleanly for 11-question bank) */}
            <div id="omr-sec-p3" className="mb-2">
              <div className="flex items-center justify-between mb-1">
                <span className="font-serif font-bold text-[12.5px] uppercase">PHẦN III</span>
                <span className="text-[10.5px] text-slate-600">
                  Đồng bộ 2 chiều: Nhập số trên ô vuông hoặc nhấp tô ô tròn bên dưới (Hàng `-`: cột 1 • Hàng `,`: cột 2–3)
                </span>
              </div>

              <div className="grid grid-cols-6 gap-1.5">
                {Array.from({ length: p3TotalSlots }, (_, idx) => idx + 1).map((qNo) => {
                  const key = String(qNo)
                  const active = qNo <= part3Count
                  const curVal = answers.part3[key] ?? ''
                  const cols = splitDigits(curVal, 4)
                  const errMsg = part3Errors[key]
                  const rev = reviewDetails?.part3?.[key]

                  return (
                    <div
                      key={qNo}
                      className={`border-[1.25px] border-black p-1.5 bg-white/85 flex flex-col items-center ${
                        active ? '' : 'opacity-30'
                      }`}
                    >
                      <div className="w-full flex items-center justify-between mb-1">
                        <div className="w-2.5 h-2.5 bg-black" />
                        <span className="font-serif font-bold text-[11px]">Câu {qNo}</span>
                        {!locked && curVal ? (
                          <button
                            type="button"
                            onClick={() => setPart3String(qNo, '')}
                            className="text-slate-400 hover:text-red-600"
                            title="Xóa ô trả lời"
                          >
                            <Eraser className="w-3 h-3" />
                          </button>
                        ) : (
                          <span className="w-3" />
                        )}
                      </div>

                      {/* Direct 2-way synced input displaying as 4-cell box */}
                      <input
                        type="text"
                        inputMode="decimal"
                        maxLength={4}
                        disabled={locked || !active}
                        data-testid={`omr-p3-input-q${qNo}`}
                        value={curVal.replace(/_/g, ' ')}
                        onChange={(e) => setPart3String(qNo, e.target.value)}
                        placeholder="____"
                        aria-label={`Nhập đáp án Phần III Câu ${qNo}`}
                        className={`w-[88px] h-[24px] mb-1.5 border border-black text-center font-mono font-bold text-[13px] tracking-[0.28em] pl-[0.28em] bg-white focus:outline-none focus:ring-2 focus:ring-blue-600 ${
                          rev
                            ? rev.is_correct
                              ? 'bg-emerald-50 border-emerald-700 text-emerald-900'
                              : 'bg-red-50 border-red-700 text-red-900'
                            : errMsg
                              ? 'border-red-600 bg-red-50'
                              : ''
                        }`}
                      />

                      {errMsg && (
                        <div
                          data-testid={`omr-p3-err-q${qNo}`}
                          className="text-[9px] text-red-700 font-medium text-center leading-tight mb-1 flex items-center gap-0.5"
                        >
                          <AlertCircle className="w-2.5 h-2.5 shrink-0" />
                          <span>{errMsg}</span>
                        </div>
                      )}

                      {rev && !rev.is_correct && (
                        <div className="text-[10px] font-mono font-bold text-emerald-800 bg-emerald-100 px-1.5 rounded mb-1">
                          ĐA: {rev.correct}
                        </div>
                      )}

                      {/* Row 1: '-' ONLY in column 1 */}
                      <div className="space-y-[3px]">
                        <div className="grid grid-cols-[12px_repeat(4,18px)] items-center gap-[2px]">
                          <span className="font-mono font-bold text-[11px] text-center">-</span>
                          <div className="flex justify-center">
                            <button
                              type="button"
                              disabled={locked || !active}
                              data-testid={`omr-p3-q${qNo}-c0-minus`}
                              aria-label={`Phần III Câu ${qNo} cột 1 dấu trừ`}
                              aria-pressed={cols[0] === '-'}
                              onClick={() => togglePart3Bubble(qNo, 0, '-')}
                              className={`omr-bubble ${cols[0] === '-' ? 'omr-bubble-filled' : ''}`}
                            />
                          </div>
                          <div />
                          <div />
                          <div />
                        </div>

                        {/* Row 2: ',' ONLY in columns 2 and 3 */}
                        <div className="grid grid-cols-[12px_repeat(4,18px)] items-center gap-[2px]">
                          <span className="font-mono font-bold text-[11px] text-center">,</span>
                          <div />
                          <div className="flex justify-center">
                            <button
                              type="button"
                              disabled={locked || !active}
                              data-testid={`omr-p3-q${qNo}-c1-comma`}
                              aria-label={`Phần III Câu ${qNo} cột 2 dấu phẩy`}
                              aria-pressed={cols[1] === ','}
                              onClick={() => togglePart3Bubble(qNo, 1, ',')}
                              className={`omr-bubble ${cols[1] === ',' ? 'omr-bubble-filled' : ''}`}
                            />
                          </div>
                          <div className="flex justify-center">
                            <button
                              type="button"
                              disabled={locked || !active}
                              data-testid={`omr-p3-q${qNo}-c2-comma`}
                              aria-label={`Phần III Câu ${qNo} cột 3 dấu phẩy`}
                              aria-pressed={cols[2] === ','}
                              onClick={() => togglePart3Bubble(qNo, 2, ',')}
                              className={`omr-bubble ${cols[2] === ',' ? 'omr-bubble-filled' : ''}`}
                            />
                          </div>
                          <div />
                        </div>

                        {/* Rows 0..9: all 4 columns */}
                        {DIGITS.map((dg) => (
                          <div key={dg} className="grid grid-cols-[12px_repeat(4,18px)] items-center gap-[2px]">
                            <span className="font-mono font-bold text-[10px] text-center leading-none">{dg}</span>
                            {[0, 1, 2, 3].map((ci) => {
                              const isFilled = cols[ci] === dg
                              return (
                                <div key={ci} className="flex justify-center">
                                  <button
                                    type="button"
                                    disabled={locked || !active}
                                    data-testid={`omr-p3-q${qNo}-c${ci}-d${dg}`}
                                    aria-label={`Phần III Câu ${qNo} cột ${ci + 1} số ${dg}`}
                                    aria-pressed={isFilled}
                                    onClick={() => togglePart3Bubble(qNo, ci, dg)}
                                    className={`omr-bubble ${isFilled ? 'omr-bubble-filled' : ''}`}
                                  />
                                </div>
                              )
                            })}
                          </div>
                        ))}
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>

            {/* Bottom edge OMR scanner timing markers (matches official sheet footer) */}
            <div className="flex items-center justify-around pt-3 px-14" aria-hidden="true">
              <div className="w-3 h-3 bg-black" />
              <div className="w-3 h-3 bg-black" />
              <div className="w-3 h-3 bg-black" />
              <div className="w-3 h-3 bg-black" />
            </div>
          </div>
          </div>
        </div>
      </div>
    </div>
  )
}

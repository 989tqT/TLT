import React, { useEffect, useMemo, useRef, useState } from 'react'
import { ArrowUp, ChevronDown, ChevronUp, FileText, Flag, Hand, Maximize2, MousePointer, X } from 'lucide-react'
import type { ExamPayload, UserAnswers } from '../types'
import { MathText } from '../utils/mathRender'

interface ExamPaperPaneProps {
  exam: ExamPayload
  roomNumber: string
  sbd: string
  fullName: string
  answers: UserAnswers
  flagged: Set<string>
  onToggleFlag: (key: string) => void
  onSelectPart1Quick?: (qNo: string, opt: 'A' | 'B' | 'C' | 'D') => void
  locked?: boolean
}

type FilterMode = 'all' | 'unanswered' | 'flagged'

export const ExamPaperPane: React.FC<ExamPaperPaneProps> = ({
  exam,
  roomNumber,
  sbd,
  fullName,
  answers,
  flagged,
  onToggleFlag,
  locked,
}) => {
  const [filter, setFilter] = useState<FilterMode>('all')
  const [lightboxImg, setLightboxImg] = useState<{ url: string; alt: string } | null>(null)
  const [dragMode, setDragMode] = useState<boolean>(() =>
    typeof window !== 'undefined' && typeof window.matchMedia === 'function'
      ? !window.matchMedia('(pointer: coarse)').matches
      : true
  )
  const [isDragging, setIsDragging] = useState<boolean>(false)
  const [scrollPct, setScrollPct] = useState<number>(0)
  const [showAllNavPills, setShowAllNavPills] = useState<boolean>(false)

  const scrollRef = useRef<HTMLDivElement | null>(null)
  const dragStateRef = useRef<{
    active: boolean
    moved: boolean
    startX: number
    startY: number
    startScrollLeft: number
    startScrollTop: number
    lastY: number
    lastTime: number
    velocityY: number
    suppressClickUntil: number
    rafId: number | null
  }>({
    active: false,
    moved: false,
    startX: 0,
    startY: 0,
    startScrollLeft: 0,
    startScrollTop: 0,
    lastY: 0,
    lastTime: 0,
    velocityY: 0,
    suppressClickUntil: 0,
    rafId: null,
  })

  useEffect(() => {
    const st = dragStateRef.current
    return () => {
      if (st.rafId !== null) {
        window.cancelAnimationFrame(st.rafId)
      }
    }
  }, [])

  const stopInertia = () => {
    const st = dragStateRef.current
    if (st.rafId !== null) {
      window.cancelAnimationFrame(st.rafId)
      st.rafId = null
    }
  }

  const updateScrollPct = () => {
    const el = scrollRef.current
    if (!el) return
    const maxScroll = el.scrollHeight - el.clientHeight
    setScrollPct(maxScroll > 0 ? Math.round((el.scrollTop / maxScroll) * 100) : 0)
  }

  const handlePaperMouseDown = (e: React.MouseEvent<HTMLDivElement>) => {
    const isMiddle = e.button === 1
    const isLeftDrag = e.button === 0 && dragMode
    if (!isMiddle && !isLeftDrag) return

    const target = e.target as HTMLElement | null
    if (!isMiddle && target?.closest('button, a, input, select, textarea')) {
      if (!target.closest('[data-draggable-figure="true"]')) return
    }

    const el = scrollRef.current
    if (!el) return

    stopInertia()
    const st = dragStateRef.current
    st.active = true
    st.moved = false
    st.startX = e.clientX
    st.startY = e.clientY
    st.startScrollLeft = el.scrollLeft
    st.startScrollTop = el.scrollTop
    st.lastY = e.clientY
    st.lastTime = performance.now()
    st.velocityY = 0
    setIsDragging(true)
    if (isMiddle) e.preventDefault()
  }

  useEffect(() => {
    const onMove = (e: MouseEvent) => {
      const st = dragStateRef.current
      const el = scrollRef.current
      if (!st.active || !el) return

      const dx = e.clientX - st.startX
      const dy = e.clientY - st.startY
      if (!st.moved && (Math.abs(dx) >= 5 || Math.abs(dy) >= 5)) {
        st.moved = true
      }

      const now = performance.now()
      const dt = Math.max(8, now - st.lastTime)
      const instantV = (st.lastY - e.clientY) / dt
      st.velocityY = st.velocityY * 0.45 + instantV * 0.55
      st.lastY = e.clientY
      st.lastTime = now

      el.scrollTop = st.startScrollTop - dy
      el.scrollLeft = st.startScrollLeft - dx
      e.preventDefault()
    }

    const onUp = () => {
      const st = dragStateRef.current
      const el = scrollRef.current
      if (!st.active) return
      st.active = false
      setIsDragging(false)

      if (st.moved) {
        st.suppressClickUntil = performance.now() + 180
        let v = Math.max(-2.6, Math.min(2.6, st.velocityY))
        let prevTs = performance.now()
        let frames = 0
        const step = (ts: number) => {
          frames += 1
          const dt = Math.min(32, ts - prevTs)
          prevTs = ts
          if (!el || Math.abs(v) < 0.04 || frames > 45) {
            st.rafId = null
            return
          }
          el.scrollTop += v * dt
          v *= 0.9
          st.rafId = window.requestAnimationFrame(step)
        }
        if (Math.abs(v) > 0.12) {
          st.rafId = window.requestAnimationFrame(step)
        }
      }
    }

    window.addEventListener('mousemove', onMove, { passive: false })
    window.addEventListener('mouseup', onUp)
    return () => {
      window.removeEventListener('mousemove', onMove)
      window.removeEventListener('mouseup', onUp)
    }
  }, [])

  const handlePaperClickCapture = (e: React.MouseEvent<HTMLDivElement>) => {
    if (performance.now() < dragStateRef.current.suppressClickUntil) {
      e.stopPropagation()
      e.preventDefault()
    }
  }

  const scrollByStep = (deltaY: number) => {
    stopInertia()
    scrollRef.current?.scrollBy({ top: deltaY, behavior: 'smooth' })
  }

  const scrollToTop = () => {
    stopInertia()
    scrollRef.current?.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const isP1Answered = (n: number) => (answers.part1[String(n)]?.length ?? 0) > 0
  const isP2Answered = (n: number) => {
    const sub = answers.part2[String(n)]
    if (!sub) return false
    return (['a', 'b', 'c', 'd'] as const).every((k) => sub[k] === 'Đ' || sub[k] === 'S')
  }
  const isP3Answered = (n: number) => (answers.part3[String(n)] ?? '').trim().length > 0

  const navItems = useMemo(() => {
    const list: { key: string; label: string; part: number; answered: boolean; isFlagged: boolean }[] = []
    exam.part1.forEach((q) => {
      const k = `P1_${q.number}`
      list.push({ key: k, label: `I.${q.number}`, part: 1, answered: isP1Answered(q.number), isFlagged: flagged.has(k) })
    })
    exam.part2.forEach((q) => {
      const k = `P2_${q.number}`
      list.push({ key: k, label: `II.${q.number}`, part: 2, answered: isP2Answered(q.number), isFlagged: flagged.has(k) })
    })
    exam.part3.forEach((q) => {
      const k = `P3_${q.number}`
      list.push({ key: k, label: `III.${q.number}`, part: 3, answered: isP3Answered(q.number), isFlagged: flagged.has(k) })
    })
    return list
  }, [exam, answers, flagged])

  const shouldShow = (key: string, answered: boolean) => {
    if (filter === 'unanswered') return !answered
    if (filter === 'flagged') return flagged.has(key)
    return true
  }

  const scrollToQuestion = (key: string) => {
    const el = document.getElementById(`exam-q-${key}`)
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  const unansweredCount = navItems.filter((x) => !x.answered).length
  const flaggedCount = navItems.filter((x) => x.isFlagged).length
  const isMath = exam.subject === 'T12'

  // section heading class mirroring the exact compiled T12 & VL12 PDF styles
  const sectionHeadingCls = isMath
    ? 'font-serif font-bold text-[15.5px] uppercase text-[#0F3D75] border-b-[1.5px] border-[#0F3D75] pb-1 mb-1.5 tracking-[0.2px]'
    : 'font-sans font-bold text-[15px] text-[#1E3A8A] border-l-4 border-[#1D4ED8] pl-2.5 py-0.5 mb-1.5'

  return (
    <div className="flex flex-col h-full min-h-0 overflow-hidden bg-[#F3F4F6] lg:border-r border-slate-300 min-w-0">
      {/* compact filter + drag toggle + quick jump bar */}
      <div className="sticky top-0 z-10 bg-white border-b border-slate-300 px-2.5 sm:px-3 py-1.5 sm:py-2 space-y-1.5 sm:space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-1.5 sm:gap-2">
          <div className="inline-flex rounded border border-slate-300 overflow-hidden text-[11px] sm:text-xs font-medium">
            <button
              type="button"
              onClick={() => setFilter('all')}
              className={`px-2 sm:px-2.5 py-1 ${filter === 'all' ? 'bg-slate-900 text-white' : 'bg-white text-slate-700 hover:bg-slate-100'}`}
            >
              Tất cả ({navItems.length})
            </button>
            <button
              type="button"
              onClick={() => setFilter('unanswered')}
              className={`px-2 sm:px-2.5 py-1 border-l border-slate-300 ${
                filter === 'unanswered' ? 'bg-blue-700 text-white' : 'bg-white text-slate-700 hover:bg-slate-100'
              }`}
            >
              Chưa làm ({unansweredCount})
            </button>
            <button
              type="button"
              onClick={() => setFilter('flagged')}
              className={`px-2 sm:px-2.5 py-1 border-l border-slate-300 ${
                filter === 'flagged' ? 'bg-amber-600 text-white' : 'bg-white text-slate-700 hover:bg-slate-100'
              }`}
            >
              Nghi vấn ({flaggedCount})
            </button>
          </div>

          <div className="flex items-center gap-1.5">
            <button
              type="button"
              data-testid="btn-toggle-drag-scroll"
              onClick={() => {
                stopInertia()
                setDragMode((v) => !v)
              }}
              className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded border text-xs font-semibold transition-colors ${
                dragMode
                  ? 'bg-blue-50 border-blue-400 text-blue-900 hover:bg-blue-100'
                  : 'bg-white border-slate-300 text-slate-700 hover:bg-slate-100'
              }`}
              title={
                dragMode
                  ? 'Đang bật chế độ kéo-vuốt đề bằng chuột (nhấn giữ chuột trái rồi kéo). Bấm để chuyển sang Chọn chữ.'
                  : 'Đang ở chế độ chọn văn bản. Bấm để bật kéo-vuốt đề bằng chuột.'
              }
            >
              {dragMode ? <Hand className="w-3.5 h-3.5 text-blue-700" /> : <MousePointer className="w-3.5 h-3.5" />}
              <span>{dragMode ? 'Vuốt đề (Bật)' : 'Chọn chữ'}</span>
            </button>

            {exam.source_pdf_url && (
              <a
                href={exam.source_pdf_url}
                target="_blank"
                rel="noreferrer"
                data-testid="link-source-pdf"
                className="inline-flex items-center gap-1 px-2 py-1 rounded border border-slate-300 bg-white hover:bg-slate-100 text-[11px] font-semibold text-slate-700"
                title={`Mở tài liệu gốc (${exam.source_pdf_name?.replace(/\.pdf$/i, '') || ''})`}
              >
                <FileText className="w-3.5 h-3.5 text-blue-700" />
                <span className="hidden sm:inline">Bản gốc</span>
              </a>
            )}
          </div>
        </div>

        {navItems.length > 45 && !showAllNavPills ? (
          <div className="flex flex-wrap items-center gap-1.5 text-[11px] font-mono">
            <span className="font-sans text-slate-500">Nhảy nhanh đề:</span>
            {[1, 41, 81, 121].map((startNum) =>
              startNum <= exam.part1.length ? (
                <button
                  key={startNum}
                  type="button"
                  onClick={() => scrollToQuestion(`P1_${startNum}`)}
                  className="px-2 py-0.5 rounded bg-slate-100 border border-slate-300 text-slate-800 hover:border-blue-500"
                >
                  P.I ({startNum}–{Math.min(exam.part1.length, startNum + 39)})
                </button>
              ) : null
            )}
            <button
              type="button"
              onClick={() => scrollToQuestion('P2_1')}
              className="px-2 py-0.5 rounded bg-blue-50 border border-blue-300 text-blue-900 hover:bg-blue-100"
            >
              P.II (1–{exam.part2.length})
            </button>
            <button
              type="button"
              onClick={() => scrollToQuestion('P3_1')}
              className="px-2 py-0.5 rounded bg-emerald-50 border border-emerald-300 text-emerald-900 hover:bg-emerald-100"
            >
              P.III (1–{exam.part3.length})
            </button>
            <button
              type="button"
              onClick={() => setShowAllNavPills(true)}
              className="font-sans text-blue-700 hover:underline ml-auto"
            >
              Mở đủ {navItems.length} ô
            </button>
          </div>
        ) : (
          <div className="flex flex-wrap gap-1 max-h-[110px] overflow-y-auto">
            {navItems.map((it) => (
              <button
                key={it.key}
                type="button"
                onClick={() => scrollToQuestion(it.key)}
                className={`px-1.5 py-0.5 text-[11px] font-mono rounded border tabular-nums transition-colors ${
                  it.isFlagged
                    ? 'bg-amber-100 border-amber-500 text-amber-900 font-bold'
                    : it.answered
                      ? 'bg-emerald-50 border-emerald-400 text-emerald-900 font-semibold'
                      : 'bg-white border-slate-300 text-slate-600 hover:border-blue-500'
                }`}
              >
                {it.label}
              </button>
            ))}
            {navItems.length > 45 && (
              <button
                type="button"
                onClick={() => setShowAllNavPills(false)}
                className="font-sans text-[11px] text-blue-700 hover:underline px-1.5"
              >
                Thu gọn
              </button>
            )}
          </div>
        )}
      </div>

      {/* official exam paper canvas matching compiled T12 & VL12 PDF typography + grab-to-drag */}
      <div className="relative flex-1 min-h-0 overflow-hidden">
        <div
          ref={scrollRef}
          data-testid="exam-paper-scroll"
          onMouseDown={handlePaperMouseDown}
          onClickCapture={handlePaperClickCapture}
          onScroll={updateScrollPct}
          onDragStart={(e) => {
            if (dragMode) e.preventDefault()
          }}
          className={`absolute inset-0 overflow-y-auto overscroll-contain touch-scroll p-2 sm:p-5 ${
            dragMode ? (isDragging ? 'cursor-grabbing select-none' : 'cursor-grab select-none') : ''
          }`}
        >
          <article
            className={`bg-white border border-slate-300 shadow-sm max-w-[820px] mx-auto px-3.5 py-4 sm:px-10 sm:py-7 text-[#0F172A] ${
              isMath
                ? 'font-serif text-[14.2px] sm:text-[15.2px] leading-[1.52] exam-paper-t12'
                : 'font-sans text-[13.5px] sm:text-[14.2px] leading-[1.5] exam-paper-vl12'
            }`}
          >
            {/* TRẠM LUYỆN THI signature 2-column header */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 border-b-2 border-slate-800 pb-3 mb-4 font-serif items-center">
              <div className="text-center flex flex-col items-center">
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded border border-slate-800/80 bg-slate-50 shadow-[1px_1px_0_#0f172a]">
                  <svg
                    viewBox="0 0 36 36"
                    className="w-6 h-6 shrink-0"
                    aria-hidden="true"
                  >
                    <rect x="2" y="2" width="32" height="32" rx="7" fill="#0F3D75" />
                    <path
                      d="M9 12h18M18 12v14"
                      stroke="#FFFFFF"
                      strokeWidth="2.4"
                      strokeLinecap="round"
                    />
                    <path
                      d="M11 21c3.5-2.5 10.5-2.5 14 0"
                      fill="none"
                      stroke="#93C5FD"
                      strokeWidth="1.8"
                      strokeLinecap="round"
                    />
                    <circle cx="27" cy="24" r="2.2" fill="#FBBF24" />
                  </svg>
                  <div className="text-left leading-tight">
                    <div className="font-sans text-[11px] font-extrabold tracking-[0.14em] uppercase text-[#0F3D75]">
                      TRẠM LUYỆN THI
                    </div>
                    <div className="font-serif italic text-[9.5px] text-slate-600">
                      Học liệu &amp; Đánh giá Năng lực
                    </div>
                  </div>
                </div>
                <div className="text-xs font-semibold mt-1.5">PHÒNG THI SỐ: {roomNumber}</div>
                <div className="text-[11px] italic text-slate-600 mt-0.5">
                  ({exam.source_code === '114' || exam.source_code === '115' ? 'Đề chính thức — chuẩn gốc Sở GD&ĐT' : 'Đề dự đoán — cấu trúc 2026–2027'})
                </div>
              </div>
              <div className="text-center">
                <div className="text-xs font-bold uppercase">
                  {exam.source_code === '114'
                    ? 'SỞ GD&ĐT QUẢNG NINH — ĐỀ CHÍNH THỨC (16/12/2026)'
                    : exam.source_code === '115'
                    ? 'SỞ GD&ĐT HÀ NỘI — ĐỀ CHÍNH THỨC (18/12/2026)'
                    : 'ĐỀ DỰ ĐOÁN CUỐI HỌC KÌ I — NĂM HỌC 2026–2027'}
                </div>
                <div className="text-sm font-bold text-slate-900 mt-0.5">MÔN: {exam.subject_name.toUpperCase()}</div>
                <div className="text-xs italic">Thời gian làm bài: {exam.duration_minutes} phút (không kể thời gian phát đề)</div>
              </div>
            </div>

            <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-serif border-b border-slate-300 pb-2.5 mb-5">
              <div>
                <strong>Họ và tên thí sinh:</strong>{' '}
                {fullName ? (
                  fullName
                ) : (
                  <span className="inline-block min-w-[96px] sm:min-w-[160px] border-b border-dotted border-slate-500">&nbsp;</span>
                )}{' '}
                &nbsp;|&nbsp; <strong>SBD:</strong>{' '}
                <span className="font-mono font-bold">{sbd}</span>
              </div>
              <div className="flex items-center gap-2">
                {exam.is_mutated && (
                  <span
                    data-testid="badge-mutated-exam"
                    className="px-2 py-0.5 rounded bg-amber-100 border border-amber-400 text-amber-900 font-sans font-bold text-[11px]"
                  >
                    Biến thể số liệu ({exam.mutated_question_count || 0} câu)
                  </span>
                )}
                <div className="px-2.5 py-0.5 border-2 border-slate-900 font-bold text-sm font-mono">
                  MÃ ĐỀ: {exam.ma_de}
                </div>
              </div>
            </div>

            {exam.preamble && (
              <div className="mb-4 text-[13.5px] italic text-slate-700">
                <MathText text={exam.preamble} />
              </div>
            )}

            {/* PART I — clean PDF print flow */}
            <section className="mb-7">
              <h2 className={sectionHeadingCls}>
                PHẦN I. {isMath ? 'CÂU TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN' : 'Câu trắc nghiệm nhiều phương án lựa chọn'} (
                {(exam.part1.length * exam.scoring.part1_points_each).toFixed(1).replace('.', ',')} điểm)
              </h2>
              <p className="text-[13px] italic text-slate-700 mb-3.5">
                Thí sinh trả lời từ câu 1 đến câu {exam.part1.length}. Mỗi câu hỏi thí sinh chỉ chọn một phương án (
                {exam.scoring.part1_points_each.toFixed(2).replace('.', ',')} điểm/câu).
              </p>

              <div className="space-y-4">
                {exam.part1.map((q) => {
                  const key = `P1_${q.number}`
                  const ans = isP1Answered(q.number)
                  if (!shouldShow(key, ans)) return null
                  const isFlg = flagged.has(key)
                  const selectedArr = answers.part1[String(q.number)] ?? []

                  return (
                    <div
                      key={key}
                      id={`exam-q-${key}`}
                      className={`py-1.5 px-2 -mx-2 rounded transition-colors ${
                        isFlg ? 'bg-amber-50/80 ring-1 ring-amber-300' : ''
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex-1 min-w-0 text-justify">
                          <span className="font-bold text-[#0F172A] mr-1.5">Câu {q.number}.</span>
                          {exam.is_comprehensive && q.orig_label && (
                            <span className="inline-block align-middle mr-1.5 text-[10.5px] font-sans font-mono px-1 py-0.2 rounded bg-slate-100 border border-slate-300 text-slate-600">
                              {q.orig_label}
                            </span>
                          )}
                          {selectedArr.length > 0 && (
                            <span className="inline-block align-middle mr-1.5 text-[11px] font-sans font-mono px-1.5 py-0.5 rounded bg-emerald-50 border border-emerald-300 text-emerald-800">
                              Đã tô: {selectedArr.join(',')}
                            </span>
                          )}
                          <MathText text={q.stem} className="inline [&>p:first-child]:inline" />
                        </div>
                        <button
                          type="button"
                          disabled={locked}
                          onClick={() => onToggleFlag(key)}
                          className={`shrink-0 inline-flex items-center gap-1 font-sans text-[11px] px-1.5 py-0.5 rounded border ${
                            isFlg
                              ? 'bg-amber-500 text-white border-amber-600'
                              : 'bg-white text-slate-400 border-transparent hover:border-amber-300 hover:text-amber-700'
                          }`}
                          title="Đánh dấu câu nghi vấn"
                        >
                          <Flag className="w-3 h-3" />
                        </button>
                      </div>

                      {q.images.length > 0 && (
                        <div className="my-3 flex flex-col items-center gap-2">
                          {q.images.map((img, i) => (
                            <figure key={i} className="text-center max-w-[82%]">
                              <button
                                type="button"
                                data-draggable-figure="true"
                                onClick={() => setLightboxImg({ url: img.url, alt: img.alt })}
                                className={`group relative bg-white ${
                                  isMath ? 'p-1 hover:ring-1 hover:ring-blue-400 rounded' : 'border border-slate-300 rounded p-1.5 hover:border-blue-500'
                                }`}
                              >
                                <img
                                  src={img.url}
                                  alt={img.alt}
                                  className="max-h-[280px] w-auto mx-auto object-contain"
                                  loading="lazy"
                                />
                                <span className="absolute bottom-2 right-2 bg-slate-900/75 text-white font-sans text-[10px] px-1.5 py-0.5 rounded opacity-0 group-hover:opacity-100 inline-flex items-center gap-1">
                                  <Maximize2 className="w-3 h-3" /> Phóng to
                                </span>
                              </button>
                              {img.alt && (
                                <figcaption className="text-[12px] italic text-[#475569] mt-1">{img.alt}</figcaption>
                              )}
                            </figure>
                          ))}
                        </div>
                      )}

                      <ul className="mt-1.5 pl-5 list-disc space-y-1">
                        {q.options.map((opt) => (
                          <li key={opt.label} className="pl-0.5">
                            <span className="font-bold mr-1">{opt.label}.</span>
                            <MathText text={opt.text} className="inline [&>p]:inline" />
                          </li>
                        ))}
                      </ul>
                    </div>
                  )
                })}
              </div>
            </section>

            {/* PART II — clean PDF print flow */}
            <section className="mb-7">
              <h2 className={sectionHeadingCls}>
                PHẦN II. {isMath ? 'CÂU TRẮC NGHIỆM ĐÚNG SAI' : 'Câu trắc nghiệm đúng sai'} (4,0 điểm)
              </h2>
              <p className="text-[13px] italic text-slate-700 mb-3.5">
                Thí sinh trả lời từ câu 1 đến câu {exam.part2.length}. Trong mỗi ý <strong>a), b), c), d)</strong> ở mỗi câu, thí sinh chọn <strong>Đúng</strong> hoặc <strong>Sai</strong>.
              </p>

              <div className="space-y-5">
                {exam.part2.map((q) => {
                  const key = `P2_${q.number}`
                  const ans = isP2Answered(q.number)
                  if (!shouldShow(key, ans)) return null
                  const isFlg = flagged.has(key)

                  return (
                    <div
                      key={key}
                      id={`exam-q-${key}`}
                      className={`py-1.5 px-2 -mx-2 rounded transition-colors ${
                        isFlg ? 'bg-amber-50/80 ring-1 ring-amber-300' : ''
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex-1 min-w-0 text-justify">
                          <span className="font-bold text-[#0F172A] mr-1.5">Câu {q.number}.</span>
                          {exam.is_comprehensive && q.orig_label && (
                            <span className="inline-block align-middle mr-1.5 text-[10.5px] font-sans font-mono px-1 py-0.2 rounded bg-slate-100 border border-slate-300 text-slate-600">
                              {q.orig_label}
                            </span>
                          )}
                          <MathText text={q.stem} className="inline [&>p:first-child]:inline" />
                        </div>
                        <button
                          type="button"
                          disabled={locked}
                          onClick={() => onToggleFlag(key)}
                          className={`shrink-0 inline-flex items-center gap-1 font-sans text-[11px] px-1.5 py-0.5 rounded border ${
                            isFlg
                              ? 'bg-amber-500 text-white border-amber-600'
                              : 'bg-white text-slate-400 border-transparent hover:border-amber-300 hover:text-amber-700'
                          }`}
                          title="Đánh dấu câu nghi vấn"
                        >
                          <Flag className="w-3 h-3" />
                        </button>
                      </div>

                      {q.images.length > 0 && (
                        <div className="my-3 flex flex-col items-center gap-2">
                          {q.images.map((img, i) => (
                            <figure key={i} className="text-center max-w-[92%]">
                              <button
                                type="button"
                                data-draggable-figure="true"
                                onClick={() => setLightboxImg({ url: img.url, alt: img.alt })}
                                className={`group relative bg-white ${
                                  isMath ? 'p-1 hover:ring-1 hover:ring-blue-400 rounded' : 'border border-slate-300 rounded p-1.5 hover:border-blue-500'
                                }`}
                              >
                                <img
                                  src={img.url}
                                  alt={img.alt}
                                  className="max-h-[300px] w-auto mx-auto object-contain"
                                  loading="lazy"
                                />
                                <span className="absolute bottom-2 right-2 bg-slate-900/75 text-white font-sans text-[10px] px-1.5 py-0.5 rounded opacity-0 group-hover:opacity-100 inline-flex items-center gap-1">
                                  <Maximize2 className="w-3 h-3" /> Phóng to
                                </span>
                              </button>
                              {img.alt && (
                                <figcaption className="text-[12px] italic text-[#475569] mt-1">{img.alt}</figcaption>
                              )}
                            </figure>
                          ))}
                        </div>
                      )}

                      <ul className="mt-2 pl-5 list-disc space-y-1.5 text-justify">
                        {q.subitems.map((sub) => (
                          <li key={sub.label} className="pl-0.5">
                            <span className="font-bold mr-1">{sub.label})</span>
                            <MathText text={sub.text} className="inline [&>p]:inline" />
                          </li>
                        ))}
                      </ul>
                    </div>
                  )
                })}
              </div>
            </section>

            {/* PART III — clean PDF print flow */}
            <section className="mb-5">
              <h2 className={sectionHeadingCls}>
                PHẦN III. {isMath ? 'CÂU TRẮC NGHIỆM TRẢ LỜI NGẮN' : 'Câu trắc nghiệm trả lời ngắn'} (
                {(exam.part3.length * exam.scoring.part3_points_each).toFixed(1).replace('.', ',')} điểm)
              </h2>
              <p className="text-[13px] italic text-slate-700 mb-3.5">
                Thí sinh trả lời từ câu 1 đến câu {exam.part3.length}. Điền kết quả số (tối đa 4 ký tự, không ghi đơn vị đo), mỗi câu đúng được{' '}
                {exam.scoring.part3_points_each.toFixed(2).replace('.', ',')} điểm.
              </p>

              <div className="space-y-4">
                {exam.part3.map((q) => {
                  const key = `P3_${q.number}`
                  const ans = isP3Answered(q.number)
                  if (!shouldShow(key, ans)) return null
                  const isFlg = flagged.has(key)
                  const curVal = answers.part3[String(q.number)] ?? ''

                  return (
                    <div
                      key={key}
                      id={`exam-q-${key}`}
                      className={`py-1.5 px-2 -mx-2 rounded transition-colors ${
                        isFlg ? 'bg-amber-50/80 ring-1 ring-amber-300' : ''
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex-1 min-w-0 text-justify">
                          <span className="font-bold text-[#0F172A] mr-1.5">Câu {q.number}.</span>
                          {exam.is_comprehensive && q.orig_label && (
                            <span className="inline-block align-middle mr-1.5 text-[10.5px] font-sans font-mono px-1 py-0.2 rounded bg-slate-100 border border-slate-300 text-slate-600">
                              {q.orig_label}
                            </span>
                          )}
                          {curVal && (
                            <span className="inline-block align-middle mr-1.5 text-[11px] font-sans font-mono px-1.5 py-0.5 rounded bg-emerald-50 border border-emerald-300 text-emerald-800">
                              Đã điền: {curVal}
                            </span>
                          )}
                          <MathText text={q.stem} className="inline [&>p:first-child]:inline" />
                        </div>
                        <button
                          type="button"
                          disabled={locked}
                          onClick={() => onToggleFlag(key)}
                          className={`shrink-0 inline-flex items-center gap-1 font-sans text-[11px] px-1.5 py-0.5 rounded border ${
                            isFlg
                              ? 'bg-amber-500 text-white border-amber-600'
                              : 'bg-white text-slate-400 border-transparent hover:border-amber-300 hover:text-amber-700'
                          }`}
                          title="Đánh dấu câu nghi vấn"
                        >
                          <Flag className="w-3 h-3" />
                        </button>
                      </div>

                      {q.images.length > 0 && (
                        <div className="my-3 flex flex-col items-center gap-2">
                          {q.images.map((img, i) => (
                            <figure key={i} className="text-center max-w-[85%]">
                              <button
                                type="button"
                                data-draggable-figure="true"
                                onClick={() => setLightboxImg({ url: img.url, alt: img.alt })}
                                className={`group relative bg-white ${
                                  isMath ? 'p-1 hover:ring-1 hover:ring-blue-400 rounded' : 'border border-slate-300 rounded p-1.5 hover:border-blue-500'
                                }`}
                              >
                                <img
                                  src={img.url}
                                  alt={img.alt}
                                  className="max-h-[280px] w-auto mx-auto object-contain"
                                  loading="lazy"
                                />
                                <span className="absolute bottom-2 right-2 bg-slate-900/75 text-white font-sans text-[10px] px-1.5 py-0.5 rounded opacity-0 group-hover:opacity-100 inline-flex items-center gap-1">
                                  <Maximize2 className="w-3 h-3" /> Phóng to
                                </span>
                              </button>
                              {img.alt && (
                                <figcaption className="text-[12px] italic text-[#475569] mt-1">{img.alt}</figcaption>
                              )}
                            </figure>
                          ))}
                        </div>
                      )}
                    </div>
                  )
                })}
              </div>
            </section>

            {/* Footer matching PDF print stamp */}
            <div className="pt-3 border-t border-slate-300 flex flex-wrap items-center justify-between gap-2">
              <span className="italic text-xs text-slate-500">
                --- HẾT --- (Thí sinh không được sử dụng tài liệu. Giám thị không giải thích gì thêm.)
              </span>
              {exam.exam_stamp && (
                <span
                  data-testid="exam-qti-footer"
                  className={
                    isMath
                      ? 'inline-block border border-[#0F3D75] bg-[#F8FAFC] text-[#0F3D75] font-mono font-bold text-[11px] px-2.5 py-0.5 rounded tracking-wide'
                      : 'inline-block border border-slate-300 bg-slate-50 text-slate-700 font-mono font-bold text-[11px] px-2.5 py-0.5 rounded tracking-wide'
                  }
                >
                  {exam.exam_stamp}
                </span>
              )}
            </div>
          </article>
        </div>

        {/* floating mouse scroll helper */}
        <div className="absolute bottom-3 right-4 z-10 flex items-center gap-1 bg-white/95 backdrop-blur border border-slate-300 rounded-md shadow-md px-1.5 py-1 text-[11px] font-mono text-slate-700">
          <span className="px-1 tabular-nums text-slate-500" title="Vị trí cuộn đề">
            {scrollPct}%
          </span>
          <button
            type="button"
            data-testid="btn-scroll-up"
            onClick={() => scrollByStep(-360)}
            className="p-1 rounded hover:bg-slate-100 text-slate-700"
            title="Cuộn lên"
          >
            <ChevronUp className="w-3.5 h-3.5" />
          </button>
          <button
            type="button"
            data-testid="btn-scroll-down"
            onClick={() => scrollByStep(360)}
            className="p-1 rounded hover:bg-slate-100 text-slate-700"
            title="Cuộn xuống"
          >
            <ChevronDown className="w-3.5 h-3.5" />
          </button>
          {scrollPct > 5 && (
            <button
              type="button"
              data-testid="btn-scroll-top"
              onClick={scrollToTop}
              className="p-1 rounded hover:bg-blue-50 text-blue-700 border-l border-slate-200 ml-0.5 pl-1.5"
              title="Về đầu đề"
            >
              <ArrowUp className="w-3.5 h-3.5" />
            </button>
          )}
        </div>
      </div>

      {/* 300 dpi figure zoom lightbox */}
      {lightboxImg && (
        <div
          className="fixed inset-0 z-50 bg-slate-950/80 flex items-center justify-center p-4"
          onClick={() => setLightboxImg(null)}
        >
          <div
            className="bg-white rounded-md p-3 max-w-[92vw] max-h-[90vh] flex flex-col gap-2 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between gap-4 border-b border-slate-200 pb-2">
              <span className="text-sm font-semibold text-slate-800">{lightboxImg.alt || 'Hình vẽ đề thi'}</span>
              <button
                type="button"
                onClick={() => setLightboxImg(null)}
                className="p-1 rounded hover:bg-slate-100 text-slate-600"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
            <img src={lightboxImg.url} alt={lightboxImg.alt} className="max-h-[78vh] w-auto object-contain" />
          </div>
        </div>
      )}
    </div>
  )
}

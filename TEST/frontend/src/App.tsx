import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import {
  AlertTriangle,
  BookOpen,
  ClipboardCheck,
  Columns2,
  History,
  KeyRound,
  Lock,
  LockOpen,
  Mail,
  Play,
  Send,
  Shuffle,
  SlidersHorizontal,
  Users,
} from 'lucide-react'
import { useAdaptiveViewport } from './hooks/useAdaptiveViewport'
import {
  STORAGE_KNOWN_USER,
  autosaveRoom,
  createRoom,
  fetchAuthStatus,
  fetchCatalog,
  fetchCurrentUser,
  fetchLeaderboard,
  fetchMailbox,
  fetchRecentRooms,
  fetchRoomResults,
  fetchRoomSession,
  fetchRoomState,
  logUserBehavior,
  logoutAccount,
  setAuthToken,
  submitRoom,
  unlockExam,
  unlockSoloHomework,
} from './api'
import { AuthGate } from './components/AuthGate'
import { ExamPaperPane } from './components/ExamPaperPane'
import { GradingQueueView } from './components/GradingQueueView'
import { IntroPreloader } from './components/IntroPreloader'
import { LeaderboardPanel } from './components/LeaderboardPanel'
import { MailboxModal } from './components/MailboxModal'
import { OmrSheetPane } from './components/OmrSheetPane'
import { ProfileMenu, type ProfileTabId } from './components/ProfileMenu'
import { ProfileModal } from './components/ProfileModal'
import { ProgressDashboard } from './components/ProgressDashboard'
import { RoomHudBar } from './components/RoomHudBar'
import { TransferCoinsModal } from './components/TransferCoinsModal'
import { formatCompactNumber } from './utils/formatNumber'
import type {
  CatalogResponse,
  LeaderboardResponse,
  MailboxResponse,
  OmrAdminMeta,
  RoomResultsResponse,
  RoomSessionResponse,
  SubjectCode,
  UserAnswers,
  UserProfile,
} from './types'

type ViewState = 'lobby' | 'exam' | 'results' | 'progress'
type ExamMode = 'subject' | 'random' | 'matrix_composite' | 'comprehensive'

const STORAGE_ACTIVE_ROOM = 'exam_arena_active_room_id'
const STORAGE_HW_CODE = 'exam_arena_active_hw_code'

function emptyAnswers(): UserAnswers {
  return { part1: {}, part2: {}, part3: {} }
}

function defaultMeta(session: RoomSessionResponse): OmrAdminMeta {
  const m = session.candidate.omr_meta || {}
  const d = new Date()
  const today = `${String(d.getDate()).padStart(2, '0')}/${String(d.getMonth() + 1).padStart(2, '0')}/${d.getFullYear()}`
  return {
    exam_name: m.exam_name ?? 'Kiểm tra Cuối Học kì I năm học 2026–2027',
    exam_date: m.exam_date ?? today,
    council: m.council ?? session.room.exam_council,
    site: m.site ?? session.room.exam_site,
    room_number: m.room_number ?? session.room.room_number,
    class_name: m.class_name ?? session.candidate.class_name ?? '',
    full_name: m.full_name ?? session.candidate.full_name ?? '',
    dob: m.dob ?? session.candidate.dob ?? '',
    gender: m.gender ?? session.candidate.gender ?? '',
    signature: m.signature ?? '',
  }
}

export function App() {
  const vp = useAdaptiveViewport()
  const [view, setView] = useState<ViewState>('lobby')
  const [mobilePane, setMobilePane] = useState<'paper' | 'omr' | 'split'>(() =>
    typeof window !== 'undefined' && window.innerWidth >= 768 && window.innerWidth < 1024 ? 'split' : 'paper'
  )
  const [catalog, setCatalog] = useState<CatalogResponse | null>(null)
  const [recentRooms, setRecentRooms] = useState<
    {
      id: string
      subject: SubjectCode
      source_exam_id: string
      room_number: string
      status: string
      total_candidates: number
      created_iso: string
      sbd: string
      ma_de: string
      total_score: number | null
      rank: number | null
    }[]
  >([])
  const [bootError, setBootError] = useState<string | null>(null)

  // intro preloader & authentication gate state
  const [introActive, setIntroActive] = useState<boolean>(true)
  const [introFading, setIntroFading] = useState<boolean>(false)
  const [introProgress, setIntroProgress] = useState<number>(18)
  const [introStatus, setIntroStatus] = useState<string>('Đang tối ưu kho đề & tài nguyên luyện thi...')
  const [hasExistingUsers, setHasExistingUsers] = useState<boolean>(false)
  const [currentUser, setCurrentUser] = useState<UserProfile | null>(null)

  // leaderboard & daily mailbox state
  const [lbCategory, setLbCategory] = useState<string>('rank_points')
  const [leaderboard, setLeaderboard] = useState<LeaderboardResponse | null>(null)
  const [mailbox, setMailbox] = useState<MailboxResponse | null>(null)
  const [mailboxOpen, setMailboxOpen] = useState<boolean>(false)
  const [transferOpen, setTransferOpen] = useState<boolean>(false)
  const [profileOpen, setProfileOpen] = useState<boolean>(false)
  const [profileTab, setProfileTab] = useState<ProfileTabId>('overview')
  const [unlockingQn, setUnlockingQn] = useState<boolean>(false)
  const [unlockingHn, setUnlockingHn] = useState<boolean>(false)
  const [unlockingReview, setUnlockingReview] = useState<boolean>(false)
  const prefsHydratedRef = useRef<string | null>(null)

  // lobby config state
  const [examPeriod, setExamPeriod] = useState<string>('CHK1')
  const [mode, setMode] = useState<ExamMode>('subject')
  const [subject, setSubject] = useState<SubjectCode>('T12')
  const [selectedExamId, setSelectedExamId] = useState<string>('AUTO')
  const [shuffleSpecial, setShuffleSpecial] = useState<boolean>(false)
  const [mutateNumbers, setMutateNumbers] = useState<boolean>(false)
  const [durationPreset, setDurationPreset] = useState<'standard' | 'quick45m' | 'quick10m'>('standard')
  const [botCountInput, setBotCountInput] = useState<string>('30')
  const [soloExamMode, setSoloExamMode] = useState<boolean>(false)
  const [fullName, setFullName] = useState<string>('')
  const [className, setClassName] = useState<string>('')
  const [dob, setDob] = useState<string>('')
  const [gender, setGender] = useState<string>('')
  const [starting, setStarting] = useState(false)

  // solo homework bottom unlock bar state
  const [hwCodeInput, setHwCodeInput] = useState<string>('')
  const [hwUnlocking, setHwUnlocking] = useState<boolean>(false)
  const [hwError, setHwError] = useState<string | null>(null)
  const [activeHwCode, setActiveHwCode] = useState<string>('')

  // active exam session state
  const [session, setSession] = useState<RoomSessionResponse | null>(null)
  const [answers, setAnswers] = useState<UserAnswers>(emptyAnswers())
  const [omrSbdFilled, setOmrSbdFilled] = useState<string>('')
  const [omrMadeFilled, setOmrMadeFilled] = useState<string>('')
  const [omrMeta, setOmrMeta] = useState<OmrAdminMeta>({
    exam_name: '',
    exam_date: '',
    council: '',
    site: '',
    room_number: '',
    class_name: '',
    full_name: '',
    dob: '',
    gender: '',
    signature: '',
  })
  const [flagged, setFlagged] = useState<Set<string>>(new Set())
  const [remainingSec, setRemainingSec] = useState<number>(0)
  const [elapsedSec, setElapsedSec] = useState<number>(0)
  const [submittedCount, setSubmittedCount] = useState<number>(0)
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false)
  const [confirmModalOpen, setConfirmModalOpen] = useState<boolean>(false)
  const [results, setResults] = useState<RoomResultsResponse | null>(null)

  const latestRef = useRef({ answers, omrSbdFilled, omrMadeFilled, omrMeta })
  useEffect(() => {
    latestRef.current = { answers, omrSbdFilled, omrMadeFilled, omrMeta }
  }, [answers, omrSbdFilled, omrMadeFilled, omrMeta])

  const loadLobbyData = useCallback(async (categoryOverride?: string) => {
    const catKey = categoryOverride ?? lbCategory
    try {
      const [cat, recent, lb, me] = await Promise.all([
        fetchCatalog(),
        fetchRecentRooms(),
        fetchLeaderboard(catKey),
        fetchCurrentUser(),
      ])
      setCatalog(cat)
      setRecentRooms(recent.rooms)
      setLeaderboard(lb)
      if (me.authenticated && me.user) {
        setCurrentUser(me.user)
        try {
          const mb = await fetchMailbox()
          setMailbox(mb)
        } catch {
          // ignore transient mailbox fetch error
        }
      }
    } catch (e) {
      setBootError(e instanceof Error ? e.message : 'Không kết nối được máy chủ luyện thi')
    }
  }, [lbCategory])

  // initial cartoon intro preloader: warm catalog, auth session, leaderboard, and fonts before entering
  useEffect(() => {
    let alive = true
    const runBoot = async () => {
      const started = performance.now()
      try {
        setIntroProgress(35)
        setIntroStatus('Đang tải kho đề thi & bảng xếp hạng...')
        const [authStat, meRes, catRes, lbRes] = await Promise.all([
          fetchAuthStatus().catch(() => ({ has_users: false, user_count: 0 })),
          fetchCurrentUser().catch(() => ({ authenticated: false, user: null })),
          fetchCatalog().catch(() => null),
          fetchLeaderboard('rank_points').catch(() => null),
        ])
        if (!alive) return
        setHasExistingUsers(authStat.has_users)
        if (catRes) setCatalog(catRes)
        if (lbRes) setLeaderboard(lbRes)
        setIntroProgress(75)
        setIntroStatus('Đang đồng bộ hồ sơ & tối ưu giao diện phòng thi...')

        if (meRes.authenticated && meRes.user) {
          setCurrentUser(meRes.user)
          const [recentRes, mbRes] = await Promise.all([
            fetchRecentRooms().catch(() => ({ rooms: [] })),
            fetchMailbox().catch(() => null),
          ])
          if (!alive) return
          setRecentRooms(recentRes.rooms)
          if (mbRes) setMailbox(mbRes)

          const savedId = window.sessionStorage.getItem(STORAGE_ACTIVE_ROOM)
          if (savedId) {
            await resumeRoom(savedId)
          }
        }

        if (document.fonts && document.fonts.ready) {
          await Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 350))])
        }
      } catch (e) {
        if (alive) {
          setBootError(e instanceof Error ? e.message : 'Không kết nối được máy chủ luyện thi')
        }
      } finally {
        if (!alive) return
        setIntroProgress(100)
        setIntroStatus('Sẵn sàng vào Trạm Luyện Thi!')
        const elapsed = performance.now() - started
        const minHold = Math.max(0, 1050 - elapsed)
        window.setTimeout(() => {
          if (!alive) return
          setIntroFading(true)
          window.setTimeout(() => {
            if (alive) setIntroActive(false)
          }, 320)
        }, minHold)
      }
    }
    void runBoot()
    return () => {
      alive = false
    }
  }, [])

  const handleChangeLbCategory = async (nextCat: string) => {
    setLbCategory(nextCat)
    try {
      const lb = await fetchLeaderboard(nextCat)
      setLeaderboard(lb)
    } catch {
      // keep previous leaderboard on transient error
    }
  }

  // live real-time leaderboard sync every 10s + on window focus while in lobby
  useEffect(() => {
    if (!currentUser || view !== 'lobby') return
    const refreshLive = () => {
      void fetchLeaderboard(lbCategory)
        .then((lb) => setLeaderboard(lb))
        .catch(() => {})
    }
    const timer = window.setInterval(refreshLive, 10000)
    const onFocus = () => refreshLive()
    window.addEventListener('focus', onFocus)
    return () => {
      window.clearInterval(timer)
      window.removeEventListener('focus', onFocus)
    }
  }, [currentUser, view, lbCategory])

  const handleAuthenticated = async (user: UserProfile, isNewRegistration: boolean) => {
    setCurrentUser(user)
    setHasExistingUsers(true)
    setBootError(null)
    await loadLobbyData()
    if (isNewRegistration || user.claimable_mail_count > 0) {
      // keep user in lobby and highlight daily mailbox; auto-open mailbox for fresh welcome/check-in?
      // better: keep lobby clean and let user click the highlighted Hộp thư button with badge
      void logUserBehavior('enter_lobby', { is_new: isNewRegistration }).catch(() => {})
    }
  }

  const handleLogout = async () => {
    try {
      await logoutAccount()
    } catch {
      // ignore network error on logout
    }
    setAuthToken(null)
    window.sessionStorage.removeItem(STORAGE_ACTIVE_ROOM)
    window.sessionStorage.removeItem(STORAGE_HW_CODE)
    setCurrentUser(null)
    setSession(null)
    setResults(null)
    setMailbox(null)
    setMailboxOpen(false)
    setView('lobby')
  }

  const applySession = (s: RoomSessionResponse) => {
    setSession(s)
    setAnswers(s.candidate.answers || emptyAnswers())
    setOmrSbdFilled(s.candidate.omr_sbd_filled || '')
    setOmrMadeFilled(s.candidate.omr_made_filled || '')
    setOmrMeta(defaultMeta(s))
    setRemainingSec(s.room.remaining_sec)
    setElapsedSec(s.room.elapsed_sec ?? 0)
    setSubmittedCount(s.room.submitted_count)
    setFlagged(new Set())
    setIsSubmitting(false)
    setConfirmModalOpen(false)
    window.sessionStorage.setItem(STORAGE_ACTIVE_ROOM, s.room.id)
  }

  const handleUnlockHomework = async (e: React.FormEvent) => {
    e.preventDefault()
    const clean = hwCodeInput.trim()
    if (!clean) {
      setHwError('Nhập mã truy cập do thầy cấp để mở khóa phòng thi riêng.')
      return
    }
    setHwUnlocking(true)
    setHwError(null)
    try {
      const unlocked = await unlockSoloHomework({
        access_code: clean,
        full_name: fullName.trim(),
        gender,
        dob: dob.trim(),
        class_name: className.trim(),
      })
      setActiveHwCode(clean)
      window.sessionStorage.setItem(STORAGE_HW_CODE, clean)
      setHwCodeInput('')
      applySession(unlocked)
      setResults(null)
      setView('exam')
    } catch (err) {
      setHwError(err instanceof Error ? err.message : 'Mã truy cập không hợp lệ hoặc đã hết hạn')
    } finally {
      setHwUnlocking(false)
    }
  }

  const resumeRoom = async (roomId: string) => {
    try {
      const s = await fetchRoomSession(roomId)
      applySession(s)
      if (s.room.status === 'completed') {
        const res = await fetchRoomResults(roomId)
        setResults(res)
        setView('results')
      } else {
        setView('exam')
      }
    } catch {
      window.sessionStorage.removeItem(STORAGE_ACTIVE_ROOM)
    }
  }

  const applyUserPreferences = useCallback((u: UserProfile) => {
    const p = (u.profile || {}) as Record<string, unknown>
    if (p.default_subject === 'T12' || p.default_subject === 'VL12') {
      setSubject(p.default_subject)
    }
    if (typeof p.default_solo_mode === 'boolean') setSoloExamMode(p.default_solo_mode)
    if (typeof p.default_shuffle === 'boolean') setShuffleSpecial(p.default_shuffle)
    if (typeof p.default_mutate === 'boolean') setMutateNumbers(p.default_mutate)
  }, [])

  useEffect(() => {
    if (currentUser && prefsHydratedRef.current !== currentUser.id) {
      prefsHydratedRef.current = currentUser.id
      applyUserPreferences(currentUser)
    }
  }, [currentUser, applyUserPreferences])

  const openMailboxModal = useCallback(async () => {
    setMailboxOpen(true)
    try {
      const mb = await fetchMailbox()
      setMailbox(mb)
    } catch {
      // keep cached mailbox
    }
  }, [])

  const openProfileModal = useCallback((tab: ProfileTabId = 'overview') => {
    setProfileTab(tab)
    setProfileOpen(true)
  }, [])

  const qnExamIds = useMemo(
    () => catalog?.quang_ninh_exam?.pack_exam_ids || ['T12_111', 'T12_112', 'T12_113', 'T12_114'],
    [catalog]
  )
  const qnPackId = catalog?.quang_ninh_exam?.pack_id || 'PACK_QN_T12'
  const qnUnlockCost = catalog?.quang_ninh_exam?.unlock_cost ?? 1
  const unlockedList = currentUser?.unlocked_exams || []
  const isQnUnlocked =
    unlockedList.includes(qnPackId) || qnExamIds.some((id) => unlockedList.includes(id))
  const isSelectedQnLocked =
    mode === 'subject' && subject === 'T12' && qnExamIds.includes(selectedExamId) && !isQnUnlocked

  const hnExamIds = useMemo(
    () => catalog?.ha_noi_exam?.pack_exam_ids || ['T12_115', 'T12_116'],
    [catalog]
  )
  const hnPackId = catalog?.ha_noi_exam?.pack_id || 'PACK_HN_T12'
  const hnUnlockCost = catalog?.ha_noi_exam?.unlock_cost ?? 1
  const isHnUnlocked =
    unlockedList.includes(hnPackId) || hnExamIds.some((id) => unlockedList.includes(id))
  const isSelectedHnLocked =
    mode === 'subject' && subject === 'T12' && hnExamIds.includes(selectedExamId) && !isHnUnlocked

  const reviewExam = catalog?.subjects?.VL12?.comprehensive_exams?.[0]
  const reviewExamId = reviewExam?.exam_id || 'VL12_NBM178'
  const reviewUnlockCost = reviewExam?.unlock_cost ?? 5
  const isReviewUnlocked = unlockedList.includes(reviewExamId)
  const isSelectedReviewLocked = mode === 'comprehensive' && !isReviewUnlocked

  const unlockPackWithState = async (
    packId: string,
    setBusy: (v: boolean) => void,
    fallbackMsg: string
  ) => {
    setBusy(true)
    setBootError(null)
    try {
      const res = await unlockExam(packId)
      setCurrentUser(res.user)
      void loadLobbyData()
    } catch (err) {
      setBootError(err instanceof Error ? err.message : fallbackMsg)
    } finally {
      setBusy(false)
    }
  }

  const handleStartRoom = async (e: React.FormEvent) => {
    e.preventDefault()
    if (isSelectedQnLocked) {
      setBootError(`Đề Sở GD&ĐT Quảng Ninh yêu cầu mở khóa 1 lần (${qnUnlockCost} Xu).`)
      return
    }
    if (isSelectedHnLocked) {
      setBootError(`Gói đề Sở GD&ĐT Hà Nội yêu cầu mở khóa 1 lần (${hnUnlockCost} Xu).`)
      return
    }
    if (isSelectedReviewLocked) {
      setBootError(`Bộ đề Ôn tập yêu cầu mở khóa 1 lần (${reviewUnlockCost} Xu).`)
      return
    }
    setStarting(true)
    setBootError(null)
    try {
      let durationSec: number | null = null
      if (durationPreset === 'quick45m') durationSec = 2700
      else if (durationPreset === 'quick10m') durationSec = 600

      const parsedBots = Math.max(1, Math.min(1000, Number.parseInt(botCountInput, 10) || 30))
      const effectiveBotCount = soloExamMode ? 0 : parsedBots
      if (!soloExamMode) setBotCountInput(String(parsedBots))

      const created = await createRoom({
        exam_period: examPeriod,
        mode,
        subject: mode === 'comprehensive' ? 'VL12' : subject,
        exam_id:
          mode === 'comprehensive'
            ? reviewExamId
            : mode === 'subject' && selectedExamId !== 'AUTO'
              ? selectedExamId
              : null,
        preserve_order: !shuffleSpecial,
        mutate_numbers: mutateNumbers,
        duration_sec: durationSec,
        bot_count: effectiveBotCount,
        variant_count: 6,
        full_name: fullName.trim(),
        gender,
        dob: dob.trim(),
        class_name: className.trim(),
        exam_council: 'Trạm Luyện Thi',
        exam_site: 'Phòng Thi Trực Tuyến',
      })
      applySession(created)
      setResults(null)
      setView('exam')
    } catch (err) {
      setBootError(err instanceof Error ? err.message : 'Không tạo được phòng thi')
    } finally {
      setStarting(false)
    }
  }

  const performSubmit = useCallback(
    async (autoSubmitted: boolean) => {
      if (!session || isSubmitting) return
      setIsSubmitting(true)
      setConfirmModalOpen(false)
      try {
        const snap = latestRef.current
        const savedHwCode = activeHwCode || window.sessionStorage.getItem(STORAGE_HW_CODE) || ''
        const res = await submitRoom(session.room.id, {
          answers: snap.answers,
          omr_sbd_filled: snap.omrSbdFilled,
          omr_made_filled: snap.omrMadeFilled,
          omr_meta: snap.omrMeta as unknown as Record<string, unknown>,
          auto_submitted: autoSubmitted,
          access_code: session.room.is_solo && savedHwCode ? savedHwCode : undefined,
        })
        setResults(res)
        setView('results')
        setActiveHwCode('')
        window.sessionStorage.removeItem(STORAGE_ACTIVE_ROOM)
        window.sessionStorage.removeItem(STORAGE_HW_CODE)
        void loadLobbyData()
      } catch (err) {
        setIsSubmitting(false)
        setBootError(err instanceof Error ? err.message : 'Lỗi khi thu bài & chấm điểm')
      }
    },
    [session, isSubmitting, loadLobbyData, activeHwCode]
  )

  // debounced autosave during active exam
  useEffect(() => {
    if (view !== 'exam' || !session || isSubmitting) return
    const timer = window.setTimeout(() => {
      void autosaveRoom(session.room.id, {
        answers,
        omr_sbd_filled: omrSbdFilled,
        omr_made_filled: omrMadeFilled,
        omr_meta: omrMeta as unknown as Record<string, unknown>,
      }).catch(() => {})
    }, 450)
    return () => window.clearTimeout(timer)
  }, [view, session, answers, omrSbdFilled, omrMadeFilled, omrMeta, isSubmitting])

  // server-authoritative clock tick (elapsed up for unlimited solo; countdown + auto-submit otherwise)
  useEffect(() => {
    if (view !== 'exam' || !session || isSubmitting) return
    const isUnlimited = Boolean(session.room.is_unlimited)

    const localTick = window.setInterval(() => {
      if (isUnlimited) {
        setElapsedSec((prev) => prev + 1)
      } else {
        setRemainingSec((prev) => {
          if (prev <= 1) {
            void performSubmit(true)
            return 0
          }
          return prev - 1
        })
      }
    }, 1000)

    const serverSync = window.setInterval(async () => {
      try {
        const st = await fetchRoomState(session.room.id)
        setRemainingSec(st.remaining_sec)
        if (typeof st.elapsed_sec === 'number') setElapsedSec(st.elapsed_sec)
        setSubmittedCount(st.submitted_count)
        if (st.status === 'completed' || (!st.is_unlimited && st.remaining_sec <= 0)) {
          void performSubmit(true)
        }
      } catch {
        // transient poll error ignored
      }
    }, 3000)

    return () => {
      window.clearInterval(localTick)
      window.clearInterval(serverSync)
    }
  }, [view, session, isSubmitting, performSubmit])

  const answeredCount = useMemo(() => {
    if (!session) return 0
    let cnt = 0
    session.exam.part1.forEach((q) => {
      if ((answers.part1[String(q.number)]?.length ?? 0) > 0) cnt++
    })
    session.exam.part2.forEach((q) => {
      const sub = answers.part2[String(q.number)]
      if (sub && (['a', 'b', 'c', 'd'] as const).every((k) => sub[k] === 'Đ' || sub[k] === 'S')) cnt++
    })
    session.exam.part3.forEach((q) => {
      if ((answers.part3[String(q.number)] ?? '').trim().length > 0) cnt++
    })
    return cnt
  }, [session, answers])

  const totalQuestions = session
    ? session.exam.part1.length + session.exam.part2.length + session.exam.part3.length
    : 0

  const handleOpenPastRoom = async (roomId: string) => {
    try {
      const [s, res] = await Promise.all([fetchRoomSession(roomId), fetchRoomResults(roomId)])
      applySession(s)
      setResults(res)
      setView('results')
      window.sessionStorage.removeItem(STORAGE_ACTIVE_ROOM)
    } catch (e) {
      setBootError(e instanceof Error ? e.message : 'Không mở được báo cáo phòng thi')
    }
  }

  // block access to lobby/exam until intro preload completes and user is authenticated
  if (introActive) {
    return (
      <IntroPreloader
        progress={introProgress}
        statusLabel={introStatus}
        fadingOut={introFading}
      />
    )
  }

  if (!currentUser) {
    const isKnownLocal = (() => {
      try {
        return window.localStorage.getItem(STORAGE_KNOWN_USER) === '1'
      } catch {
        return false
      }
    })()
    return (
      <AuthGate
        hasExistingUsers={hasExistingUsers}
        isKnownLocalUser={isKnownLocal}
        onAuthenticated={(u, isNew) => void handleAuthenticated(u, isNew)}
      />
    )
  }

  if (view === 'progress') {
    return (
      <ProgressDashboard
        onBack={() => {
          setView('lobby')
          void loadLobbyData()
        }}
        onOpenRoomResult={(rid) => void handleOpenPastRoom(rid)}
      />
    )
  }

  if (view === 'results' && results) {
    return (
      <GradingQueueView
        results={results}
        userAnswers={answers}
        omrMeta={omrMeta}
        onBackToLobby={() => {
          setView('lobby')
          setSession(null)
          setResults(null)
          void loadLobbyData()
        }}
        onOpenProgress={() => setView('progress')}
      />
    )
  }

  if (view === 'exam' && session) {
    const omrSbdOk = omrSbdFilled === session.candidate.sbd
    const omrMadeOk = omrMadeFilled === session.candidate.ma_de
    const isDesktopLayout = vp.isDesktop
    const showPaper = isDesktopLayout || mobilePane === 'paper' || mobilePane === 'split'
    const showOmr = isDesktopLayout || mobilePane === 'omr' || mobilePane === 'split'

    return (
      <div className="h-app-dvh flex flex-col overflow-hidden bg-[#E9ECEF]">
        <RoomHudBar
          subjectName={session.exam.subject_name}
          roomNumber={session.room.room_number}
          sbd={session.candidate.sbd}
          maDe={session.candidate.ma_de}
          remainingSec={remainingSec}
          elapsedSec={elapsedSec}
          isSolo={Boolean(session.room.is_solo)}
          isUnlimited={Boolean(session.room.is_unlimited)}
          homeworkId={session.room.homework_id}
          submittedCount={submittedCount}
          totalCandidates={session.room.total_candidates}
          answeredCount={answeredCount}
          totalQuestions={totalQuestions}
          omrSbdOk={omrSbdOk}
          omrMadeOk={omrMadeOk}
          isLocked={isSubmitting}
          onRequestSubmit={() => setConfirmModalOpen(true)}
          onExitToLobby={() => setView('lobby')}
        />

        {/* Adaptive workspace: side-by-side on desktop, smart tabbed/split on phones & tablets */}
        <div
          className={
            isDesktopLayout
              ? 'flex-1 grid grid-cols-2 min-h-0 overflow-hidden'
              : mobilePane === 'split'
                ? 'flex-1 grid grid-cols-1 grid-rows-2 min-h-0 overflow-hidden'
                : 'flex-1 flex flex-col min-h-0 overflow-hidden'
          }
        >
          <div className={showPaper ? 'min-h-0 flex-1 flex flex-col overflow-hidden h-full' : 'hidden'}>
            <ExamPaperPane
              exam={session.exam}
              roomNumber={session.room.room_number}
              sbd={session.candidate.sbd}
              fullName={omrMeta.full_name}
              answers={answers}
              flagged={flagged}
              locked={isSubmitting}
              onToggleFlag={(k) =>
                setFlagged((prev) => {
                  const next = new Set(prev)
                  if (next.has(k)) next.delete(k)
                  else next.add(k)
                  return next
                })
              }
            />
          </div>
          <div className={showOmr ? 'min-h-0 flex-1 flex flex-col overflow-hidden h-full' : 'hidden'}>
            <OmrSheetPane
              subjectName={session.exam.subject_name}
              part1Count={session.exam.part1.length}
              part2Count={session.exam.part2.length}
              part3Count={session.exam.part3.length}
              expectedSbd={session.candidate.sbd}
              expectedMaDe={session.candidate.ma_de}
              omrSbdFilled={omrSbdFilled}
              omrMadeFilled={omrMadeFilled}
              omrMeta={omrMeta}
              answers={answers}
              locked={isSubmitting}
              onChangeSbdFilled={setOmrSbdFilled}
              onChangeMadeFilled={setOmrMadeFilled}
              onChangeMeta={(patch) => setOmrMeta((prev) => ({ ...prev, ...patch }))}
              onChangeAnswers={setAnswers}
            />
          </div>
        </div>

        {/* Thumb-zone bottom switcher for phones & tablets (auto-hides while virtual keyboard is open) */}
        {!isDesktopLayout && !vp.isKeyboardOpen && (
          <nav
            data-testid="mobile-exam-switcher"
            aria-label="Chuyển đổi khung đề thi và phiếu OMR"
            className="shrink-0 bg-white border-t border-slate-300 shadow-[0_-2px_8px_rgba(15,23,42,0.06)] safe-pb safe-px"
          >
            <div className="grid grid-cols-3 gap-1.5 p-1.5">
              <button
                type="button"
                data-testid="mobile-pane-paper"
                aria-pressed={mobilePane === 'paper'}
                onClick={() => setMobilePane('paper')}
                className={`flex items-center justify-center gap-1.5 py-2 px-2 rounded text-xs font-bold transition-colors ${
                  mobilePane === 'paper'
                    ? 'bg-slate-900 text-white'
                    : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                }`}
              >
                <BookOpen className="w-4 h-4 shrink-0" />
                <span>Đề thi</span>
              </button>
              <button
                type="button"
                data-testid="mobile-pane-omr"
                aria-pressed={mobilePane === 'omr'}
                onClick={() => setMobilePane('omr')}
                className={`flex items-center justify-center gap-1.5 py-2 px-2 rounded text-xs font-bold transition-colors ${
                  mobilePane === 'omr'
                    ? 'bg-blue-700 text-white'
                    : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                }`}
              >
                <ClipboardCheck className="w-4 h-4 shrink-0" />
                <span className="whitespace-nowrap sm:hidden">OMR</span>
                <span className="whitespace-nowrap hidden sm:inline">Phiếu OMR</span>
                <span
                  className={`px-1.5 py-0.2 rounded-full font-mono text-[10px] ${
                    mobilePane === 'omr' ? 'bg-white/20 text-white' : 'bg-white text-slate-800 border border-slate-300'
                  }`}
                >
                  {answeredCount}/{totalQuestions}
                </span>
              </button>
              <button
                type="button"
                data-testid="mobile-pane-split"
                aria-pressed={mobilePane === 'split'}
                onClick={() => setMobilePane('split')}
                className={`flex items-center justify-center gap-1.5 py-2 px-2 rounded text-xs font-bold transition-colors ${
                  mobilePane === 'split'
                    ? 'bg-emerald-700 text-white'
                    : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                }`}
              >
                <Columns2 className="w-4 h-4 shrink-0" />
                <span>Chia đôi</span>
              </button>
            </div>
          </nav>
        )}

        {/* Pre-submit OMR validation modal */}
        {confirmModalOpen && (
          <div className="fixed inset-0 z-50 bg-slate-950/60 flex items-center justify-center p-4">
            <div className="bg-white border border-slate-300 rounded-md max-w-md w-full p-5 shadow-xl space-y-4">
              <div className="flex items-start gap-2.5">
                <AlertTriangle className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
                <div>
                  <h2 className="text-base font-bold text-slate-900">
                    {session.room.is_solo ? 'Xác nhận Nộp Bài Tập Riêng & Giải mã Đáp án' : 'Xác nhận Nộp bài & Thu phiếu Phòng thi'}
                  </h2>
                  <p className="text-xs text-slate-600 mt-1">
                    {session.room.is_solo
                      ? 'Sau khi nộp, hệ thống sẽ mở khóa bộ đáp án chuẩn, chấm chi tiết từng phần và lưu kết quả tự động.'
                      : (
                        <>
                          Sau khi nộp, hệ thống sẽ khóa phiếu của bạn và thu toàn bộ phiếu của{' '}
                          <strong>{session.room.total_candidates}</strong> thí sinh để chấm tuần tự theo SBD.
                        </>
                      )}
                  </p>
                </div>
              </div>

              <div className="bg-slate-50 border border-slate-200 rounded p-3 text-xs space-y-1.5">
                <div className="flex justify-between">
                  <span>Tiến độ tô phiếu:</span>
                  <strong className="font-mono">
                    {answeredCount}/{totalQuestions} câu
                  </strong>
                </div>
                <div className="flex justify-between">
                  <span>Mục 7 — Số báo danh ({session.candidate.sbd}):</span>
                  <strong className={omrSbdOk ? 'text-emerald-700' : 'text-red-700'}>
                    {omrSbdOk ? 'Đã tô khớp' : `Chưa khớp (${omrSbdFilled || 'Trống'})`}
                  </strong>
                </div>
                <div className="flex justify-between">
                  <span>Mục 8 — Mã đề ({session.candidate.ma_de}):</span>
                  <strong className={omrMadeOk ? 'text-emerald-700' : 'text-red-700'}>
                    {omrMadeOk ? 'Đã tô khớp' : `Chưa khớp (${omrMadeFilled || 'Trống'})`}
                  </strong>
                </div>
              </div>

              <div className="flex justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setConfirmModalOpen(false)}
                  className="px-3.5 py-1.5 rounded border border-slate-300 text-xs font-semibold text-slate-700 hover:bg-slate-100"
                >
                  Tiếp tục kiểm tra
                </button>
                <button
                  type="button"
                  data-testid="btn-confirm-submit"
                  onClick={() => void performSubmit(false)}
                  className="px-4 py-1.5 rounded bg-blue-700 text-white text-xs font-semibold hover:bg-blue-800"
                >
                  Xác nhận nộp bài
                </button>
              </div>
            </div>
          </div>
        )}
      </div>
    )
  }

  // LOBBY VIEW
  const activeSubjectInfo = catalog?.subjects?.[subject]

  return (
    <div className="min-h-app-dvh bg-[#E9ECEF] pb-8 sm:pb-12 safe-pb">
      <header className="bg-white border-b border-slate-300 safe-pt safe-px">
        <div className="max-w-[1220px] mx-auto px-3 sm:px-4 py-3 sm:py-4 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3">
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-1.5 sm:gap-2">
              <h1
                data-testid="system-title"
                className="font-serif text-lg sm:text-xl font-bold text-slate-900 tracking-tight"
              >
                Trạm Luyện Thi -
              </h1>
              <select
                data-testid="select-exam-period"
                aria-label="Chọn kỳ thi"
                value={examPeriod}
                onChange={(e) => setExamPeriod(e.target.value)}
                className="font-serif text-base sm:text-base font-bold text-blue-900 bg-blue-50 border border-blue-300 rounded px-2 sm:px-2.5 py-1 max-w-full focus:outline-none focus:ring-2 focus:ring-blue-600"
              >
                {(catalog?.exam_periods?.length
                  ? catalog.exam_periods
                  : [{ id: 'CHK1', label: 'Cuối học kì 1', short_label: 'Cuối HK1', school_year: '2026–2027', active: true }]
                ).map((ep) => (
                  <option key={ep.id} value={ep.id}>
                    {ep.label} ({ep.school_year})
                  </option>
                ))}
              </select>
            </div>
            <p className="text-xs text-slate-600 mt-1">
              Tổng hợp đề dự đoán trọng tâm &amp; đề chính thức các Sở GD&amp;ĐT để luyện thi <strong>Toán 12</strong> &amp; <strong>Vật lý 12</strong> (Năm học 2026–2027)
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            {session && session.room.status === 'active' && (
              <button
                type="button"
                onClick={() => setView('exam')}
                className="px-3 py-1.5 rounded bg-amber-600 text-white text-xs font-semibold hover:bg-amber-700"
              >
                Quay lại ca thi đang mở ({session.room.room_number})
              </button>
            )}

            {/* Transfer Coins Quick Button */}
            <button
              type="button"
              data-testid="btn-open-transfer"
              onClick={() => setTransferOpen(true)}
              className="inline-flex items-center gap-1.5 px-2.5 py-2 rounded border border-amber-300 bg-amber-50 hover:bg-amber-100 text-xs font-semibold text-amber-950"
            >
              <Send className="w-3.5 h-3.5 text-amber-700" />
              <span className="hidden sm:inline">Chuyển Xu</span>
            </button>

            {/* Daily Mailbox Button */}
            <button
              type="button"
              data-testid="btn-open-mailbox"
              onClick={() => void openMailboxModal()}
              className="relative inline-flex items-center gap-1.5 px-2.5 py-2 rounded border border-blue-300 bg-blue-50 hover:bg-blue-100 text-xs font-semibold text-blue-900"
            >
              <Mail className="w-4 h-4 text-blue-700" />
              <span className="hidden sm:inline">Hộp thư</span>
              {currentUser.claimable_mail_count > 0 && (
                <span
                  data-testid="mailbox-unread-badge"
                  className="ml-0.5 px-1.5 py-0.2 rounded-full bg-red-600 text-white text-[10px] font-mono font-bold"
                >
                  {currentUser.claimable_mail_count}
                </span>
              )}
            </button>

            {/* Top-Right Interactive Profile Menu */}
            <ProfileMenu
              user={currentUser}
              onOpenProfile={openProfileModal}
              onOpenProgress={() => setView('progress')}
              onOpenMailbox={() => void openMailboxModal()}
              onOpenTransfer={() => setTransferOpen(true)}
              onLogout={() => void handleLogout()}
            />
          </div>
        </div>
      </header>

      <main className="max-w-[1220px] mx-auto px-3 sm:px-4 pt-4 sm:pt-6 grid grid-cols-1 lg:grid-cols-12 gap-4 sm:gap-5 items-start safe-px">
        {bootError && (
          <div className="lg:col-span-12 bg-red-50 border border-red-300 text-red-800 rounded-md px-3.5 sm:px-4 py-3 text-sm">
            {bootError}
          </div>
        )}

        {/* Exam Room Configuration Form */}
        <form
          onSubmit={handleStartRoom}
          className="lg:col-span-8 bg-white border border-slate-300 rounded-md p-3.5 sm:p-5 space-y-4 sm:space-y-5 shadow-sm"
        >
          <div className="border-b border-slate-200 pb-3 flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-sm sm:text-base font-bold text-slate-900">Cấu hình ca thi &amp; Phòng thi</h2>
            {catalog && (
              <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-slate-700">
                Kho đề: {catalog.total_exams + (catalog.total_comprehensive ?? 0)} đề
              </span>
            )}
          </div>

          {/* Exam Modes */}
          <div>
            <label className="block text-xs font-bold text-slate-700 mb-2">Chọn môn/đề thi</label>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <button
                type="button"
                data-testid="mode-t12"
                onClick={() => {
                  setMode('subject')
                  setSubject('T12')
                  setSelectedExamId('AUTO')
                }}
                className={`p-3 rounded border text-left transition-colors ${
                  mode === 'subject' && subject === 'T12'
                    ? 'border-blue-700 bg-blue-50 ring-1 ring-blue-700'
                    : 'border-slate-300 hover:bg-slate-50'
                }`}
              >
                <div className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
                  <BookOpen className="w-4 h-4 text-blue-700" />
                  Thi Thử Toán 12
                </div>
                <div className="text-[11px] text-slate-600 mt-0.5">
                  90 phút • 12 P.I (3đ) + 4 P.II (4đ) + 6 P.III (3đ) • {catalog?.subjects.T12.exams.length ?? 0} đề (gồm gói QN &amp; HN 1 Xu)
                </div>
              </button>

              <button
                type="button"
                data-testid="mode-vl12"
                onClick={() => {
                  setMode('subject')
                  setSubject('VL12')
                  setSelectedExamId('AUTO')
                }}
                className={`p-3 rounded border text-left transition-colors ${
                  mode === 'subject' && subject === 'VL12'
                    ? 'border-blue-700 bg-blue-50 ring-1 ring-blue-700'
                    : 'border-slate-300 hover:bg-slate-50'
                }`}
              >
                <div className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
                  <BookOpen className="w-4 h-4 text-emerald-700" />
                  Thi Thử Vật lý 12
                </div>
                <div className="text-[11px] text-slate-600 mt-0.5">
                  50 phút • 18 P.I (4,5đ) + 4 P.II (4đ) + 6 P.III (1,5đ) • {catalog?.subjects.VL12.exams.length ?? 0} đề gốc
                </div>
              </button>

              <button
                type="button"
                data-testid="mode-random"
                onClick={() => setMode('random')}
                className={`p-3 rounded border text-left transition-colors ${
                  mode === 'random'
                    ? 'border-blue-700 bg-blue-50 ring-1 ring-blue-700'
                    : 'border-slate-300 hover:bg-slate-50'
                }`}
              >
                <div className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
                  <Shuffle className="w-4 h-4 text-amber-700" />
                  Bốc Ngẫu nhiên từ Kho
                </div>
                <div className="text-[11px] text-slate-600 mt-0.5">
                  Tự chọn ngẫu nhiên môn (T12/VL12) &amp; đề nguồn, trộn mới 6 Mã đề độc lập
                </div>
              </button>

              {reviewExam && (
                <button
                  type="button"
                  data-testid="mode-comprehensive-178"
                  onClick={() => {
                    setMode('comprehensive')
                    setSubject('VL12')
                    setSelectedExamId(reviewExamId)
                  }}
                  className={`p-3 rounded border text-left transition-colors ${
                    mode === 'comprehensive'
                      ? 'border-blue-700 bg-blue-50 ring-1 ring-blue-700'
                      : 'border-slate-300 hover:bg-slate-50'
                  }`}
                >
                  <div className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
                    <BookOpen className="w-4 h-4 text-emerald-700" />
                    <span>Bộ đề Ôn tập — Đề Ôn Tập 178 Câu Vật lý 12 (GV Nguyễn Ban Mai — Chương III)</span>
                  </div>
                  <div className="text-[11px] text-slate-600 mt-0.5">
                    150 câu Trắc nghiệm (gồm 80a/80b) + 16 câu Đúng/Sai + 11 câu Trả lời ngắn • Quy đổi thang 10,0 (Đề ôn tập không cộng Xu)
                  </div>
                </button>
              )}

              <button
                type="button"
                data-testid="mode-matrix"
                onClick={() => setMode('matrix_composite')}
                className={`p-3 rounded border text-left transition-colors ${
                  mode === 'matrix_composite'
                    ? 'border-blue-700 bg-blue-50 ring-1 ring-blue-700'
                    : 'border-slate-300 hover:bg-slate-50'
                }`}
              >
                <div className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
                  <SlidersHorizontal className="w-4 h-4 text-slate-800" />
                  Đề Tổng hợp Ma trận
                </div>
                <div className="text-[11px] text-slate-600 mt-0.5">
                  Bốc tổ hợp từng ô ma trận (NB/TH/VD/VDC) chéo qua toàn kho đề của môn đã chọn
                </div>
              </button>

              {isSelectedQnLocked && (
                <div
                  data-testid="qn-unlock-panel"
                  className="sm:col-span-2 rounded border border-amber-300 bg-amber-50 p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs"
                >
                  <div className="space-y-1 text-amber-950">
                    <div className="font-bold flex items-center gap-1.5">
                      <Lock className="w-4 h-4 text-amber-700 shrink-0" />
                      <span>Đề Sở GD&amp;ĐT Quảng Ninh (111–114) yêu cầu mở khóa 1 lần ({qnUnlockCost} Xu)</span>
                    </div>
                    <p className="text-[11px] text-amber-900">
                      Kiếm Xu khi hoàn thành các đề thi thử: <strong>5–7đ: 1–5 Xu</strong> • <strong>≥8đ: 10 Xu</strong> •{' '}
                      <strong>≥9đ: 20 Xu</strong> • <strong>10đ: 30 Xu</strong>. Số dư hiện tại:{' '}
                      <strong className="font-mono">
                        {currentUser.is_unlimited_coins ? '∞ Xu' : `${formatCompactNumber(currentUser.coins)}/${qnUnlockCost} Xu`}
                      </strong>
                    </p>
                  </div>
                  <button
                    type="button"
                    data-testid="btn-unlock-quang-ninh"
                    disabled={unlockingQn || (!currentUser.is_unlimited_coins && currentUser.coins < qnUnlockCost)}
                    onClick={() =>
                      void unlockPackWithState(qnPackId, setUnlockingQn, 'Không thể mở khóa gói đề Sở Quảng Ninh lúc này')
                    }
                    className="shrink-0 inline-flex items-center justify-center gap-1.5 px-3.5 py-2 rounded bg-amber-600 hover:bg-amber-700 text-white font-bold disabled:opacity-50 disabled:cursor-not-allowed whitespace-nowrap"
                  >
                    <LockOpen className="w-3.5 h-3.5" />
                    <span>{unlockingQn ? 'Đang mở khóa...' : `Mở khóa gói (${qnUnlockCost} Xu)`}</span>
                  </button>
                </div>
              )}

              {isSelectedHnLocked && (
                <div
                  data-testid="hn-unlock-panel"
                  className="sm:col-span-2 rounded border border-amber-300 bg-amber-50 p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs"
                >
                  <div className="space-y-1 text-amber-950">
                    <div className="font-bold flex items-center gap-1.5">
                      <Lock className="w-4 h-4 text-amber-700 shrink-0" />
                      <span>Gói đề Sở GD&amp;ĐT Hà Nội &amp; Biến thể (115–116) yêu cầu mở khóa 1 lần ({hnUnlockCost} Xu)</span>
                    </div>
                    <p className="text-[11px] text-amber-900">
                      Kiếm Xu khi hoàn thành các đề thi thử: <strong>5–7đ: 1–5 Xu</strong> • <strong>≥8đ: 10 Xu</strong> •{' '}
                      <strong>≥9đ: 20 Xu</strong> • <strong>10đ: 30 Xu</strong>. Số dư hiện tại:{' '}
                      <strong className="font-mono">
                        {currentUser.is_unlimited_coins ? '∞ Xu' : `${formatCompactNumber(currentUser.coins)}/${hnUnlockCost} Xu`}
                      </strong>
                    </p>
                  </div>
                  <button
                    type="button"
                    data-testid="btn-unlock-ha-noi"
                    disabled={unlockingHn || (!currentUser.is_unlimited_coins && currentUser.coins < hnUnlockCost)}
                    onClick={() =>
                      void unlockPackWithState(hnPackId, setUnlockingHn, 'Không thể mở khóa gói đề Sở Hà Nội lúc này')
                    }
                    className="shrink-0 inline-flex items-center justify-center gap-1.5 px-3.5 py-2 rounded bg-amber-600 hover:bg-amber-700 text-white font-bold disabled:opacity-50 disabled:cursor-not-allowed whitespace-nowrap"
                  >
                    <LockOpen className="w-3.5 h-3.5" />
                    <span>{unlockingHn ? 'Đang mở khóa...' : `Mở khóa gói (${hnUnlockCost} Xu)`}</span>
                  </button>
                </div>
              )}

              {isSelectedReviewLocked && (
                <div
                  data-testid="review-unlock-panel"
                  className="sm:col-span-2 rounded border border-amber-300 bg-amber-50 p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs"
                >
                  <div className="space-y-1 text-amber-950">
                    <div className="font-bold flex items-center gap-1.5">
                      <Lock className="w-4 h-4 text-amber-700 shrink-0" />
                      <span>Bộ đề Ôn tập 178 Câu Vật lý 12 yêu cầu mở khóa 1 lần ({reviewUnlockCost} Xu)</span>
                    </div>
                    <p className="text-[11px] text-amber-900">
                      Kiếm Xu khi hoàn thành các đề thi thử: <strong>5–7đ: 1–5 Xu</strong> • <strong>≥8đ: 10 Xu</strong> •{' '}
                      <strong>≥9đ: 20 Xu</strong> • <strong>10đ: 30 Xu</strong>. Số dư hiện tại:{' '}
                      <strong className="font-mono">
                        {currentUser.is_unlimited_coins ? '∞ Xu' : `${formatCompactNumber(currentUser.coins)}/${reviewUnlockCost} Xu`}
                      </strong>
                    </p>
                  </div>
                  <button
                    type="button"
                    data-testid="btn-unlock-review"
                    disabled={unlockingReview || (!currentUser.is_unlimited_coins && currentUser.coins < reviewUnlockCost)}
                    onClick={() =>
                      void unlockPackWithState(reviewExamId, setUnlockingReview, 'Không thể mở khóa Bộ đề Ôn tập lúc này')
                    }
                    className="shrink-0 inline-flex items-center justify-center gap-1.5 px-3.5 py-2 rounded bg-amber-600 hover:bg-amber-700 text-white font-bold disabled:opacity-50 disabled:cursor-not-allowed whitespace-nowrap"
                  >
                    <LockOpen className="w-3.5 h-3.5" />
                    <span>{unlockingReview ? 'Đang mở khóa...' : `Mở khóa ngay (${reviewUnlockCost} Xu)`}</span>
                  </button>
                </div>
              )}

            </div>
          </div>

          {/* Specific exam picker & timing */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
            {mode !== 'random' && mode !== 'comprehensive' && (
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  {mode === 'matrix_composite' ? 'Môn tổng hợp ma trận' : 'Chọn đề nguồn'}
                </label>
                {mode === 'matrix_composite' ? (
                  <select
                    value={subject}
                    onChange={(e) => setSubject(e.target.value as SubjectCode)}
                    className="w-full rounded border border-slate-300 px-2.5 py-2 text-base sm:text-xs bg-white"
                  >
                    <option value="T12">Toán 12 (90 phút)</option>
                    <option value="VL12">Vật lý 12 (50 phút — 15 đề nguồn)</option>
                  </select>
                ) : (
                  <select
                    data-testid="select-source-exam"
                    value={selectedExamId}
                    onChange={(e) => setSelectedExamId(e.target.value)}
                    className="w-full rounded border border-slate-300 px-2.5 py-2 text-base sm:text-xs bg-white"
                  >
                    <option value="AUTO">Ngẫu nhiên trong kho {activeSubjectInfo?.name}</option>
                    {subject === 'VL12' ? (
                      <>
                        <optgroup label="Bộ đề Tham khảo Chuẩn Cấu trúc (101–110)">
                          {activeSubjectInfo?.exams
                            .filter((ex) => Number(ex.source_code) < 200)
                            .map((ex) => (
                              <option key={ex.exam_id} value={ex.exam_id}>
                                Đề {ex.source_code} — {ex.source_pdf_name?.replace(/\.pdf$/i, '') || ex.batch}
                              </option>
                            ))}
                        </optgroup>
                        <optgroup label="Bộ Đề Biến thể GV Nguyễn Ban Mai (201–205)">
                          {activeSubjectInfo?.exams
                            .filter((ex) => Number(ex.source_code) >= 200)
                            .map((ex) => (
                              <option key={ex.exam_id} value={ex.exam_id}>
                                Đề NBM {ex.source_code} — {ex.source_pdf_name?.replace(/\.pdf$/i, '') || ex.batch}
                              </option>
                            ))}
                        </optgroup>
                      </>
                    ) : subject === 'T12' ? (
                      <>
                        <optgroup label="Bộ đề Tham khảo Chuẩn Cấu trúc (101–110)">
                          {activeSubjectInfo?.exams
                            .filter((ex) => Number(ex.source_code) <= 110)
                            .map((ex) => (
                              <option key={ex.exam_id} value={ex.exam_id}>
                                Đề {ex.source_code} — {ex.source_pdf_name?.replace(/\.pdf$/i, '') || ex.batch}
                              </option>
                            ))}
                        </optgroup>
                        <optgroup label={`Gói đề Sở GD&ĐT Quảng Ninh & Biến thể (111–114 • ${qnUnlockCost} Xu)`}>
                          {activeSubjectInfo?.exams
                            .filter((ex) => Number(ex.source_code) >= 111 && Number(ex.source_code) <= 114)
                            .map((ex) => (
                              <option key={ex.exam_id} value={ex.exam_id}>
                                Đề {ex.source_code} — {ex.series || ex.source_pdf_name?.replace(/\.pdf$/i, '') || ex.batch}
                                {isQnUnlocked ? ' [Đã mở khóa]' : ` [Gói ${qnUnlockCost} Xu]`}
                              </option>
                            ))}
                        </optgroup>
                        <optgroup label={`Gói đề Sở GD&ĐT Hà Nội & Biến thể (115–116 • ${hnUnlockCost} Xu)`}>
                          {activeSubjectInfo?.exams
                            .filter((ex) => Number(ex.source_code) >= 115)
                            .map((ex) => (
                              <option key={ex.exam_id} value={ex.exam_id}>
                                Đề {ex.source_code} — {ex.series || ex.source_pdf_name?.replace(/\.pdf$/i, '') || ex.batch}
                                {isHnUnlocked ? ' [Đã mở khóa]' : ` [Gói ${hnUnlockCost} Xu]`}
                              </option>
                            ))}
                        </optgroup>
                      </>
                    ) : (
                      activeSubjectInfo?.exams.map((ex) => (
                        <option key={ex.exam_id} value={ex.exam_id}>
                          Đề {ex.source_code} — {ex.source_pdf_name?.replace(/\.pdf$/i, '') || ex.batch}
                        </option>
                      ))
                    )}
                  </select>
                )}
              </div>
            )}

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Thời lượng ca thi</label>
              <select
                data-testid="select-duration"
                value={durationPreset}
                onChange={(e) => setDurationPreset(e.target.value as 'standard' | 'quick45m' | 'quick10m')}
                className="w-full rounded border border-slate-300 px-2.5 py-2 text-base sm:text-xs bg-white"
              >
                <option value="standard">
                  Chuẩn quy chế ({mode === 'comprehensive' ? '150 phút' : subject === 'T12' ? '90 phút' : '50 phút'})
                </option>
                <option value="quick45m">Luyện tăng tốc (45 phút)</option>
                <option value="quick10m">Luyện nhanh (10 phút)</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">
                {soloExamMode
                  ? 'Chế độ thi 1 mình (chỉ có bạn)'
                  : `Thí sinh giả lập (${Math.max(1, Math.min(1000, Number.parseInt(botCountInput, 10) || 0))} + bạn)`}
              </label>
              <div className="flex items-center gap-2">
                <input
                  type="number"
                  data-testid="input-bot-count"
                  min={1}
                  max={1000}
                  step={1}
                  disabled={soloExamMode}
                  value={soloExamMode ? '0' : botCountInput}
                  onChange={(e) => setBotCountInput(e.target.value)}
                  onBlur={() => {
                    if (!soloExamMode) {
                      const n = Math.max(1, Math.min(1000, Number.parseInt(botCountInput, 10) || 30))
                      setBotCountInput(String(n))
                    }
                  }}
                  placeholder="VD: 40, 100..."
                  className="w-full min-w-0 rounded border border-slate-300 px-2.5 py-2 text-base sm:text-xs font-mono bg-white disabled:bg-slate-100 disabled:text-slate-400"
                />
                <button
                  type="button"
                  role="switch"
                  aria-checked={soloExamMode}
                  data-testid="toggle-solo-exam"
                  onClick={() => setSoloExamMode((prev) => !prev)}
                  className={`shrink-0 inline-flex items-center gap-1.5 px-2.5 py-2 rounded border text-xs font-bold transition-colors whitespace-nowrap ${
                    soloExamMode
                      ? 'bg-blue-700 text-white border-blue-800'
                      : 'bg-slate-50 text-slate-700 border-slate-300 hover:bg-slate-100'
                  }`}
                  title="Bật để thi một mình không có thí sinh giả lập"
                >
                  <span
                    className={`w-2.5 h-2.5 rounded-full transition-colors ${
                      soloExamMode ? 'bg-emerald-300' : 'bg-slate-400'
                    }`}
                  />
                  <span>Thi 1 mình</span>
                </button>
              </div>
            </div>
          </div>

          {mode === 'subject' && subject === 'T12' && (
            <div
              data-testid="t12-packs-bar"
              className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-xs"
            >
              <button
                type="button"
                data-testid="chip-pack-qn"
                onClick={() => setSelectedExamId('T12_114')}
                className={`p-2.5 rounded border text-left transition-colors flex items-center justify-between gap-2 ${
                  qnExamIds.includes(selectedExamId)
                    ? 'border-amber-500 bg-amber-50 ring-1 ring-amber-400'
                    : 'border-slate-200 bg-slate-50/60 hover:bg-slate-100'
                }`}
              >
                <div className="min-w-0">
                  <div className="font-bold text-slate-900 truncate flex items-center gap-1.5">
                    {isQnUnlocked ? (
                      <LockOpen className="w-3.5 h-3.5 text-emerald-700 shrink-0" />
                    ) : (
                      <Lock className="w-3.5 h-3.5 text-amber-700 shrink-0" />
                    )}
                    <span>Gói đề Sở Quảng Ninh</span>
                  </div>
                  <div className="text-[10px] text-slate-600 mt-0.5">4 đề - chính thức + biến thể</div>
                </div>
                <span
                  className={`shrink-0 text-[10px] font-mono font-bold px-2 py-0.5 rounded ${
                    isQnUnlocked ? 'bg-emerald-700 text-white' : 'bg-amber-600 text-white'
                  }`}
                >
                  {isQnUnlocked ? 'ĐÃ MỞ' : `${qnUnlockCost} XU`}
                </span>
              </button>

              <button
                type="button"
                data-testid="chip-pack-hn"
                onClick={() => setSelectedExamId('T12_115')}
                className={`p-2.5 rounded border text-left transition-colors flex items-center justify-between gap-2 ${
                  hnExamIds.includes(selectedExamId)
                    ? 'border-amber-500 bg-amber-50 ring-1 ring-amber-400'
                    : 'border-slate-200 bg-slate-50/60 hover:bg-slate-100'
                }`}
              >
                <div className="min-w-0">
                  <div className="font-bold text-slate-900 truncate flex items-center gap-1.5">
                    {isHnUnlocked ? (
                      <LockOpen className="w-3.5 h-3.5 text-emerald-700 shrink-0" />
                    ) : (
                      <Lock className="w-3.5 h-3.5 text-amber-700 shrink-0" />
                    )}
                    <span>Gói đề Sở Hà Nội</span>
                  </div>
                  <div className="text-[10px] text-slate-600 mt-0.5">2 đề - chính thức + biến thể</div>
                </div>
                <span
                  data-testid="hn-lock-badge"
                  className={`shrink-0 text-[10px] font-mono font-bold px-2 py-0.5 rounded ${
                    isHnUnlocked ? 'bg-emerald-700 text-white' : 'bg-amber-600 text-white'
                  }`}
                >
                  {isHnUnlocked ? 'ĐÃ MỞ' : `${hnUnlockCost} XU`}
                </span>
              </button>
            </div>
          )}

          {/* universal shuffle + number mutation controls for all T12 & VL12 exams */}
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2.5 sm:gap-3 rounded border border-slate-200 bg-slate-50/70 px-3 py-2.5">
            <div className="text-xs text-slate-700">
              <span className="font-bold text-slate-900">Tùy chỉnh đề thi:</span>{' '}
              <span className="text-slate-600">
                {shuffleSpecial ? 'Đang bật Đảo câu' : 'Giữ nguyên thứ tự gốc'} •{' '}
                {mutateNumbers ? 'Đang bật Thay đổi số liệu' : 'Số liệu gốc'}
              </span>
            </div>
            <div className="grid grid-cols-2 sm:flex items-center gap-2">
              <button
                type="button"
                data-testid="toggle-shuffle-questions"
                aria-pressed={shuffleSpecial}
                onClick={() => setShuffleSpecial((prev) => !prev)}
                className={`inline-flex items-center justify-center gap-1.5 rounded border px-3 py-2 sm:py-1.5 text-xs font-bold transition-colors ${
                  shuffleSpecial
                    ? 'border-blue-700 bg-blue-600 text-white'
                    : 'border-slate-300 bg-white text-slate-700 hover:bg-slate-100'
                }`}
              >
                <Shuffle className="w-3.5 h-3.5 shrink-0" />
                <span>Đảo câu</span>
              </button>
              <button
                type="button"
                data-testid="toggle-mutate-numbers"
                aria-pressed={mutateNumbers}
                onClick={() => setMutateNumbers((prev) => !prev)}
                className={`inline-flex items-center justify-center gap-1.5 rounded border px-3 py-2 sm:py-1.5 text-xs font-bold transition-colors ${
                  mutateNumbers
                    ? 'border-amber-700 bg-amber-600 text-white'
                    : 'border-slate-300 bg-white text-slate-700 hover:bg-slate-100'
                }`}
              >
                <SlidersHorizontal className="w-3.5 h-3.5 shrink-0" />
                <span>Thay đổi số liệu</span>
              </button>
            </div>
          </div>

          {/* Candidate administrative info */}
          <div className="border-t border-slate-200 pt-4">
            <label className="block text-xs font-bold text-slate-700 mb-2">
              Thông tin Thí sinh (để trống nếu tự điền trực tiếp trên Phiếu TLTN)
            </label>
            <div className="grid grid-cols-1 sm:grid-cols-4 gap-3 text-xs">
              <div className="sm:col-span-2">
                <span className="block text-slate-500 mb-1">Họ và tên</span>
                <input
                  type="text"
                  data-testid="input-full-name"
                  placeholder="Nhập họ và tên..."
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  className="w-full rounded border border-slate-300 px-2.5 py-2 sm:py-1.5 text-base sm:text-xs"
                />
              </div>
              <div>
                <span className="block text-slate-500 mb-1">Lớp</span>
                <input
                  type="text"
                  data-testid="input-class-name"
                  placeholder="VD: 12A1"
                  value={className}
                  onChange={(e) => setClassName(e.target.value)}
                  className="w-full rounded border border-slate-300 px-2.5 py-2 sm:py-1.5 text-base sm:text-xs"
                />
              </div>
              <div>
                <span className="block text-slate-500 mb-1">Giới tính</span>
                <select
                  data-testid="select-gender"
                  value={gender}
                  onChange={(e) => setGender(e.target.value)}
                  className="w-full rounded border border-slate-300 px-2.5 py-2 sm:py-1.5 text-base sm:text-xs bg-white"
                >
                  <option value="">-- Chọn --</option>
                  <option value="Nam">Nam</option>
                  <option value="Nữ">Nữ</option>
                </select>
              </div>
              <div className="sm:col-span-2">
                <span className="block text-slate-500 mb-1">Ngày sinh</span>
                <input
                  type="text"
                  data-testid="input-dob"
                  placeholder="dd/mm/yyyy"
                  value={dob}
                  onChange={(e) => setDob(e.target.value)}
                  className="w-full rounded border border-slate-300 px-2.5 py-2 sm:py-1.5 text-base sm:text-xs"
                />
              </div>
            </div>
          </div>

          <div className="pt-2 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div className="text-xs text-slate-500 flex items-center gap-1.5">
              <Users className="w-4 h-4 text-slate-400 shrink-0" />
              <span>Phòng tự sinh 6 Mã đề 3 chữ số (101–999)</span>
            </div>
            <button
              type="submit"
              data-testid="btn-start-exam"
              disabled={starting || !catalog}
              className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded bg-blue-700 text-white text-sm font-bold hover:bg-blue-800 disabled:opacity-50 shadow-sm"
            >
              <Play className="w-4 h-4" />
              <span>{starting ? 'Đang phát đề & xếp phòng...' : 'Vào Phòng Thi Ngay'}</span>
            </button>
          </div>
        </form>

        {/* Right sidebar: Recent Exam Rooms + Weekly Competitive Leaderboard */}
        <div className="lg:col-span-4 space-y-5">
          <aside className="bg-white border border-slate-300 rounded-md p-4 shadow-sm">
            <div className="flex items-center justify-between border-b border-slate-200 pb-2.5 mb-3">
              <h2 className="text-sm font-bold text-slate-900 flex items-center gap-1.5">
                <History className="w-4 h-4 text-slate-600" />
                <span>Lịch sử Ca thi Gần đây</span>
              </h2>
              <span className="text-[11px] text-slate-500">{recentRooms.length} phòng</span>
            </div>

            {recentRooms.length === 0 ? (
              <p className="text-xs text-slate-500 py-4 text-center">
                Chưa có ca thi nào. Bấm <strong>Vào Phòng Thi Ngay</strong> để bắt đầu.
              </p>
            ) : (
              <div className="space-y-2 max-h-[260px] overflow-y-auto pr-1">
                {recentRooms.map((r) => (
                  <div
                    key={r.id}
                    className="p-2.5 rounded border border-slate-200 hover:border-blue-400 bg-slate-50/70 flex items-center justify-between gap-2 text-xs"
                  >
                    <div className="min-w-0">
                      <div className="font-bold text-slate-900 truncate">
                        {r.subject} • Phòng {r.room_number} • Mã {r.ma_de}
                      </div>
                      <div className="text-[11px] text-slate-500 font-mono">
                        SBD {r.sbd} • {r.created_iso.replace('T', ' ')}
                      </div>
                    </div>
                    <div className="text-right shrink-0">
                      {r.status === 'completed' && r.total_score !== null ? (
                        <button
                          type="button"
                          onClick={() => void handleOpenPastRoom(r.id)}
                          className="px-2 py-1 rounded bg-blue-50 border border-blue-300 text-blue-900 font-mono font-bold hover:bg-blue-100"
                        >
                          {r.total_score.toFixed(2)}đ (#{r.rank})
                        </button>
                      ) : (
                        <button
                          type="button"
                          onClick={() => void resumeRoom(r.id)}
                          className="px-2 py-1 rounded bg-amber-100 border border-amber-400 text-amber-900 font-semibold"
                        >
                          Tiếp tục
                        </button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </aside>

          <LeaderboardPanel
            data={leaderboard}
            activeCategory={lbCategory}
            onChangeCategory={(c) => void handleChangeLbCategory(c)}
            onRefresh={() => void handleChangeLbCategory(lbCategory)}
          />
        </div>
      </main>

      {/* Bottom private homework unlock bar — visible strictly to admin account */}
      {currentUser.is_admin && (
        <footer
          data-testid="homework-unlock-bar"
          className="mt-8 bg-white border-t-2 border-slate-900 shadow-sm"
        >
          <div className="max-w-6xl mx-auto px-4 py-4">
            <form
              onSubmit={handleUnlockHomework}
              className="flex flex-col md:flex-row md:items-center justify-between gap-4"
            >
              <div className="flex items-start gap-3 min-w-0">
                <div className="w-9 h-9 rounded bg-slate-900 text-white flex items-center justify-center shrink-0 mt-0.5">
                  <KeyRound className="w-4 h-4" />
                </div>
                <div className="min-w-0">
                  <div className="flex flex-wrap items-center gap-2">
                    <h2 className="text-sm font-bold text-slate-900">
                      Mở Khóa Bài Làm Độc Lập (Phòng Thi Riêng)
                    </h2>
                  </div>
                  <p className="text-xs text-slate-600 mt-0.5">
                    Nhập mã truy cập riêng do hệ thống cấp để mở phòng làm bài độc lập (1 thí sinh).
                  </p>
                </div>
              </div>

              <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2 md:min-w-[440px]">
                <input
                  type="password"
                  autoComplete="off"
                  data-testid="input-homework-code"
                  value={hwCodeInput}
                  onChange={(e) => {
                    setHwCodeInput(e.target.value)
                    if (hwError) setHwError(null)
                  }}
                  placeholder="Dán mã truy cập bài tập..."
                  className="flex-1 rounded border border-slate-300 px-3 py-2 text-base sm:text-xs font-mono text-slate-900 placeholder:text-slate-400 focus:outline-none focus:border-slate-900 focus:ring-1 focus:ring-slate-900"
                />
                <button
                  type="submit"
                  data-testid="btn-unlock-homework"
                  disabled={hwUnlocking}
                  className="inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded bg-slate-900 text-white text-xs font-bold hover:bg-slate-800 disabled:opacity-50 whitespace-nowrap"
                >
                  <LockOpen className="w-3.5 h-3.5" />
                  <span>{hwUnlocking ? 'Đang xác thực...' : 'Mở khóa phòng riêng'}</span>
                </button>
              </div>
            </form>

            {hwError && (
              <div
                data-testid="homework-unlock-error"
                className="mt-2.5 px-3 py-2 rounded bg-red-50 border border-red-200 text-xs text-red-800 flex items-center gap-2"
              >
                <AlertTriangle className="w-3.5 h-3.5 shrink-0 text-red-600" />
                <span>{hwError}</span>
              </div>
            )}
          </div>
        </footer>
      )}
      {/* Daily Check-in & Weekly Reward Mailbox Modal */}
      {mailboxOpen && (
        <MailboxModal
          mailbox={mailbox}
          onClose={() => setMailboxOpen(false)}
          onUpdated={(nextMb, _coinsAdded, updatedUser) => {
            setMailbox(nextMb)
            if (updatedUser) setCurrentUser(updatedUser)
            void loadLobbyData()
          }}
        />
      )}
      {/* Peer-to-peer Coin Transfer Modal */}
      {transferOpen && currentUser && (
        <TransferCoinsModal
          currentUser={currentUser}
          onClose={() => setTransferOpen(false)}
          onTransferred={(updatedUser) => {
            setCurrentUser(updatedUser)
            void loadLobbyData()
          }}
        />
      )}
      {/* Full User Profile & Settings Modal */}
      {profileOpen && currentUser && (
        <ProfileModal
          initialTab={profileTab}
          user={currentUser}
          onClose={() => setProfileOpen(false)}
          onUserUpdated={(updatedUser) => {
            setCurrentUser(updatedUser)
            applyUserPreferences(updatedUser)
            void loadLobbyData()
          }}
        />
      )}
    </div>
  )
}

export default App

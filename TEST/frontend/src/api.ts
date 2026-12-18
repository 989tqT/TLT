import type {
  CatalogResponse,
  LeaderboardResponse,
  MailboxResponse,
  ProfileDetailResponse,
  ProgressResponse,
  RoomLiveState,
  RoomResultsResponse,
  RoomSessionResponse,
  UserAnswers,
  UserProfile,
} from './types'

export const STORAGE_AUTH_TOKEN = 'tlt_auth_token'
export const STORAGE_KNOWN_USER = 'tlt_known_user'

export function getAuthToken(): string | null {
  try {
    return window.localStorage.getItem(STORAGE_AUTH_TOKEN)
  } catch {
    return null
  }
}

export function setAuthToken(token: string | null): void {
  try {
    if (token) {
      window.localStorage.setItem(STORAGE_AUTH_TOKEN, token)
      window.localStorage.setItem(STORAGE_KNOWN_USER, '1')
    } else {
      window.localStorage.removeItem(STORAGE_AUTH_TOKEN)
    }
  } catch {
    // ignore storage restriction
  }
}

async function reqJson<T>(url: string, options?: RequestInit): Promise<T> {
  const token = getAuthToken()
  const authHeaders: Record<string, string> = token ? { Authorization: `Bearer ${token}` } : {}
  const res = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      ...authHeaders,
      ...(options?.headers || {}),
    },
    ...options,
  })
  if (!res.ok) {
    const text = await res.text()
    let detail = text
    try {
      const parsed = JSON.parse(text)
      detail = parsed.detail || text
    } catch {
      // keep raw text
    }
    throw new Error(detail || `HTTP ${res.status}`)
  }
  return res.json() as Promise<T>
}

export function fetchCatalog(): Promise<CatalogResponse> {
  return reqJson('/api/catalog')
}

export function createRoom(payload: {
  exam_period?: string
  mode: 'subject' | 'random' | 'matrix_composite' | 'comprehensive'
  subject: 'T12' | 'VL12'
  exam_id?: string | null
  preserve_order?: boolean
  mutate_numbers?: boolean
  duration_sec?: number | null
  bot_count?: number | null
  variant_count?: number
  full_name: string
  gender: string
  dob: string
  class_name: string
  exam_council: string
  exam_site: string
}): Promise<RoomSessionResponse> {
  return reqJson('/api/rooms', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function fetchRoomSession(roomId: string): Promise<RoomSessionResponse> {
  return reqJson(`/api/rooms/${roomId}`)
}

export function fetchRoomState(roomId: string): Promise<RoomLiveState> {
  return reqJson(`/api/rooms/${roomId}/state`)
}

export function autosaveRoom(
  roomId: string,
  payload: {
    answers: UserAnswers
    omr_sbd_filled: string
    omr_made_filled: string
    omr_meta: Record<string, unknown>
  }
): Promise<{ saved: boolean; remaining_sec: number }> {
  return reqJson(`/api/rooms/${roomId}/autosave`, {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function submitRoom(
  roomId: string,
  payload: {
    answers: UserAnswers
    omr_sbd_filled: string
    omr_made_filled: string
    omr_meta: Record<string, unknown>
    auto_submitted?: boolean
    access_code?: string
  }
): Promise<RoomResultsResponse> {
  return reqJson(`/api/rooms/${roomId}/submit`, {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function unlockSoloHomework(payload: {
  access_code: string
  full_name?: string
  gender?: string
  dob?: string
  class_name?: string
}): Promise<RoomSessionResponse> {
  return reqJson('/api/homework/unlock', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function fetchRoomResults(roomId: string): Promise<RoomResultsResponse> {
  return reqJson(`/api/rooms/${roomId}/results`)
}

export function fetchRecentRooms(): Promise<{
  rooms: {
    id: string
    subject: 'T12' | 'VL12'
    mode: string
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
}> {
  return reqJson('/api/rooms')
}

export function fetchProgress(): Promise<ProgressResponse> {
  return reqJson('/api/progress')
}

export function fetchAuthStatus(): Promise<{ has_users: boolean; user_count: number }> {
  return reqJson('/api/auth/status')
}

export function fetchCurrentUser(): Promise<{ authenticated: boolean; user: UserProfile | null }> {
  return reqJson('/api/auth/me')
}

export function registerAccount(payload: {
  username: string
  password: string
  display_name?: string
}): Promise<{ token: string; user: UserProfile }> {
  return reqJson('/api/auth/register', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function loginAccount(payload: {
  username: string
  password: string
}): Promise<{ token: string; user: UserProfile; checkin?: { new_daily_mail: boolean; new_weekly_mail: boolean } }> {
  return reqJson('/api/auth/login', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function logoutAccount(): Promise<{ ok: boolean }> {
  return reqJson('/api/auth/logout', { method: 'POST' })
}

export function fetchProfileDetail(): Promise<ProfileDetailResponse> {
  return reqJson('/api/auth/profile-detail')
}

export function patchUserProfile(payload: {
  display_name?: string
  profile?: Record<string, unknown>
}): Promise<{ user: UserProfile }> {
  return reqJson('/api/auth/profile', {
    method: 'PATCH',
    body: JSON.stringify(payload),
  })
}

export function changeAccountPassword(payload: {
  current_password: string
  new_password: string
}): Promise<{ ok: boolean }> {
  return reqJson('/api/auth/change-password', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function logUserBehavior(event_type: string, detail: Record<string, unknown> = {}): Promise<{ logged: boolean }> {
  return reqJson('/api/auth/activity', {
    method: 'POST',
    body: JSON.stringify({ event_type, detail }),
  })
}

export function fetchLeaderboard(category = 'rank_points'): Promise<LeaderboardResponse> {
  return reqJson(`/api/leaderboard?category=${encodeURIComponent(category)}`)
}

export function fetchMailbox(): Promise<MailboxResponse> {
  return reqJson('/api/mailbox')
}

export function claimMailbox(mailId?: string): Promise<{
  claimed_count: number
  coins_added: number
  coins: number
  is_unlimited_coins?: boolean
  user?: UserProfile | null
  mailbox: MailboxResponse
}> {
  return reqJson('/api/mailbox/claim', {
    method: 'POST',
    body: JSON.stringify({ mail_id: mailId ?? null }),
  })
}

export function unlockExam(examId: string): Promise<{
  exam_id: string
  already_unlocked: boolean
  coins_spent: number
  user: UserProfile
}> {
  return reqJson('/api/exams/unlock', {
    method: 'POST',
    body: JSON.stringify({ exam_id: examId }),
  })
}

export function transferCoins(payload: {
  recipient_username: string
  amount: number
  note?: string
}): Promise<{
  tx_id: string
  recipient_username: string
  recipient_display_name: string
  amount: number
  fee: number
  total_debit: number
  user: UserProfile
}> {
  return reqJson('/api/coins/transfer', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

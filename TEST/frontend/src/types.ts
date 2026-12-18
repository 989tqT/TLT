export type SubjectCode = 'T12' | 'VL12'

export interface ExamPeriodInfo {
  id: string
  label: string
  short_label: string
  school_year: string
  active: boolean
}

export interface SubjectExamSummary {
  exam_id: string
  source_code: string
  qti_id?: string
  series?: string
  source_pdf_name?: string
  source_pdf_url?: string
  batch: string
  part1_count: number
  part2_count: number
  part3_count: number
}

export interface ComprehensiveExamSummary {
  exam_id: string
  pack_id?: string
  pack_exam_ids?: string[]
  title: string
  source_code: string
  qti_id?: string
  unlock_cost?: number
  source_pdf_name?: string
  source_pdf_url?: string
  duration_minutes: number
  part1_count: number
  part2_count: number
  part3_count: number
}

export interface SubjectCatalog {
  code: SubjectCode
  name: string
  full_title: string
  duration_minutes: number
  scoring: {
    part1_count: number
    part1_points_each: number
    part2_count: number
    part2_progressive: Record<string, number>
    part3_count: number
    part3_points_each: number
  }
  topics: Record<string, string>
  extra_resources: {
    topic_drills: string[]
    review_outlines: string[]
  }
  exams: SubjectExamSummary[]
  comprehensive_exams?: ComprehensiveExamSummary[]
}

export interface CatalogResponse {
  system_name: string
  school_year: string
  exam_periods: ExamPeriodInfo[]
  subjects: Record<SubjectCode, SubjectCatalog>
  quang_ninh_exam?: ComprehensiveExamSummary | null
  ha_noi_exam?: ComprehensiveExamSummary | null
  total_exams: number
  total_comprehensive?: number
}

export interface ExamImage {
  alt: string
  url: string
  filename: string
}

export interface Part1Question {
  id: string
  number: number
  orig_label?: string
  stem: string
  images: ExamImage[]
  options: { label: 'A' | 'B' | 'C' | 'D'; text: string }[]
  topic: string
  level: string
}

export interface Part2Subitem {
  label: 'a' | 'b' | 'c' | 'd'
  text: string
  topic: string
  level: string
}

export interface Part2Question {
  id: string
  number: number
  orig_label?: string
  stem: string
  images: ExamImage[]
  subitems: Part2Subitem[]
  topic: string
}

export interface Part3Question {
  id: string
  number: number
  orig_label?: string
  stem: string
  images: ExamImage[]
  topic: string
  level: string
}

export interface ExamPayload {
  exam_id: string
  source_code: string
  series?: string
  is_comprehensive?: boolean
  is_mutated?: boolean
  mutated_question_count?: number
  is_homework?: boolean
  homework_id?: string
  homework_mode?: string
  time_limit_minutes?: number
  source_pdf_name?: string
  source_pdf_url?: string
  exam_stamp?: string
  ma_de: string
  subject: SubjectCode
  subject_name: string
  full_title: string
  duration_minutes: number
  preamble: string
  scoring: SubjectCatalog['scoring']
  topics: Record<string, string>
  part1: Part1Question[]
  part2: Part2Question[]
  part3: Part3Question[]
}

export interface UserAnswers {
  part1: Record<string, string[]>
  part2: Record<string, Record<'a' | 'b' | 'c' | 'd', 'Đ' | 'S' | null>>
  part3: Record<string, string>
}

export interface OmrAdminMeta {
  exam_name: string
  exam_date: string
  council: string
  site: string
  room_number: string
  class_name: string
  full_name: string
  dob: string
  gender: string
  signature: string
}

export interface RoomSessionResponse {
  room: {
    id: string
    subject: SubjectCode
    mode: string
    source_exam_id: string
    duration_sec: number
    started_at: number
    ends_at: number
    remaining_sec: number
    elapsed_sec?: number
    is_solo?: boolean
    is_unlimited?: boolean
    homework_id?: string | null
    time_limit_minutes?: number | null
    status: 'active' | 'completed'
    total_candidates: number
    submitted_count: number
    room_number: string
    exam_council: string
    exam_site: string
    exam_title: string
    created_iso: string
    variant_codes: string[]
  }
  candidate: {
    sbd: string
    full_name: string
    gender: string
    dob: string
    class_name: string
    seat_no: number
    ma_de: string
    omr_sbd_filled: string
    omr_made_filled: string
    omr_meta: Partial<OmrAdminMeta>
    answers: UserAnswers
  }
  exam: ExamPayload
}

export interface RoomLiveState {
  room_id: string
  status: 'active' | 'completed'
  server_time: number
  remaining_sec: number
  elapsed_sec?: number
  is_solo?: boolean
  is_unlimited?: boolean
  submitted_count: number
  total_candidates: number
}

export interface TopicAccuracy {
  code: string
  name: string
  correct: number
  total: number
  accuracy: number
}

export interface GradedPart1Detail {
  id: string
  selected: string[]
  correct: string
  is_correct: boolean
  points: number
  topic: string
  level: string
  explanation: string
}

export interface GradedPart2Detail {
  id: string
  correct_count: number
  points: number
  topic: string
  explanation: string
  subitems: Record<
    'a' | 'b' | 'c' | 'd',
    {
      selected: 'Đ' | 'S' | null
      correct: 'Đ' | 'S'
      is_correct: boolean
      topic: string
      level: string
    }
  >
}

export interface GradedPart3Detail {
  id: string
  input: string
  correct: string
  is_correct: boolean
  omr_valid: boolean
  omr_warnings: string[]
  points: number
  topic: string
  level: string
  explanation: string
}

export interface GradedCandidateRow {
  queue_order: number
  sbd: string
  full_name: string
  class_name: string
  seat_no: number
  is_user: boolean
  ma_de: string
  omr_sbd_filled: string
  omr_made_filled: string
  score_p1: number
  score_p2: number
  score_p3: number
  total_score: number
  rank: number
  omr_warnings: string[]
  summary: {
    p1_correct: number
    p1_total: number
    p2_sub_correct: number
    p2_sub_total: number
    p3_correct: number
    p3_total: number
  }
  topic_accuracy: Record<string, TopicAccuracy>
  details?: {
    part1: Record<string, GradedPart1Detail>
    part2: Record<string, GradedPart2Detail>
    part3: Record<string, GradedPart3Detail>
  }
}

export interface RoomResultsResponse {
  room: {
    id: string
    subject: SubjectCode
    mode: string
    source_exam_id: string
    room_number: string
    exam_council: string
    exam_site: string
    exam_title: string
    created_iso: string
    status: string
    is_solo?: boolean
    homework_id?: string | null
    time_limit_minutes?: number | null
    is_unlimited?: boolean
  }
  stats: {
    total_candidates: number
    mean: number
    median: number
    stdev: number
    max: number
    min: number
    histogram: { label: string; min: number; max: number; count: number }[]
  }
  user: GradedCandidateRow
  user_percentile: number
  exam_payload: ExamPayload
  graded_by_sbd: GradedCandidateRow[]
  ranked: GradedCandidateRow[]
  reports: {
    room_summary_pdf_url: string | null
    room_summary_pdf_path: string | null
    user_snapshot_pdf_url: string | null
    user_snapshot_pdf_path: string | null
    user_snapshot_json_path: string | null
    solo_report_pdf_url?: string | null
    solo_report_pdf_path?: string | null
    solo_report_json_path?: string | null
  }
  exam_reward?: ExamReward
}

export type RankTierId =
  | 'unranked'
  | 'bronze'
  | 'silver'
  | 'gold'
  | 'platinum'
  | 'emerald'
  | 'diamond'
  | 'master'
  | 'challenger'

export interface RankTierInfo {
  id: RankTierId
  name: string
  en: string
  color: string
  min_rp: number
  stipend: number
  next_id?: RankTierId | null
  next_name?: string | null
  next_min_rp?: number | null
  rp_to_next?: number
  progress_pct?: number
}

export type FlameStageId = 'dormant' | 'spark' | 'blaze' | 'cobalt' | 'plasma' | 'phoenix'

export interface FlameStageInfo {
  stage: FlameStageId
  label: string
  tier: number
  next_milestone: number
}

export interface UserProfile {
  id: string
  username: string
  display_name: string
  is_admin?: boolean
  is_hidden_from_leaderboard?: boolean
  is_ranked?: boolean
  leaderboard_min_points?: number
  points_to_rank?: number
  coins: number
  is_unlimited_coins?: boolean
  unlocked_exams?: string[]
  rank_points: number
  rank_tier: RankTierInfo
  total_points: number
  exams_completed: number
  avg_score: number
  total_study_sec: number
  study_minutes: number
  questions_answered: number
  high_score_count: number
  perfect_scores: number
  current_streak: number
  longest_streak: number
  flame: FlameStageInfo
  daily_coin_exams_used?: number
  daily_coin_exams_max?: number
  last_login_date: string | null
  created_iso: string
  profile: Record<string, unknown>
  unread_mail_count: number
  claimable_mail_count: number
}

export interface ProfileDetailResponse {
  user: UserProfile
  leaderboard_status: {
    qualified: boolean
    is_hidden_admin: boolean
    current_rank: number | null
    total_ranked_players: number
    min_total_points: number
    points_needed: number
  }
  academics: {
    exams_completed: number
    total_points: number
    avg_score: number
    best_score: number
    worst_score: number
    high_score_count: number
    perfect_scores: number
    questions_answered: number
    total_study_sec: number
    avg_study_sec_per_exam: number
    by_subject: Record<
      string,
      {
        attempts: number
        avg_score: number
        best_score: number
        total_points: number
      }
    >
    part_averages: {
      p1: number
      p2: number
      p3: number
    }
  }
  economy: {
    coins: number
    mail_coins_claimed: number
    coins_spent_unlocks: number
    coins_sent: number
    fees_paid: number
    transfers_sent_count: number
    coins_received: number
    transfers_received_count: number
    daily_coin_exams_used: number
    daily_coin_exams_max: number
  }
  unlocked_packs: {
    id: string
    title: string
    cost_paid: number
    unlocked_iso: string
  }[]
  recent_exams: {
    room_id: string
    subject: SubjectCode
    source_exam_id: string
    exam_title: string
    total_score: number
    score_p1: number
    score_p2: number
    score_p3: number
    rank: number
    total_candidates: number
    created_iso: string
  }[]
  recent_activity: {
    event_type: string
    detail: Record<string, unknown>
    created_iso: string
  }[]
}

export interface ExamReward {
  rp_earned: number
  coins_earned: number
  new_coins: number
  new_rank_points: number
  old_tier: RankTierInfo
  new_tier: RankTierInfo
  rank_up: boolean
  daily_cap_reached: boolean
  daily_coin_exams_used: number
  daily_coin_exams_max: number
}

export interface LeaderboardEntry {
  id: string
  position: number
  display_name: string
  class_name: string
  is_current_user: boolean
  is_real_user: boolean
  rank_points: number
  rank_tier: RankTierInfo
  total_points: number
  exams_completed: number
  study_minutes: number
  avg_score: number
  current_streak: number
  flame: FlameStageInfo
  high_score_count: number
  perfect_scores: number
  coins: number
  projected_weekly_coins: number
  metric_value: number
}

export interface LeaderboardResponse {
  category: string
  categories: { id: string; label: string; unit: string; desc: string }[]
  min_total_points?: number
  season: {
    week_key: string
    multiplier: number
    multiplier_label: string
    seconds_until_payout: number
    next_payout_iso: string
  }
  rank_tiers: RankTierInfo[]
  weekly_payout_table: {
    from_rank: number
    to_rank: number | null
    base_coins: number
    boosted_coins: number
  }[]
  entries: LeaderboardEntry[]
  total_real_users?: number
  updated_iso?: string
  current_user_rank: number | null
  current_user_entry: LeaderboardEntry | null
  current_user_qualified?: boolean
  current_user_total_points?: number
  current_user_points_needed?: number
  current_user_is_hidden_admin?: boolean
}

export interface MailboxMessage {
  id: string
  mail_key: string
  category: 'daily_checkin' | 'weekly_rank' | 'welcome' | 'milestone' | 'system' | 'transfer_received' | 'transfer_fee' | 'special'
  title: string
  body: string
  coins_reward: number
  streak_day: number
  multiplier: number
  meta: Record<string, unknown>
  is_read: boolean
  claimed: boolean
  claimed_iso: string | null
  created_iso: string
}

export interface MailboxResponse {
  coins: number
  is_unlimited_coins?: boolean
  current_streak: number
  longest_streak: number
  flame: FlameStageInfo
  cycle_day: number
  daily_cycle: { day: number; coins: number; reached: boolean }[]
  messages: MailboxMessage[]
}

export interface ProgressSnapshot {
  room_id: string
  generated_at: string
  date_path: string
  subject: SubjectCode
  source_exam_id: string
  sbd: string
  full_name: string
  ma_de: string
  score_p1: number
  score_p2: number
  score_p3: number
  total_score: number
  rank: number
  total_candidates: number
  percentile: number
  room_mean: number
  summary: GradedCandidateRow['summary']
  omr_warnings: string[]
  topic_accuracy: Record<string, TopicAccuracy>
  json_rel_path: string
  pdf_url: string | null
}

export interface ProgressResponse {
  snapshots: ProgressSnapshot[]
  by_subject: Record<
    string,
    {
      attempts: number
      avg_score: number
      best_score: number
      latest_score: number
      score_delta: number
      part_accuracy: { part1: number; part2: number; part3: number }
      topics: { code: string; name: string; correct: number; total: number; accuracy: number; delta: number }[]
    }
  >
  total_snapshots: number
}

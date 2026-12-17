import React, { useState } from 'react'
import { AlertCircle, KeyRound, Lock, ShieldCheck, User, UserPlus } from 'lucide-react'
import { loginAccount, registerAccount, setAuthToken } from '../api'
import type { UserProfile } from '../types'

interface AuthGateProps {
  hasExistingUsers: boolean
  isKnownLocalUser: boolean
  onAuthenticated: (user: UserProfile, isNewRegistration: boolean) => void
}

export const AuthGate: React.FC<AuthGateProps> = ({
  hasExistingUsers,
  isKnownLocalUser,
  onAuthenticated,
}) => {
  const showDualTabs = hasExistingUsers || isKnownLocalUser
  const [tab, setTab] = useState<'login' | 'register'>(showDualTabs ? 'login' : 'register')
  const [username, setUsername] = useState('')
  const [displayName, setDisplayName] = useState('')
  const [password, setPassword] = useState('')
  const [confirmPassword, setConfirmPassword] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    const u = username.trim()
    if (u.length < 2) {
      setError('Vui lòng nhập tên tài khoản (từ 2 ký tự trở lên).')
      return
    }
    if (password.length < 4) {
      setError('Mật khẩu cần ít nhất 4 ký tự.')
      return
    }
    if (tab === 'register' && password !== confirmPassword) {
      setError('Mật khẩu nhập lại không khớp.')
      return
    }

    setSubmitting(true)
    try {
      if (tab === 'register') {
        const res = await registerAccount({
          username: u,
          password,
          display_name: displayName.trim() || u,
        })
        setAuthToken(res.token)
        onAuthenticated(res.user, true)
      } else {
        const res = await loginAccount({ username: u, password })
        setAuthToken(res.token)
        onAuthenticated(res.user, false)
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Không thể xác thực tài khoản')
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <div
      data-testid="auth-gate"
      className="min-h-app-dvh bg-[#E9ECEF] flex items-center justify-center px-3 sm:px-4 py-6 sm:py-10 safe-pt safe-pb safe-px"
    >
      <div className="w-full max-w-md bg-white border border-slate-300 rounded-lg shadow-sm overflow-hidden">
        {/* Header band */}
        <div className="px-4 sm:px-6 pt-5 sm:pt-6 pb-4 border-b border-slate-200 bg-slate-50/70">
          <div className="flex items-center justify-between gap-2">
            <div>
              <h1 className="font-serif text-xl font-bold text-slate-900">Trạm Luyện Thi</h1>
              <p className="text-xs text-slate-600 mt-0.5">
                {tab === 'register'
                  ? 'Tạo hồ sơ thí sinh để lưu toàn bộ tiến trình, bậc hạng và Xu thưởng'
                  : 'Đăng nhập để tiếp tục luyện thi và đồng bộ toàn bộ kết quả của bạn'}
              </p>
            </div>
            <div className="w-10 h-10 rounded-lg bg-blue-700 text-white flex items-center justify-center shrink-0">
              {tab === 'register' ? <UserPlus className="w-5 h-5" /> : <KeyRound className="w-5 h-5" />}
            </div>
          </div>

          {/* Returning visitor 2-tab switcher (always switchable too) */}
          <div className="mt-4 grid grid-cols-2 rounded-md border border-slate-300 bg-white p-0.5 text-xs font-bold">
            <button
              type="button"
              data-testid="auth-tab-login"
              onClick={() => {
                setTab('login')
                setError(null)
              }}
              className={`py-2 rounded transition-colors ${
                tab === 'login' ? 'bg-blue-700 text-white' : 'text-slate-700 hover:bg-slate-100'
              }`}
            >
              Đăng nhập
            </button>
            <button
              type="button"
              data-testid="auth-tab-register"
              onClick={() => {
                setTab('register')
                setError(null)
              }}
              className={`py-2 rounded transition-colors ${
                tab === 'register' ? 'bg-blue-700 text-white' : 'text-slate-700 hover:bg-slate-100'
              }`}
            >
              Đăng ký mới
            </button>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="p-4 sm:p-6 space-y-4">
          {!showDualTabs && tab === 'register' && (
            <div className="rounded border border-blue-200 bg-blue-50 px-3 py-2 text-xs text-blue-900">
              Chào mừng bạn lần đầu vào Trạm! Hãy đặt <strong>Tên tài khoản</strong> và <strong>Mật khẩu</strong> để kích hoạt hồ sơ &amp; nhận ngay <strong>+20 Xu chào mừng</strong> trong Hộp thư.
            </div>
          )}

          {error && (
            <div
              data-testid="auth-error"
              className="rounded border border-red-300 bg-red-50 px-3 py-2 text-xs text-red-800 flex items-center gap-2"
            >
              <AlertCircle className="w-4 h-4 shrink-0 text-red-600" />
              <span>{error}</span>
            </div>
          )}

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">
              Tên đăng nhập {tab === 'register' ? '(dùng để đăng nhập lại)' : ''}
            </label>
            <div className="relative">
              <User className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                type="text"
                data-testid="auth-input-username"
                autoComplete="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="VD: minhquan12a1 hoặc họ tên của bạn"
                className="w-full rounded border border-slate-300 pl-9 pr-3 py-2 text-base sm:text-sm text-slate-900 focus:outline-none focus:border-blue-700 focus:ring-1 focus:ring-blue-700"
              />
            </div>
          </div>

          {tab === 'register' && (
            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">
                Tên hiển thị <span className="font-normal text-slate-500">(tùy chọn)</span>
              </label>
              <input
                type="text"
                data-testid="auth-input-displayname"
                value={displayName}
                onChange={(e) => setDisplayName(e.target.value)}
                placeholder="Để trống sẽ dùng tên đăng nhập"
                className="w-full rounded border border-slate-300 px-3 py-2 text-base sm:text-sm text-slate-900 focus:outline-none focus:border-blue-700 focus:ring-1 focus:ring-blue-700"
              />
            </div>
          )}

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">Mật khẩu</label>
            <div className="relative">
              <Lock className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                type="password"
                data-testid="auth-input-password"
                autoComplete={tab === 'register' ? 'new-password' : 'current-password'}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Tối thiểu 4 ký tự..."
                className="w-full rounded border border-slate-300 pl-9 pr-3 py-2 text-base sm:text-sm text-slate-900 focus:outline-none focus:border-blue-700 focus:ring-1 focus:ring-blue-700"
              />
            </div>
          </div>

          {tab === 'register' && (
            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Nhập lại mật khẩu</label>
              <div className="relative">
                <Lock className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
                <input
                  type="password"
                  data-testid="auth-input-confirm-password"
                  autoComplete="new-password"
                  value={confirmPassword}
                  onChange={(e) => setConfirmPassword(e.target.value)}
                  placeholder="Nhập lại mật khẩu..."
                  className="w-full rounded border border-slate-300 pl-9 pr-3 py-2 text-base sm:text-sm text-slate-900 focus:outline-none focus:border-blue-700 focus:ring-1 focus:ring-blue-700"
                />
              </div>
            </div>
          )}

          <button
            type="submit"
            data-testid="auth-submit-btn"
            disabled={submitting}
            className="w-full py-2.5 rounded bg-blue-700 hover:bg-blue-800 text-white text-sm font-bold disabled:opacity-50 transition-colors"
          >
            {submitting
              ? 'Đang xác thực hồ sơ...'
              : tab === 'register'
                ? 'Tạo hồ sơ & Vào Trạm'
                : 'Đăng nhập vào Trạm'}
          </button>
        </form>
      </div>
    </div>
  )
}

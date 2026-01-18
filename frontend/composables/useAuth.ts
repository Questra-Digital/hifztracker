interface User {
  id: string
  email: string
  name: string
  is_admin: boolean
}

interface AuthState {
  isAuthenticated: boolean
  isAdmin: boolean
  user: User | null
}

export const useAuth = () => {
  const authState = useState<AuthState>('auth', () => ({
    isAuthenticated: false,
    isAdmin: false,
    user: null
  }))

  const api = useApi()

  const checkAuth = async () => {
    try {
      const response = await api.get<{
        is_authenticated: boolean
        is_admin: boolean
        user: User | null
      }>('/auth/me')
      
      authState.value = {
        isAuthenticated: response.is_authenticated,
        isAdmin: response.is_admin,
        user: response.user
      }
    } catch {
      authState.value = {
        isAuthenticated: false,
        isAdmin: false,
        user: null
      }
    }
    return authState.value
  }

  const requestOtp = async (email: string, name?: string) => {
    const response = await api.post<{
      success: boolean
      message: string
      otp_code?: string
    }>('/auth/request-otp', { email, name })
    return response
  }

  const verifyOtp = async (email: string, code: string) => {
    const response = await api.post<{
      is_authenticated: boolean
      is_admin: boolean
      user: User
    }>('/auth/verify-otp', { email, code })
    
    authState.value = {
      isAuthenticated: response.is_authenticated,
      isAdmin: response.is_admin,
      user: response.user
    }
    return response
  }

  const adminLogin = async (email: string, password: string) => {
    const response = await api.post<{
      is_authenticated: boolean
      is_admin: boolean
      user: User
    }>('/auth/admin-login', { email, password })
    
    authState.value = {
      isAuthenticated: response.is_authenticated,
      isAdmin: response.is_admin,
      user: response.user
    }
    return response
  }

  const logout = async () => {
    await api.post('/auth/logout')
    authState.value = {
      isAuthenticated: false,
      isAdmin: false,
      user: null
    }
  }

  return {
    authState,
    checkAuth,
    requestOtp,
    verifyOtp,
    adminLogin,
    logout
  }
}

<script setup lang="ts">
import { Mail, Lock, ArrowRight, Shield } from 'lucide-vue-next'

useSeoMeta({
  title: 'Login - The Hifdh Group',
  description: 'Login to your Hifdh Group account to track your Quran memorization progress.'
})

const { requestOtp, verifyOtp, adminLogin } = useAuth()
const router = useRouter()

const loginMode = ref<'student' | 'admin'>('student')
const step = ref<'email' | 'otp'>('email')
const email = ref('')
const name = ref('')
const otp = ref('')
const adminPassword = ref('')
const isLoading = ref(false)
const error = ref('')
const devOtp = ref('')
const isNewUser = ref(false)

const handleRequestOtp = async () => {
  if (!email.value) return
  
  error.value = ''
  isLoading.value = true
  
  try {
    const response = await requestOtp(email.value, name.value || undefined)
    if (response.otp_code) {
      devOtp.value = response.otp_code
    }
    step.value = 'otp'
  } catch (e: any) {
    error.value = e.message || 'Failed to send OTP'
  } finally {
    isLoading.value = false
  }
}

const handleVerifyOtp = async () => {
  if (!otp.value || otp.value.length !== 6) return
  
  error.value = ''
  isLoading.value = true
  
  try {
    await verifyOtp(email.value, otp.value)
    router.push('/dashboard')
  } catch (e: any) {
    error.value = e.message || 'Invalid OTP'
  } finally {
    isLoading.value = false
  }
}

const handleAdminLogin = async () => {
  if (!email.value || !adminPassword.value) return
  
  error.value = ''
  isLoading.value = true
  
  try {
    await adminLogin(email.value, adminPassword.value)
    router.push('/admin')
  } catch (e: any) {
    error.value = e.message || 'Invalid credentials'
  } finally {
    isLoading.value = false
  }
}

const resetForm = () => {
  step.value = 'email'
  email.value = ''
  name.value = ''
  otp.value = ''
  adminPassword.value = ''
  error.value = ''
  devOtp.value = ''
}

watch(loginMode, () => {
  resetForm()
})
</script>

<template>
  <div class="min-h-[80vh] flex items-center justify-center py-12 px-4">
    <div class="w-full max-w-md">
      <div class="text-center mb-8">
        <h1 class="text-3xl font-bold text-primary-800 mb-2">Welcome Back</h1>
        <p class="text-muted-foreground">Sign in to continue your Hifz journey</p>
      </div>

      <div class="flex gap-2 mb-6">
        <button
          :class="[
            'flex-1 py-2 rounded-lg font-medium transition-colors',
            loginMode === 'student' 
              ? 'bg-primary text-white' 
              : 'bg-muted text-muted-foreground hover:bg-muted/80'
          ]"
          @click="loginMode = 'student'"
          data-testid="button-student-login"
        >
          <Mail class="h-4 w-4 inline mr-2" />
          Student
        </button>
        <button
          :class="[
            'flex-1 py-2 rounded-lg font-medium transition-colors',
            loginMode === 'admin' 
              ? 'bg-primary text-white' 
              : 'bg-muted text-muted-foreground hover:bg-muted/80'
          ]"
          @click="loginMode = 'admin'"
          data-testid="button-admin-login"
        >
          <Shield class="h-4 w-4 inline mr-2" />
          Admin
        </button>
      </div>

      <div class="card">
        <div v-if="error" class="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg text-red-600 text-sm">
          {{ error }}
        </div>

        <div v-if="devOtp" class="mb-4 p-3 bg-blue-50 border border-blue-200 rounded-lg text-sm">
          <span class="font-medium text-blue-800">Dev Mode:</span>
          <span class="text-blue-600 ml-2">Your OTP is {{ devOtp }}</span>
        </div>

        <template v-if="loginMode === 'student'">
          <form v-if="step === 'email'" @submit.prevent="handleRequestOtp" class="space-y-4">
            <div>
              <label class="label mb-2 block">Email Address</label>
              <input
                v-model="email"
                type="email"
                required
                class="input"
                placeholder="your@email.com"
                data-testid="input-email"
              />
            </div>

            <div>
              <label class="label mb-2 block">
                Name 
                <span class="text-muted-foreground font-normal">(for new users)</span>
              </label>
              <input
                v-model="name"
                type="text"
                class="input"
                placeholder="Your name"
                data-testid="input-name"
              />
            </div>

            <button
              type="submit"
              :disabled="isLoading || !email"
              class="btn-primary w-full py-3"
              data-testid="button-request-otp"
            >
              {{ isLoading ? 'Sending...' : 'Send OTP' }}
              <ArrowRight class="h-4 w-4" />
            </button>
          </form>

          <form v-else @submit.prevent="handleVerifyOtp" class="space-y-4">
            <p class="text-sm text-muted-foreground mb-4">
              We've sent a 6-digit code to <strong>{{ email }}</strong>
            </p>

            <div>
              <label class="label mb-2 block">Enter OTP</label>
              <input
                v-model="otp"
                type="text"
                inputmode="numeric"
                maxlength="6"
                required
                class="input text-center text-2xl tracking-widest"
                placeholder="000000"
                data-testid="input-otp"
              />
            </div>

            <button
              type="submit"
              :disabled="isLoading || otp.length !== 6"
              class="btn-primary w-full py-3"
              data-testid="button-verify-otp"
            >
              {{ isLoading ? 'Verifying...' : 'Verify & Login' }}
            </button>

            <button
              type="button"
              class="btn-ghost w-full"
              @click="step = 'email'"
            >
              Use a different email
            </button>
          </form>
        </template>

        <template v-else>
          <form @submit.prevent="handleAdminLogin" class="space-y-4">
            <div>
              <label class="label mb-2 block">Admin Email</label>
              <input
                v-model="email"
                type="email"
                required
                class="input"
                placeholder="admin@email.com"
                data-testid="input-admin-email"
              />
            </div>

            <div>
              <label class="label mb-2 block">Password</label>
              <input
                v-model="adminPassword"
                type="password"
                required
                class="input"
                placeholder="Enter password"
                data-testid="input-admin-password"
              />
            </div>

            <button
              type="submit"
              :disabled="isLoading || !email || !adminPassword"
              class="btn-primary w-full py-3"
              data-testid="button-admin-submit"
            >
              {{ isLoading ? 'Logging in...' : 'Login as Admin' }}
              <Lock class="h-4 w-4" />
            </button>
          </form>
        </template>
      </div>

      <p class="text-center text-sm text-muted-foreground mt-6">
        New student? Simply enter your email above and we'll create an account for you.
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { BookOpen, TrendingUp, Award, Plus, LogOut } from 'lucide-vue-next'

definePageMeta({
  middleware: 'auth'
})

useSeoMeta({
  title: 'Dashboard - The Hifdh Group'
})

const api = useApi()
const { authState, logout, checkAuth } = useAuth()
const router = useRouter()

interface HifzStats {
  total_entries: number
  sabaq_count: number
  sabaq_para_count: number
  dohar_count: number
  total_mistakes: number
  streak_days: number
}

interface HifzEntry {
  id: string
  entry_type: string
  surah: string
  from_ayah: number
  to_ayah: number
  mistakes: number
  notes: string | null
  date: string
}

const { data: stats, refresh: refreshStats } = await useAsyncData<HifzStats>(
  'hifz-stats',
  () => api.get<HifzStats>('/hifz/stats')
)

const { data: entries, refresh: refreshEntries } = await useAsyncData<HifzEntry[]>(
  'hifz-entries',
  () => api.get<HifzEntry[]>('/hifz/entries?limit=10')
)

const showForm = ref(false)
const isSubmitting = ref(false)

const form = ref({
  entry_type: 'sabaq',
  surah: '',
  from_ayah: 1,
  to_ayah: 1,
  mistakes: 0,
  notes: ''
})

const entryTypes = [
  { value: 'sabaq', label: 'Sabaq (New Lesson)', color: 'bg-green-100 text-green-800' },
  { value: 'sabaq_para', label: 'Sabaq Para (Recent Review)', color: 'bg-blue-100 text-blue-800' },
  { value: 'dohar', label: 'Dohar (Old Revision)', color: 'bg-purple-100 text-purple-800' }
]

const surahs = [
  'Al-Fatiha', 'Al-Baqarah', 'Aal-E-Imran', 'An-Nisa', 'Al-Maida', 'Al-Anam',
  'Al-Araf', 'Al-Anfal', 'At-Tawbah', 'Yunus', 'Hud', 'Yusuf', 'Ar-Rad',
  'Ibrahim', 'Al-Hijr', 'An-Nahl', 'Al-Isra', 'Al-Kahf', 'Maryam', 'Ta-Ha'
]

const handleSubmit = async () => {
  if (!form.value.surah) return
  
  isSubmitting.value = true
  try {
    await api.post('/hifz/entries', form.value)
    showForm.value = false
    form.value = {
      entry_type: 'sabaq',
      surah: '',
      from_ayah: 1,
      to_ayah: 1,
      mistakes: 0,
      notes: ''
    }
    await Promise.all([refreshStats(), refreshEntries()])
  } catch (error) {
    console.error('Failed to add entry:', error)
  } finally {
    isSubmitting.value = false
  }
}

const handleLogout = async () => {
  await logout()
  router.push('/login')
}

const getEntryTypeStyle = (type: string) => {
  return entryTypes.find(t => t.value === type)?.color || 'bg-gray-100 text-gray-800'
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric'
  })
}

onMounted(() => {
  checkAuth()
})
</script>

<template>
  <div class="py-8">
    <div class="container-section">
      <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-8">
        <div>
          <h1 class="text-3xl font-bold text-primary-800">Dashboard</h1>
          <p class="text-muted-foreground">Welcome back, {{ authState.user?.name || 'Student' }}!</p>
        </div>
        <div class="flex gap-3">
          <NuxtLink to="/history" class="btn-outline" data-testid="button-view-history">
            View History
          </NuxtLink>
          <button @click="handleLogout" class="btn-ghost text-red-600" data-testid="button-logout">
            <LogOut class="h-4 w-4" />
            Logout
          </button>
        </div>
      </div>

      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Total Entries</p>
              <p class="text-3xl font-bold text-primary-800">{{ stats?.total_entries || 0 }}</p>
            </div>
            <BookOpen class="h-10 w-10 text-accent" />
          </div>
        </div>
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Current Streak</p>
              <p class="text-3xl font-bold text-primary-800">{{ stats?.streak_days || 0 }} days</p>
            </div>
            <TrendingUp class="h-10 w-10 text-green-500" />
          </div>
        </div>
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Sabaq (New)</p>
              <p class="text-3xl font-bold text-primary-800">{{ stats?.sabaq_count || 0 }}</p>
            </div>
            <Award class="h-10 w-10 text-blue-500" />
          </div>
        </div>
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Total Mistakes</p>
              <p class="text-3xl font-bold text-primary-800">{{ stats?.total_mistakes || 0 }}</p>
            </div>
            <div class="w-10 h-10 bg-red-100 rounded-full flex items-center justify-center">
              <span class="text-red-600 font-bold">!</span>
            </div>
          </div>
        </div>
      </div>

      <div class="card mb-8">
        <div class="flex justify-between items-center mb-6">
          <h2 class="text-xl font-bold text-primary-800">Record Today's Progress</h2>
          <button
            @click="showForm = !showForm"
            class="btn-primary"
            data-testid="button-add-entry"
          >
            <Plus class="h-4 w-4" />
            {{ showForm ? 'Cancel' : 'Add Entry' }}
          </button>
        </div>

        <form v-if="showForm" @submit.prevent="handleSubmit" class="space-y-4">
          <div class="grid sm:grid-cols-2 gap-4">
            <div>
              <label class="label mb-2 block">Entry Type</label>
              <select v-model="form.entry_type" class="input" data-testid="select-entry-type">
                <option v-for="type in entryTypes" :key="type.value" :value="type.value">
                  {{ type.label }}
                </option>
              </select>
            </div>
            <div>
              <label class="label mb-2 block">Surah</label>
              <select v-model="form.surah" required class="input" data-testid="select-surah">
                <option value="">Select surah</option>
                <option v-for="surah in surahs" :key="surah" :value="surah">
                  {{ surah }}
                </option>
              </select>
            </div>
          </div>

          <div class="grid grid-cols-3 gap-4">
            <div>
              <label class="label mb-2 block">From Ayah</label>
              <input
                v-model.number="form.from_ayah"
                type="number"
                min="1"
                class="input"
                data-testid="input-from-ayah"
              />
            </div>
            <div>
              <label class="label mb-2 block">To Ayah</label>
              <input
                v-model.number="form.to_ayah"
                type="number"
                min="1"
                class="input"
                data-testid="input-to-ayah"
              />
            </div>
            <div>
              <label class="label mb-2 block">Mistakes</label>
              <input
                v-model.number="form.mistakes"
                type="number"
                min="0"
                class="input"
                data-testid="input-mistakes"
              />
            </div>
          </div>

          <div>
            <label class="label mb-2 block">Notes (optional)</label>
            <textarea
              v-model="form.notes"
              rows="2"
              class="input resize-none"
              placeholder="Any notes about today's session..."
              data-testid="textarea-notes"
            />
          </div>

          <button
            type="submit"
            :disabled="isSubmitting || !form.surah"
            class="btn-accent"
            data-testid="button-submit-entry"
          >
            {{ isSubmitting ? 'Saving...' : 'Save Entry' }}
          </button>
        </form>
      </div>

      <div class="card">
        <h2 class="text-xl font-bold text-primary-800 mb-6">Recent Entries</h2>
        
        <div v-if="!entries?.length" class="text-center py-8 text-muted-foreground">
          No entries yet. Start recording your progress!
        </div>

        <div v-else class="space-y-4">
          <div
            v-for="entry in entries"
            :key="entry.id"
            class="flex flex-col sm:flex-row sm:items-center justify-between p-4 bg-muted rounded-lg gap-3"
          >
            <div class="flex items-center gap-4">
              <span :class="['px-2 py-1 rounded text-xs font-medium', getEntryTypeStyle(entry.entry_type)]">
                {{ entry.entry_type.replace('_', ' ') }}
              </span>
              <div>
                <p class="font-medium text-primary-800">{{ entry.surah }}</p>
                <p class="text-sm text-muted-foreground">
                  Ayahs {{ entry.from_ayah }} - {{ entry.to_ayah }}
                </p>
              </div>
            </div>
            <div class="flex items-center gap-4 text-sm">
              <span v-if="entry.mistakes > 0" class="text-red-600">
                {{ entry.mistakes }} mistake{{ entry.mistakes > 1 ? 's' : '' }}
              </span>
              <span class="text-muted-foreground">{{ formatDate(entry.date) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

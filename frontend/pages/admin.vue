<script setup lang="ts">
import { Users, BookOpen, TrendingUp, LogOut, ChevronDown, ChevronUp, Trash2 } from 'lucide-vue-next'

definePageMeta({
  middleware: 'admin'
})

useSeoMeta({
  title: 'Admin Panel - The Hifdh Group'
})

const api = useApi()
const { logout } = useAuth()
const router = useRouter()

interface UserWithStats {
  id: string
  email: string
  name: string
  is_admin: boolean
  created_at: string
  total_entries: number
  last_entry_date: string | null
}

interface DashboardData {
  total_users: number
  total_entries: number
  active_today: number
  users: UserWithStats[]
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

interface UserDetail {
  user: UserWithStats
  entries: HifzEntry[]
  stats: {
    total_entries: number
    sabaq_count: number
    sabaq_para_count: number
    dohar_count: number
    total_mistakes: number
    streak_days: number
  }
}

const { data: dashboard, refresh } = await useAsyncData<DashboardData>(
  'admin-dashboard',
  () => api.get<DashboardData>('/admin/dashboard')
)

const expandedUser = ref<string | null>(null)
const userDetails = ref<Record<string, UserDetail>>({})
const loadingUser = ref<string | null>(null)

const toggleUser = async (userId: string) => {
  if (expandedUser.value === userId) {
    expandedUser.value = null
    return
  }
  
  expandedUser.value = userId
  
  if (!userDetails.value[userId]) {
    loadingUser.value = userId
    try {
      const detail = await api.get<UserDetail>(`/admin/users/${userId}`)
      userDetails.value[userId] = detail
    } catch (error) {
      console.error('Failed to load user details:', error)
    } finally {
      loadingUser.value = null
    }
  }
}

const deleteUser = async (userId: string) => {
  if (!confirm('Are you sure you want to delete this user? This action cannot be undone.')) {
    return
  }
  
  try {
    await api.delete(`/admin/users/${userId}`)
    await refresh()
  } catch (error) {
    console.error('Failed to delete user:', error)
  }
}

const handleLogout = async () => {
  await logout()
  router.push('/login')
}

const formatDate = (dateStr: string | null) => {
  if (!dateStr) return 'Never'
  return new Date(dateStr).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric'
  })
}

const entryTypeColors = {
  sabaq: 'bg-green-100 text-green-800',
  sabaq_para: 'bg-blue-100 text-blue-800',
  dohar: 'bg-purple-100 text-purple-800'
}
</script>

<template>
  <div class="py-8">
    <div class="container-section">
      <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-8">
        <div>
          <h1 class="text-3xl font-bold text-primary-800">Admin Panel</h1>
          <p class="text-muted-foreground">Monitor and manage all users</p>
        </div>
        <button @click="handleLogout" class="btn-ghost text-red-600" data-testid="button-admin-logout">
          <LogOut class="h-4 w-4" />
          Logout
        </button>
      </div>

      <div class="grid sm:grid-cols-3 gap-6 mb-8">
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Total Users</p>
              <p class="text-3xl font-bold text-primary-800">{{ dashboard?.total_users || 0 }}</p>
            </div>
            <Users class="h-10 w-10 text-accent" />
          </div>
        </div>
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Total Entries</p>
              <p class="text-3xl font-bold text-primary-800">{{ dashboard?.total_entries || 0 }}</p>
            </div>
            <BookOpen class="h-10 w-10 text-blue-500" />
          </div>
        </div>
        <div class="card">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-muted-foreground">Active Today</p>
              <p class="text-3xl font-bold text-primary-800">{{ dashboard?.active_today || 0 }}</p>
            </div>
            <TrendingUp class="h-10 w-10 text-green-500" />
          </div>
        </div>
      </div>

      <div class="card">
        <h2 class="text-xl font-bold text-primary-800 mb-6">All Users</h2>

        <div v-if="!dashboard?.users?.length" class="text-center py-8 text-muted-foreground">
          No users registered yet.
        </div>

        <div v-else class="space-y-4">
          <div
            v-for="user in dashboard.users"
            :key="user.id"
            class="border rounded-lg overflow-hidden"
          >
            <div
              class="flex flex-col sm:flex-row sm:items-center justify-between p-4 cursor-pointer hover:bg-muted/50 gap-3"
              @click="toggleUser(user.id)"
            >
              <div class="flex items-center gap-4">
                <div class="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center">
                  <span class="text-primary-600 font-semibold">
                    {{ user.name.charAt(0).toUpperCase() }}
                  </span>
                </div>
                <div>
                  <p class="font-medium text-primary-800">{{ user.name }}</p>
                  <p class="text-sm text-muted-foreground">{{ user.email }}</p>
                </div>
              </div>
              
              <div class="flex items-center gap-4">
                <div class="text-sm text-right">
                  <p><strong>{{ user.total_entries }}</strong> entries</p>
                  <p class="text-muted-foreground">Last: {{ formatDate(user.last_entry_date) }}</p>
                </div>
                <button
                  @click.stop="deleteUser(user.id)"
                  class="btn-ghost text-red-600 p-2"
                  data-testid="button-delete-user"
                >
                  <Trash2 class="h-4 w-4" />
                </button>
                <component
                  :is="expandedUser === user.id ? ChevronUp : ChevronDown"
                  class="h-5 w-5 text-muted-foreground"
                />
              </div>
            </div>

            <div v-if="expandedUser === user.id" class="border-t bg-muted/30 p-4">
              <div v-if="loadingUser === user.id" class="text-center py-4">
                <div class="animate-spin w-6 h-6 border-2 border-primary border-t-transparent rounded-full mx-auto" />
              </div>

              <template v-else-if="userDetails[user.id]">
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-4">
                  <div class="bg-white p-3 rounded-lg text-center">
                    <p class="text-2xl font-bold text-primary-800">{{ userDetails[user.id].stats.sabaq_count }}</p>
                    <p class="text-xs text-muted-foreground">Sabaq</p>
                  </div>
                  <div class="bg-white p-3 rounded-lg text-center">
                    <p class="text-2xl font-bold text-primary-800">{{ userDetails[user.id].stats.sabaq_para_count }}</p>
                    <p class="text-xs text-muted-foreground">Sabaq Para</p>
                  </div>
                  <div class="bg-white p-3 rounded-lg text-center">
                    <p class="text-2xl font-bold text-primary-800">{{ userDetails[user.id].stats.dohar_count }}</p>
                    <p class="text-xs text-muted-foreground">Dohar</p>
                  </div>
                  <div class="bg-white p-3 rounded-lg text-center">
                    <p class="text-2xl font-bold text-red-600">{{ userDetails[user.id].stats.total_mistakes }}</p>
                    <p class="text-xs text-muted-foreground">Mistakes</p>
                  </div>
                </div>

                <h4 class="font-medium text-primary-800 mb-2">Recent Entries</h4>
                <div v-if="!userDetails[user.id].entries.length" class="text-sm text-muted-foreground">
                  No entries recorded.
                </div>
                <div v-else class="space-y-2 max-h-60 overflow-y-auto">
                  <div
                    v-for="entry in userDetails[user.id].entries.slice(0, 10)"
                    :key="entry.id"
                    class="flex items-center justify-between bg-white p-3 rounded-lg text-sm"
                  >
                    <div class="flex items-center gap-3">
                      <span 
                        :class="[
                          'px-2 py-0.5 rounded text-xs',
                          entryTypeColors[entry.entry_type as keyof typeof entryTypeColors]
                        ]"
                      >
                        {{ entry.entry_type.replace('_', ' ') }}
                      </span>
                      <span class="font-medium">{{ entry.surah }}</span>
                      <span class="text-muted-foreground">{{ entry.from_ayah }}-{{ entry.to_ayah }}</span>
                    </div>
                    <div class="flex items-center gap-3">
                      <span v-if="entry.mistakes > 0" class="text-red-600">{{ entry.mistakes }} mistakes</span>
                      <span class="text-muted-foreground">{{ formatDate(entry.date) }}</span>
                    </div>
                  </div>
                </div>
              </template>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

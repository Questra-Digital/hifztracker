<script setup lang="ts">
import { ArrowLeft, Calendar, BookOpen, AlertCircle } from 'lucide-vue-next'

definePageMeta({
  middleware: 'auth'
})

useSeoMeta({
  title: 'History - The Hifdh Group'
})

const api = useApi()

interface HifzEntry {
  id: string
  entry_type: string
  surah: string
  from_ayah: number
  to_ayah: number
  mistakes: number
  notes: string | null
  date: string
  created_at: string
}

const { data: entries, pending } = await useAsyncData<HifzEntry[]>(
  'hifz-history',
  () => api.get<HifzEntry[]>('/hifz/entries?limit=100')
)

const entryTypes = {
  sabaq: { label: 'Sabaq', color: 'bg-green-100 text-green-800 border-green-200' },
  sabaq_para: { label: 'Sabaq Para', color: 'bg-blue-100 text-blue-800 border-blue-200' },
  dohar: { label: 'Dohar', color: 'bg-purple-100 text-purple-800 border-purple-200' }
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('en-US', {
    weekday: 'long',
    month: 'long',
    day: 'numeric',
    year: 'numeric'
  })
}

const groupedEntries = computed(() => {
  if (!entries.value) return {}
  
  const groups: Record<string, HifzEntry[]> = {}
  
  entries.value.forEach(entry => {
    const date = new Date(entry.date).toISOString().split('T')[0]
    if (!groups[date]) {
      groups[date] = []
    }
    groups[date].push(entry)
  })
  
  return groups
})

const sortedDates = computed(() => {
  return Object.keys(groupedEntries.value).sort((a, b) => 
    new Date(b).getTime() - new Date(a).getTime()
  )
})
</script>

<template>
  <div class="py-8">
    <div class="container-section">
      <div class="flex items-center gap-4 mb-8">
        <NuxtLink to="/dashboard" class="btn-ghost" data-testid="button-back-dashboard">
          <ArrowLeft class="h-4 w-4" />
          Back
        </NuxtLink>
        <div>
          <h1 class="text-3xl font-bold text-primary-800">History</h1>
          <p class="text-muted-foreground">View all your Hifz progress entries</p>
        </div>
      </div>

      <div v-if="pending" class="text-center py-12">
        <div class="animate-spin w-8 h-8 border-4 border-primary border-t-transparent rounded-full mx-auto mb-4" />
        <p class="text-muted-foreground">Loading entries...</p>
      </div>

      <div v-else-if="!entries?.length" class="text-center py-12">
        <BookOpen class="h-16 w-16 text-muted-foreground/50 mx-auto mb-4" />
        <h2 class="text-xl font-semibold text-primary-800 mb-2">No Entries Yet</h2>
        <p class="text-muted-foreground mb-4">Start recording your daily Hifz progress</p>
        <NuxtLink to="/dashboard" class="btn-primary">
          Go to Dashboard
        </NuxtLink>
      </div>

      <div v-else class="space-y-8">
        <div v-for="date in sortedDates" :key="date">
          <div class="flex items-center gap-2 mb-4">
            <Calendar class="h-5 w-5 text-accent" />
            <h2 class="text-lg font-semibold text-primary-800">
              {{ formatDate(date) }}
            </h2>
            <span class="text-sm text-muted-foreground">
              ({{ groupedEntries[date].length }} entries)
            </span>
          </div>

          <div class="space-y-3">
            <div
              v-for="entry in groupedEntries[date]"
              :key="entry.id"
              class="card"
            >
              <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-4">
                <div class="flex-1">
                  <div class="flex items-center gap-3 mb-2">
                    <span 
                      :class="[
                        'px-3 py-1 rounded-full text-xs font-medium border',
                        entryTypes[entry.entry_type as keyof typeof entryTypes]?.color || 'bg-gray-100'
                      ]"
                    >
                      {{ entryTypes[entry.entry_type as keyof typeof entryTypes]?.label || entry.entry_type }}
                    </span>
                    <h3 class="font-semibold text-primary-800">{{ entry.surah }}</h3>
                  </div>
                  
                  <div class="flex flex-wrap gap-4 text-sm">
                    <span class="text-muted-foreground">
                      <strong>Ayahs:</strong> {{ entry.from_ayah }} - {{ entry.to_ayah }}
                    </span>
                    <span 
                      :class="entry.mistakes > 0 ? 'text-red-600' : 'text-green-600'"
                    >
                      <strong>Mistakes:</strong> {{ entry.mistakes }}
                    </span>
                  </div>

                  <p v-if="entry.notes" class="mt-2 text-sm text-muted-foreground italic">
                    "{{ entry.notes }}"
                  </p>
                </div>

                <div v-if="entry.mistakes > 3" class="flex items-center gap-1 text-amber-600 text-sm">
                  <AlertCircle class="h-4 w-4" />
                  Needs review
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

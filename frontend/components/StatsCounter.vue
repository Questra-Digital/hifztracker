<script setup lang="ts">
import { Users, GraduationCap, Heart, Globe } from 'lucide-vue-next'

interface Stats {
  student_count: number
  teacher_count: number
  volunteer_count: number
  communities_served: number
}

const props = defineProps<{
  stats: Stats | null
}>()

const animatedStats = ref({
  students: 0,
  teachers: 0,
  volunteers: 0,
  communities: 0
})

const isVisible = ref(false)
const containerRef = ref<HTMLElement | null>(null)

const animateCount = (target: number, key: keyof typeof animatedStats.value, duration = 2000) => {
  const start = 0
  const startTime = performance.now()
  
  const animate = (currentTime: number) => {
    const elapsed = currentTime - startTime
    const progress = Math.min(elapsed / duration, 1)
    const easeOutQuart = 1 - Math.pow(1 - progress, 4)
    
    animatedStats.value[key] = Math.floor(start + (target - start) * easeOutQuart)
    
    if (progress < 1) {
      requestAnimationFrame(animate)
    }
  }
  
  requestAnimationFrame(animate)
}

const startAnimation = () => {
  if (!props.stats || isVisible.value) return
  isVisible.value = true
  
  animateCount(props.stats.student_count, 'students')
  animateCount(props.stats.teacher_count, 'teachers')
  animateCount(props.stats.volunteer_count, 'volunteers')
  animateCount(props.stats.communities_served, 'communities')
}

onMounted(() => {
  const observer = new IntersectionObserver(
    (entries) => {
      if (entries[0].isIntersecting) {
        startAnimation()
        observer.disconnect()
      }
    },
    { threshold: 0.3 }
  )
  
  if (containerRef.value) {
    observer.observe(containerRef.value)
  }
})

watch(() => props.stats, () => {
  if (props.stats && isVisible.value) {
    animatedStats.value = {
      students: props.stats.student_count,
      teachers: props.stats.teacher_count,
      volunteers: props.stats.volunteer_count,
      communities: props.stats.communities_served
    }
  }
})

const statItems = computed(() => [
  { key: 'students', icon: GraduationCap, label: 'Students Enrolled', color: 'text-accent' },
  { key: 'teachers', icon: Users, label: 'Qualified Teachers', color: 'text-primary' },
  { key: 'volunteers', icon: Heart, label: 'Active Volunteers', color: 'text-accent' },
  { key: 'communities', icon: Globe, label: 'Communities Served', color: 'text-primary' }
])
</script>

<template>
  <div ref="containerRef" class="grid grid-cols-2 lg:grid-cols-4 gap-6 md:gap-8">
    <div
      v-for="stat in statItems"
      :key="stat.key"
      class="text-center p-6 bg-white/50 backdrop-blur rounded-xl"
      :data-testid="`stat-${stat.key}`"
    >
      <component :is="stat.icon" :class="['h-10 w-10 mx-auto mb-3', stat.color]" />
      <div class="text-4xl md:text-5xl font-bold text-primary-800 mb-2">
        {{ animatedStats[stat.key as keyof typeof animatedStats].toLocaleString() }}
      </div>
      <div class="text-sm text-muted-foreground uppercase tracking-wide">
        {{ stat.label }}
      </div>
    </div>
  </div>
</template>

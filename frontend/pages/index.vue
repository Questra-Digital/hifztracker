<script setup lang="ts">
import { BookOpen, Users, Award, Heart, ArrowRight } from 'lucide-vue-next'

const api = useApi()

interface Stats {
  id: string
  student_count: number
  teacher_count: number
  volunteer_count: number
  communities_served: number
}

const { data: stats, pending } = await useAsyncData<Stats>('stats', () =>
  api.get<Stats>('/stats')
)

const programs = [
  {
    icon: BookOpen,
    title: 'Hifz Program',
    description: 'Comprehensive Quran memorization program with certified teachers guiding students through their journey.'
  },
  {
    icon: Users,
    title: 'Community Classes',
    description: 'Weekly classes for all ages focusing on Tajweed, Tafsir, and Islamic studies.'
  },
  {
    icon: Award,
    title: 'Youth Development',
    description: 'Leadership programs and mentorship to develop confident young Muslims.'
  }
]

const values = [
  { title: 'Excellence', description: 'Striving for the highest standards in Quranic education' },
  { title: 'Compassion', description: 'Creating supportive learning environments for all students' },
  { title: 'Community', description: 'Building strong bonds through shared learning experiences' },
  { title: 'Integrity', description: 'Upholding Islamic values in all our endeavors' }
]

useSeoMeta({
  title: 'The Hifdh Group - Empowering Communities Through Quranic Education',
  description: 'Join The Hifdh Group for comprehensive Quran memorization programs. We help students memorize the Holy Quran with certified teachers.'
})
</script>

<template>
  <div>
    <section class="relative min-h-[80vh] flex items-center bg-gradient-to-br from-primary-900 via-primary-800 to-primary-700">
      <div class="absolute inset-0 bg-[url('/pattern.svg')] opacity-10" />
      <div class="container-section py-20 relative z-10">
        <div class="max-w-3xl">
          <h1 class="text-4xl md:text-5xl lg:text-6xl font-bold text-white mb-6 leading-tight">
            Empowering Communities Through 
            <span class="text-accent">Quranic Education</span>
          </h1>
          <p class="text-xl text-primary-100 mb-8 leading-relaxed">
            Join our comprehensive Hifz programs and embark on a blessed journey 
            of memorizing the Holy Quran with certified teachers and a supportive community.
          </p>
          <div class="flex flex-wrap gap-4">
            <NuxtLink to="/login" class="btn-accent px-8 py-4 text-lg" data-testid="button-start-learning">
              Start Learning
              <ArrowRight class="h-5 w-5" />
            </NuxtLink>
            <NuxtLink to="/donate" class="btn px-8 py-4 text-lg border-2 border-white text-white hover:bg-white/10" data-testid="button-support-mission">
              Support Our Mission
              <Heart class="h-5 w-5" />
            </NuxtLink>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-gradient-to-b from-primary-50 to-white">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Our Impact</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            Together, we're making a difference in communities around the world.
          </p>
        </div>
        <StatsCounter :stats="stats" />
      </div>
    </section>

    <section class="py-16 md:py-24">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Our Programs</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            Discover our range of educational programs designed for all ages and skill levels.
          </p>
        </div>
        <div class="grid md:grid-cols-3 gap-8">
          <div
            v-for="(program, index) in programs"
            :key="index"
            class="card hover:-translate-y-1 transition-transform"
          >
            <component :is="program.icon" class="h-12 w-12 text-accent mb-4" />
            <h3 class="text-xl font-semibold text-primary-800 mb-2">{{ program.title }}</h3>
            <p class="text-muted-foreground">{{ program.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-muted">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Our Values</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            The principles that guide everything we do.
          </p>
        </div>
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div
            v-for="(value, index) in values"
            :key="index"
            class="bg-white p-6 rounded-xl text-center"
          >
            <h3 class="text-lg font-semibold text-primary-800 mb-2">{{ value.title }}</h3>
            <p class="text-sm text-muted-foreground">{{ value.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-gradient-to-r from-accent to-accent-600 text-white">
      <div class="container-section text-center">
        <h2 class="text-3xl md:text-4xl font-bold mb-4">Support Our Mission</h2>
        <p class="text-xl text-white/90 mb-8 max-w-2xl mx-auto">
          Your generous donations help us provide quality Quranic education to students 
          who may not otherwise have access.
        </p>
        <NuxtLink 
          to="/donate" 
          class="btn bg-white text-accent hover:bg-white/90 px-8 py-4 text-lg"
          data-testid="button-donate-cta"
        >
          <Heart class="h-5 w-5" />
          Donate Now
        </NuxtLink>
      </div>
    </section>
  </div>
</template>

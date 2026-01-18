<script setup lang="ts">
import { Target, Heart, Users, BookOpen, Star } from 'lucide-vue-next'

useSeoMeta({
  title: 'About Us - The Hifdh Group',
  description: 'Learn about The Hifdh Group\'s mission, history, and the team dedicated to providing quality Quranic education.'
})

const timeline = [
  { year: '2015', title: 'Foundation', description: 'The Hifdh Group was established with a vision to make Quranic education accessible to all.' },
  { year: '2017', title: 'First Center', description: 'Opened our first learning center, welcoming 50 students.' },
  { year: '2019', title: 'Expansion', description: 'Expanded to 5 locations and launched online programs.' },
  { year: '2022', title: 'Global Reach', description: 'Now serving students across 25 communities worldwide.' },
  { year: '2024', title: 'Digital Platform', description: 'Launched our student tracking platform for personalized learning.' }
]

const values = [
  { icon: Target, title: 'Mission-Driven', description: 'Every decision is guided by our commitment to spreading Quranic knowledge.' },
  { icon: Heart, title: 'Student-Centered', description: 'We put our students first, creating supportive and nurturing environments.' },
  { icon: Users, title: 'Community-Focused', description: 'Building strong communities through shared learning experiences.' },
  { icon: BookOpen, title: 'Excellence', description: 'Maintaining the highest standards in teaching methodology.' }
]

const team = [
  { name: 'Sheikh Ahmad Hassan', role: 'Director', bio: 'Over 20 years of experience in Quranic education.' },
  { name: 'Ustadha Fatima Ali', role: 'Head of Curriculum', bio: 'Specializing in Tajweed and memorization techniques.' },
  { name: 'Br. Omar Abdullah', role: 'Operations Manager', bio: 'Ensuring smooth operations across all centers.' },
  { name: 'Sr. Aisha Rahman', role: 'Student Affairs', bio: 'Dedicated to student success and well-being.' }
]
</script>

<template>
  <div>
    <section class="relative py-20 md:py-32 bg-gradient-to-br from-primary-900 to-primary-700">
      <div class="absolute inset-0 bg-[url('/pattern.svg')] opacity-10" />
      <div class="container-section relative z-10">
        <div class="max-w-3xl">
          <h1 class="text-4xl md:text-5xl font-bold text-white mb-6">About The Hifdh Group</h1>
          <p class="text-xl text-primary-100 leading-relaxed">
            We are dedicated to providing quality Quranic education and fostering a love 
            for the Holy Quran in the hearts of our students.
          </p>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24">
      <div class="container-section">
        <div class="grid lg:grid-cols-2 gap-12 items-center">
          <div>
            <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-6">Our Mission</h2>
            <p class="text-lg text-muted-foreground mb-6 leading-relaxed">
              The Hifdh Group is committed to making Quranic education accessible, engaging, 
              and transformative. We believe that every Muslim deserves the opportunity to 
              connect with the Holy Quran.
            </p>
            <p class="text-lg text-muted-foreground leading-relaxed">
              Through our comprehensive programs, certified teachers, and innovative 
              learning methods, we help students of all ages embark on their journey 
              of Quran memorization and understanding.
            </p>
          </div>
          <div class="bg-primary-50 rounded-2xl p-8">
            <div class="flex items-center gap-4 mb-4">
              <Star class="h-8 w-8 text-accent" />
              <h3 class="text-2xl font-bold text-primary-800">Our Vision</h3>
            </div>
            <p class="text-muted-foreground leading-relaxed">
              To be a global leader in Quranic education, nurturing a generation of 
              Huffaz who not only memorize but live by the teachings of the Holy Quran.
            </p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-muted">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Our Journey</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            From humble beginnings to a global community of learners.
          </p>
        </div>
        <div class="max-w-3xl mx-auto">
          <div class="relative">
            <div class="absolute left-4 md:left-1/2 top-0 bottom-0 w-0.5 bg-primary-200" />
            <div
              v-for="(item, index) in timeline"
              :key="index"
              :class="[
                'relative mb-8 md:mb-12',
                index % 2 === 0 ? 'md:pr-1/2 md:text-right' : 'md:pl-1/2 md:ml-auto'
              ]"
            >
              <div
                :class="[
                  'ml-12 md:ml-0 bg-white p-6 rounded-xl shadow-sm',
                  index % 2 === 0 ? 'md:mr-8' : 'md:ml-8'
                ]"
              >
                <div class="text-accent font-bold text-lg mb-1">{{ item.year }}</div>
                <h3 class="text-xl font-semibold text-primary-800 mb-2">{{ item.title }}</h3>
                <p class="text-muted-foreground">{{ item.description }}</p>
              </div>
              <div class="absolute left-2 md:left-1/2 top-6 w-5 h-5 bg-accent rounded-full border-4 border-white transform md:-translate-x-1/2" />
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Our Values</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            The principles that guide our work and define who we are.
          </p>
        </div>
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div
            v-for="(value, index) in values"
            :key="index"
            class="card text-center"
          >
            <component :is="value.icon" class="h-12 w-12 text-accent mx-auto mb-4" />
            <h3 class="text-lg font-semibold text-primary-800 mb-2">{{ value.title }}</h3>
            <p class="text-sm text-muted-foreground">{{ value.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-muted">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Our Leadership</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            Meet the dedicated team behind The Hifdh Group.
          </p>
        </div>
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div
            v-for="(member, index) in team"
            :key="index"
            class="bg-white p-6 rounded-xl text-center"
          >
            <div class="w-20 h-20 bg-primary-100 rounded-full mx-auto mb-4 flex items-center justify-center">
              <span class="text-2xl font-bold text-primary-600">
                {{ member.name.split(' ').map(n => n[0]).join('') }}
              </span>
            </div>
            <h3 class="text-lg font-semibold text-primary-800">{{ member.name }}</h3>
            <p class="text-accent font-medium text-sm mb-2">{{ member.role }}</p>
            <p class="text-sm text-muted-foreground">{{ member.bio }}</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

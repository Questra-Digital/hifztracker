<script setup lang="ts">
import { Heart, Users, Clock, Award, ChevronDown, Check } from 'lucide-vue-next'

useSeoMeta({
  title: 'Volunteer - The Hifdh Group',
  description: 'Join The Hifdh Group as a volunteer. Make a difference in the lives of students learning the Holy Quran.'
})

const api = useApi()

const benefits = [
  { icon: Heart, title: 'Make an Impact', description: 'Directly contribute to student success and community growth.' },
  { icon: Users, title: 'Join a Community', description: 'Connect with like-minded individuals passionate about education.' },
  { icon: Clock, title: 'Flexible Schedule', description: 'Volunteer on your own time with various commitment levels.' },
  { icon: Award, title: 'Grow Skills', description: 'Develop leadership and teaching abilities in a supportive environment.' }
]

const roles = [
  { title: 'Teaching Assistant', description: 'Support teachers in classrooms and help students with memorization.' },
  { title: 'Event Coordinator', description: 'Help organize community events, fundraisers, and ceremonies.' },
  { title: 'Administrative Support', description: 'Assist with office tasks, communications, and record keeping.' },
  { title: 'Mentorship', description: 'Guide and support students on their Hifz journey.' }
]

const faqs = [
  { question: 'Do I need teaching experience?', answer: 'No prior teaching experience is required. We provide training for all volunteers.' },
  { question: 'How much time commitment is expected?', answer: 'We have flexible options from 2 hours per week to more involved roles.' },
  { question: 'Can I volunteer remotely?', answer: 'Yes, we have remote volunteer opportunities for certain roles.' },
  { question: 'Is there an age requirement?', answer: 'Volunteers must be 16 or older. Those under 18 need parental consent.' }
]

const form = ref({
  name: '',
  email: '',
  phone: '',
  interest: '',
  experience: '',
  availability: '',
  message: ''
})

const isSubmitting = ref(false)
const isSubmitted = ref(false)
const openFaq = ref<number | null>(null)

const interestOptions = [
  'Teaching Assistant',
  'Event Coordinator',
  'Administrative Support',
  'Mentorship',
  'Other'
]

const availabilityOptions = [
  'Weekday Mornings',
  'Weekday Evenings',
  'Weekends',
  'Flexible'
]

const handleSubmit = async () => {
  if (!form.value.name || !form.value.email || !form.value.interest) return
  
  isSubmitting.value = true
  try {
    await api.post('/volunteer-applications', form.value)
    isSubmitted.value = true
  } catch (error) {
    console.error('Failed to submit application:', error)
  } finally {
    isSubmitting.value = false
  }
}
</script>

<template>
  <div>
    <section class="relative py-20 md:py-32 bg-gradient-to-br from-primary-900 to-primary-700">
      <div class="absolute inset-0 bg-[url('/pattern.svg')] opacity-10" />
      <div class="container-section relative z-10">
        <div class="max-w-3xl">
          <h1 class="text-4xl md:text-5xl font-bold text-white mb-6">Volunteer With Us</h1>
          <p class="text-xl text-primary-100 leading-relaxed">
            Join our team of dedicated volunteers and make a lasting impact on the lives 
            of students learning the Holy Quran.
          </p>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Why Volunteer?</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            Discover the rewards of giving back to your community.
          </p>
        </div>
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div
            v-for="(benefit, index) in benefits"
            :key="index"
            class="card text-center"
          >
            <component :is="benefit.icon" class="h-12 w-12 text-accent mx-auto mb-4" />
            <h3 class="text-lg font-semibold text-primary-800 mb-2">{{ benefit.title }}</h3>
            <p class="text-sm text-muted-foreground">{{ benefit.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-muted">
      <div class="container-section">
        <div class="text-center mb-12">
          <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Volunteer Roles</h2>
          <p class="text-muted-foreground max-w-2xl mx-auto">
            Find the perfect opportunity that matches your skills and interests.
          </p>
        </div>
        <div class="grid md:grid-cols-2 gap-6 max-w-4xl mx-auto">
          <div
            v-for="(role, index) in roles"
            :key="index"
            class="bg-white p-6 rounded-xl"
          >
            <h3 class="text-lg font-semibold text-primary-800 mb-2">{{ role.title }}</h3>
            <p class="text-muted-foreground">{{ role.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24">
      <div class="container-section">
        <div class="max-w-2xl mx-auto">
          <div class="text-center mb-8">
            <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">Apply to Volunteer</h2>
            <p class="text-muted-foreground">
              Fill out the form below and we'll get in touch with you.
            </p>
          </div>

          <div v-if="isSubmitted" class="card text-center py-12">
            <div class="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <Check class="h-8 w-8 text-green-600" />
            </div>
            <h3 class="text-2xl font-bold text-primary-800 mb-2">Application Submitted!</h3>
            <p class="text-muted-foreground">
              Thank you for your interest in volunteering. We'll review your application and contact you soon.
            </p>
          </div>

          <form v-else class="card" @submit.prevent="handleSubmit">
            <div class="space-y-6">
              <div class="grid sm:grid-cols-2 gap-4">
                <div>
                  <label class="label mb-2 block">Full Name *</label>
                  <input
                    v-model="form.name"
                    type="text"
                    required
                    class="input"
                    placeholder="Your name"
                    data-testid="input-volunteer-name"
                  />
                </div>
                <div>
                  <label class="label mb-2 block">Email *</label>
                  <input
                    v-model="form.email"
                    type="email"
                    required
                    class="input"
                    placeholder="your@email.com"
                    data-testid="input-volunteer-email"
                  />
                </div>
              </div>

              <div class="grid sm:grid-cols-2 gap-4">
                <div>
                  <label class="label mb-2 block">Phone</label>
                  <input
                    v-model="form.phone"
                    type="tel"
                    class="input"
                    placeholder="(123) 456-7890"
                    data-testid="input-volunteer-phone"
                  />
                </div>
                <div>
                  <label class="label mb-2 block">Area of Interest *</label>
                  <select
                    v-model="form.interest"
                    required
                    class="input"
                    data-testid="select-volunteer-interest"
                  >
                    <option value="">Select an area</option>
                    <option v-for="option in interestOptions" :key="option" :value="option">
                      {{ option }}
                    </option>
                  </select>
                </div>
              </div>

              <div>
                <label class="label mb-2 block">Availability</label>
                <select v-model="form.availability" class="input" data-testid="select-volunteer-availability">
                  <option value="">Select availability</option>
                  <option v-for="option in availabilityOptions" :key="option" :value="option">
                    {{ option }}
                  </option>
                </select>
              </div>

              <div>
                <label class="label mb-2 block">Relevant Experience</label>
                <textarea
                  v-model="form.experience"
                  rows="3"
                  class="input resize-none"
                  placeholder="Tell us about any relevant experience..."
                  data-testid="textarea-volunteer-experience"
                />
              </div>

              <div>
                <label class="label mb-2 block">Additional Message</label>
                <textarea
                  v-model="form.message"
                  rows="3"
                  class="input resize-none"
                  placeholder="Anything else you'd like to share..."
                  data-testid="textarea-volunteer-message"
                />
              </div>

              <button
                type="submit"
                :disabled="isSubmitting"
                class="btn-primary w-full py-3"
                data-testid="button-volunteer-submit"
              >
                {{ isSubmitting ? 'Submitting...' : 'Submit Application' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24 bg-muted">
      <div class="container-section">
        <div class="max-w-2xl mx-auto">
          <div class="text-center mb-8">
            <h2 class="text-3xl md:text-4xl font-bold text-primary-800 mb-4">FAQ</h2>
            <p class="text-muted-foreground">
              Common questions about volunteering with us.
            </p>
          </div>

          <div class="space-y-4">
            <div
              v-for="(faq, index) in faqs"
              :key="index"
              class="bg-white rounded-xl overflow-hidden"
            >
              <button
                class="w-full p-4 flex justify-between items-center text-left"
                @click="openFaq = openFaq === index ? null : index"
              >
                <span class="font-medium text-primary-800">{{ faq.question }}</span>
                <ChevronDown
                  :class="['h-5 w-5 transition-transform', openFaq === index && 'rotate-180']"
                />
              </button>
              <div
                v-show="openFaq === index"
                class="px-4 pb-4 text-muted-foreground"
              >
                {{ faq.answer }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

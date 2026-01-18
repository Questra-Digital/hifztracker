<script setup lang="ts">
import { Heart, BookOpen, Users, GraduationCap, Check, Shield } from 'lucide-vue-next'

useSeoMeta({
  title: 'Donate - The Hifdh Group',
  description: 'Support The Hifdh Group\'s mission to provide quality Quranic education. Your donation makes a difference.'
})

const suggestedAmounts = [25, 50, 100, 250, 500, 1000]
const selectedAmount = ref<number | null>(100)
const customAmount = ref('')
const isRecurring = ref(false)
const isSubmitting = ref(false)
const isSubmitted = ref(false)

const displayAmount = computed(() => {
  return selectedAmount.value || (customAmount.value ? parseInt(customAmount.value) : 0)
})

const selectAmount = (amount: number) => {
  selectedAmount.value = amount
  customAmount.value = ''
}

const handleCustomAmount = () => {
  selectedAmount.value = null
}

const handleSubmit = async () => {
  if (displayAmount.value <= 0) return
  
  isSubmitting.value = true
  await new Promise(resolve => setTimeout(resolve, 1500))
  isSubmitting.value = false
  isSubmitted.value = true
}

const impactItems = [
  { icon: BookOpen, amount: 25, description: 'Provides learning materials for one student' },
  { icon: Users, amount: 100, description: 'Sponsors a teacher training session' },
  { icon: GraduationCap, amount: 250, description: 'Covers one month of student education' },
  { icon: Heart, amount: 500, description: 'Supports a scholarship for a year' }
]
</script>

<template>
  <div>
    <section class="relative py-20 md:py-32 bg-gradient-to-br from-primary-900 to-primary-700">
      <div class="absolute inset-0 bg-[url('/pattern.svg')] opacity-10" />
      <div class="container-section relative z-10">
        <div class="max-w-3xl">
          <h1 class="text-4xl md:text-5xl font-bold text-white mb-6">Support Our Mission</h1>
          <p class="text-xl text-primary-100 leading-relaxed">
            Your generous donation helps us provide quality Quranic education to students 
            who need it most. Every contribution makes a difference.
          </p>
        </div>
      </div>
    </section>

    <section class="py-16 md:py-24">
      <div class="container-section">
        <div class="grid lg:grid-cols-5 gap-12">
          <div class="lg:col-span-3">
            <div v-if="isSubmitted" class="card text-center py-12">
              <div class="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <Check class="h-8 w-8 text-green-600" />
              </div>
              <h2 class="text-2xl font-bold text-primary-800 mb-2">Thank You!</h2>
              <p class="text-muted-foreground mb-6">
                Your donation of ${{ displayAmount }} has been received. May Allah reward you for your generosity.
              </p>
              <button @click="isSubmitted = false" class="btn-primary">
                Make Another Donation
              </button>
            </div>

            <div v-else class="card">
              <h2 class="text-2xl font-bold text-primary-800 mb-6">Make a Donation</h2>
              
              <div class="mb-6">
                <label class="label mb-3 block">Select Amount</label>
                <div class="grid grid-cols-3 gap-3">
                  <button
                    v-for="amount in suggestedAmounts"
                    :key="amount"
                    :class="[
                      'btn py-3',
                      selectedAmount === amount 
                        ? 'bg-primary text-white' 
                        : 'btn-outline'
                    ]"
                    @click="selectAmount(amount)"
                    :data-testid="`button-amount-${amount}`"
                  >
                    ${{ amount }}
                  </button>
                </div>
              </div>

              <div class="mb-6">
                <label class="label mb-2 block">Or Enter Custom Amount</label>
                <div class="relative">
                  <span class="absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground">$</span>
                  <input
                    v-model="customAmount"
                    type="number"
                    min="1"
                    placeholder="Enter amount"
                    class="input pl-8"
                    @focus="handleCustomAmount"
                    data-testid="input-custom-amount"
                  />
                </div>
              </div>

              <div class="mb-6">
                <label class="flex items-center gap-3 cursor-pointer">
                  <input
                    v-model="isRecurring"
                    type="checkbox"
                    class="w-5 h-5 rounded border-input text-primary focus:ring-primary"
                    data-testid="checkbox-recurring"
                  />
                  <span class="text-sm">Make this a monthly recurring donation</span>
                </label>
              </div>

              <div class="border-t pt-6">
                <div class="flex justify-between items-center mb-4">
                  <span class="text-lg font-medium">Total</span>
                  <span class="text-2xl font-bold text-primary-800">
                    ${{ displayAmount }}
                    <span v-if="isRecurring" class="text-sm font-normal text-muted-foreground">/month</span>
                  </span>
                </div>
                
                <button
                  :disabled="displayAmount <= 0 || isSubmitting"
                  :class="[
                    'btn-accent w-full py-4 text-lg',
                    (displayAmount <= 0 || isSubmitting) && 'opacity-50 cursor-not-allowed'
                  ]"
                  @click="handleSubmit"
                  data-testid="button-donate-submit"
                >
                  <template v-if="isSubmitting">Processing...</template>
                  <template v-else>
                    <Heart class="h-5 w-5" />
                    Donate Now
                  </template>
                </button>
              </div>

              <div class="mt-6 flex items-center justify-center gap-2 text-sm text-muted-foreground">
                <Shield class="h-4 w-4" />
                <span>Secure donation powered by trusted payment processing</span>
              </div>
            </div>
          </div>

          <div class="lg:col-span-2">
            <div class="card mb-6">
              <h3 class="text-xl font-bold text-primary-800 mb-4">Your Impact</h3>
              <ul class="space-y-4">
                <li
                  v-for="(item, index) in impactItems"
                  :key="index"
                  class="flex gap-3"
                >
                  <component :is="item.icon" class="h-5 w-5 text-accent flex-shrink-0 mt-0.5" />
                  <div>
                    <span class="font-medium text-primary-800">${{ item.amount }}</span>
                    <span class="text-muted-foreground"> - {{ item.description }}</span>
                  </div>
                </li>
              </ul>
            </div>

            <div class="card bg-primary-50">
              <h3 class="text-xl font-bold text-primary-800 mb-4">Why Donate?</h3>
              <ul class="space-y-3">
                <li class="flex gap-2 text-sm">
                  <Check class="h-4 w-4 text-accent flex-shrink-0 mt-0.5" />
                  <span>100% of donations go directly to programs</span>
                </li>
                <li class="flex gap-2 text-sm">
                  <Check class="h-4 w-4 text-accent flex-shrink-0 mt-0.5" />
                  <span>Tax-deductible contributions</span>
                </li>
                <li class="flex gap-2 text-sm">
                  <Check class="h-4 w-4 text-accent flex-shrink-0 mt-0.5" />
                  <span>Regular updates on impact</span>
                </li>
                <li class="flex gap-2 text-sm">
                  <Check class="h-4 w-4 text-accent flex-shrink-0 mt-0.5" />
                  <span>Join a community of supporters</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

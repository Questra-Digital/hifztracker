<script setup lang="ts">
import { Mail, Phone, MapPin, Facebook, Twitter, Instagram, Youtube } from 'lucide-vue-next'
</script>

<template>
  <footer class="bg-primary-800 text-white">
    <div class="container-section py-12">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
        <div>
          <div class="flex items-center gap-3 mb-4">
            <img src="/logo.png" alt="Logo" class="h-10 w-10" />
            <span class="font-semibold text-lg">The Hifdh Group</span>
          </div>
          <p class="text-primary-200 text-sm leading-relaxed">
            Empowering communities through Quranic education. We provide comprehensive 
            Hifz programs to help students memorize and understand the Holy Quran.
          </p>
        </div>

        <div>
          <h3 class="font-semibold text-lg mb-4">Quick Links</h3>
          <ul class="space-y-2">
            <li><NuxtLink to="/" class="text-primary-200 hover:text-white transition-colors">Home</NuxtLink></li>
            <li><NuxtLink to="/about" class="text-primary-200 hover:text-white transition-colors">About Us</NuxtLink></li>
            <li><NuxtLink to="/volunteers" class="text-primary-200 hover:text-white transition-colors">Volunteers</NuxtLink></li>
            <li><NuxtLink to="/donate" class="text-primary-200 hover:text-white transition-colors">Donate</NuxtLink></li>
          </ul>
        </div>

        <div>
          <h3 class="font-semibold text-lg mb-4">Contact Us</h3>
          <ul class="space-y-3">
            <li class="flex items-center gap-2 text-primary-200">
              <Mail class="h-4 w-4" />
              <span>info@thehifdhgroup.org</span>
            </li>
            <li class="flex items-center gap-2 text-primary-200">
              <Phone class="h-4 w-4" />
              <span>+1 (555) 123-4567</span>
            </li>
            <li class="flex items-start gap-2 text-primary-200">
              <MapPin class="h-4 w-4 mt-1" />
              <span>123 Islamic Center Drive<br />City, State 12345</span>
            </li>
          </ul>
        </div>

        <div>
          <h3 class="font-semibold text-lg mb-4">Follow Us</h3>
          <div class="flex gap-3">
            <a href="#" class="p-2 bg-primary-700 rounded-lg hover:bg-primary-600 transition-colors" aria-label="Facebook">
              <Facebook class="h-5 w-5" />
            </a>
            <a href="#" class="p-2 bg-primary-700 rounded-lg hover:bg-primary-600 transition-colors" aria-label="Twitter">
              <Twitter class="h-5 w-5" />
            </a>
            <a href="#" class="p-2 bg-primary-700 rounded-lg hover:bg-primary-600 transition-colors" aria-label="Instagram">
              <Instagram class="h-5 w-5" />
            </a>
            <a href="#" class="p-2 bg-primary-700 rounded-lg hover:bg-primary-600 transition-colors" aria-label="YouTube">
              <Youtube class="h-5 w-5" />
            </a>
          </div>
          <p class="text-primary-200 text-sm mt-4">
            Stay connected with our latest updates and programs.
          </p>
        </div>
      </div>

      <div class="mt-8 pt-8 border-t border-primary-700">
        <div class="flex flex-col md:flex-row justify-between items-center gap-4">
          <p class="text-primary-200 text-sm">
            &copy; {{ new Date().getFullYear() }} The Hifdh Group. All rights reserved.
          </p>
          <div class="flex gap-6 text-sm">
            <a href="#" class="text-primary-200 hover:text-white transition-colors">Privacy Policy</a>
            <a href="#" class="text-primary-200 hover:text-white transition-colors">Terms of Service</a>
          </div>
        </div>
      </div>
    </div>
  </footer>
</template>

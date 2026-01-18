<script setup lang="ts">
import { Menu, Heart, LogIn, LayoutDashboard, Shield, X } from 'lucide-vue-next'

const { authState, checkAuth } = useAuth()
const route = useRoute()
const isMenuOpen = ref(false)

const navLinks = [
  { href: '/', label: 'Home' },
  { href: '/about', label: 'About Us' },
  { href: '/volunteers', label: 'Volunteers' }
]

onMounted(() => {
  checkAuth()
})

const closeMenu = () => {
  isMenuOpen.value = false
}
</script>

<template>
  <header class="sticky top-0 z-50 w-full border-b bg-white/95 backdrop-blur supports-[backdrop-filter]:bg-white/60">
    <div class="container-section">
      <div class="flex h-16 items-center justify-between gap-4">
        <NuxtLink to="/" class="flex items-center gap-3" data-testid="link-home">
          <img
            src="/logo.png"
            alt="The Hifdh Group Logo"
            class="h-10 w-10 object-contain"
            data-testid="img-logo"
          />
          <span class="font-semibold text-lg hidden sm:block text-primary-800" data-testid="text-brand-name">
            The Hifdh Group
          </span>
        </NuxtLink>

        <nav class="hidden md:flex items-center gap-1">
          <NuxtLink
            v-for="link in navLinks"
            :key="link.href"
            :to="link.href"
            :class="[
              'btn-ghost',
              route.path === link.href ? 'bg-muted' : ''
            ]"
            :data-testid="`link-nav-${link.label.toLowerCase().replace(' ', '-')}`"
          >
            {{ link.label }}
          </NuxtLink>
        </nav>

        <div class="flex items-center gap-2">
          <template v-if="authState.isAuthenticated">
            <NuxtLink
              v-if="authState.isAdmin"
              to="/admin"
              class="btn-outline hidden sm:inline-flex"
              data-testid="button-admin-panel"
            >
              <Shield class="h-4 w-4" />
              <span>Admin</span>
            </NuxtLink>
            <NuxtLink
              v-else
              to="/dashboard"
              class="btn-outline hidden sm:inline-flex"
              data-testid="button-dashboard"
            >
              <LayoutDashboard class="h-4 w-4" />
              <span>Dashboard</span>
            </NuxtLink>
          </template>
          <NuxtLink
            v-else
            to="/login"
            class="btn-outline hidden sm:inline-flex"
            data-testid="button-login"
          >
            <LogIn class="h-4 w-4" />
            <span>Login</span>
          </NuxtLink>

          <NuxtLink
            to="/donate"
            class="btn-primary hidden sm:inline-flex"
            data-testid="button-donate-header"
          >
            <Heart class="h-4 w-4" />
            <span>Donate</span>
          </NuxtLink>

          <button
            class="btn-ghost md:hidden"
            @click="isMenuOpen = !isMenuOpen"
            data-testid="button-mobile-menu"
          >
            <Menu class="h-5 w-5" />
            <span class="sr-only">Toggle menu</span>
          </button>
        </div>
      </div>
    </div>

    <Teleport to="body">
      <div
        v-if="isMenuOpen"
        class="fixed inset-0 z-50 md:hidden"
      >
        <div class="fixed inset-0 bg-black/50" @click="closeMenu" />
        <div class="fixed right-0 top-0 h-full w-[280px] bg-white p-6 shadow-xl">
          <div class="flex justify-between items-center mb-6">
            <span class="font-semibold text-lg">Menu</span>
            <button @click="closeMenu" class="btn-ghost">
              <X class="h-5 w-5" />
            </button>
          </div>
          
          <nav class="flex flex-col gap-2">
            <NuxtLink
              v-for="link in navLinks"
              :key="link.href"
              :to="link.href"
              :class="[
                'btn-ghost justify-start',
                route.path === link.href ? 'bg-muted' : ''
              ]"
              @click="closeMenu"
            >
              {{ link.label }}
            </NuxtLink>
            
            <template v-if="authState.isAuthenticated">
              <NuxtLink
                v-if="authState.isAdmin"
                to="/admin"
                class="btn-outline justify-start mt-2"
                @click="closeMenu"
              >
                <Shield class="h-4 w-4" />
                Admin Panel
              </NuxtLink>
              <NuxtLink
                v-else
                to="/dashboard"
                class="btn-outline justify-start mt-2"
                @click="closeMenu"
              >
                <LayoutDashboard class="h-4 w-4" />
                Dashboard
              </NuxtLink>
            </template>
            <NuxtLink
              v-else
              to="/login"
              class="btn-outline justify-start mt-2"
              @click="closeMenu"
            >
              <LogIn class="h-4 w-4" />
              Login
            </NuxtLink>

            <NuxtLink
              to="/donate"
              class="btn-primary justify-start mt-2"
              @click="closeMenu"
            >
              <Heart class="h-4 w-4" />
              Donate
            </NuxtLink>
          </nav>
        </div>
      </div>
    </Teleport>
  </header>
</template>

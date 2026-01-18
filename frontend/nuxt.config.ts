export default defineNuxtConfig({
  compatibilityDate: '2024-11-01',
  devtools: { enabled: false },
  
  ssr: false,
  
  modules: [
    '@nuxtjs/tailwindcss',
    '@pinia/nuxt'
  ],
  
  css: ['~/assets/css/main.css'],
  
  app: {
    head: {
      title: 'The Hifdh Group',
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { name: 'description', content: 'Empowering Communities Through Quranic Education' }
      ],
      link: [
        { rel: 'icon', type: 'image/png', href: '/logo.png' },
        { 
          rel: 'stylesheet', 
          href: 'https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Noto+Naskh+Arabic:wght@400;500;600;700&display=swap' 
        }
      ]
    }
  },
  
  runtimeConfig: {
    public: {
      apiBase: ''
    }
  },
  
  nitro: {
    preset: 'node-server',
    serveStatic: true,
  },

  experimental: {
    payloadExtraction: false
  }
})

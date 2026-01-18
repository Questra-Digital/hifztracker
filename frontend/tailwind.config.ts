import type { Config } from 'tailwindcss'

export default {
  content: [
    './app/**/*.{vue,js,ts}',
    './components/**/*.{vue,js,ts}',
    './layouts/**/*.vue',
    './pages/**/*.vue',
    './composables/**/*.{js,ts}',
    './plugins/**/*.{js,ts}',
    './app.vue',
    './error.vue'
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#1e3a5f',
          50: '#f0f5fa',
          100: '#dce8f3',
          200: '#bdd4e9',
          300: '#8fb7d9',
          400: '#5a93c5',
          500: '#3a74b0',
          600: '#2d5b94',
          700: '#274a78',
          800: '#1e3a5f',
          900: '#1a3352',
          950: '#112236'
        },
        accent: {
          DEFAULT: '#d4a017',
          50: '#fefaec',
          100: '#fbf1c9',
          200: '#f7e18e',
          300: '#f3cc53',
          400: '#efb82b',
          500: '#d4a017',
          600: '#b47a10',
          700: '#965810',
          800: '#7b4514',
          900: '#663916',
          950: '#3b1d08'
        },
        background: '#f8fafc',
        foreground: '#0f172a',
        card: '#ffffff',
        'card-foreground': '#0f172a',
        muted: '#f1f5f9',
        'muted-foreground': '#64748b',
        border: '#e2e8f0',
        input: '#e2e8f0',
        ring: '#1e3a5f'
      },
      fontFamily: {
        sans: ['Poppins', 'sans-serif'],
        arabic: ['Noto Naskh Arabic', 'serif']
      },
      borderRadius: {
        DEFAULT: '0.5rem'
      }
    }
  },
  plugins: []
} satisfies Config

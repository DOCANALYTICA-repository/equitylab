/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: [
    './app/templates/**/*.html',
    './app/static/js/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        // Dark mode palette
        'dark': {
          'page': '#0f172a',      // Darkest - page background
          'surface': '#1e293b',   // Cards, sections
          'elevated': '#334155',  // Elevated surfaces
          'border': '#475569',    // Borders
          'hover': '#334155',     // Hover states
        },
        // Text colors for dark mode
        'text': {
          'primary': '#f1f5f9',   // Main text (white/light)
          'secondary': '#cbd5e1', // Secondary text
          'muted': '#94a3b8',     // Muted/helper text
          'inverse': '#0f172a',   // For light backgrounds
        },
        // Semantic colors
        'accent': {
          'fundamental': '#3b82f6',
          'technical': '#06b6d4',
          'context': '#f59e0b',
          'judgment': '#8b5cf6',
          'industry': '#10b981',
        },
        // Status colors
        'status': {
          'success': '#10b981',
          'success-bg': '#064e3b',
          'danger': '#ef4444',
          'danger-bg': '#7f1d1d',
          'warning': '#f59e0b',
          'warning-bg': '#78350f',
          'info': '#3b82f6',
          'info-bg': '#1e3a8a',
        },
      },
      spacing: {
        '18': '4.5rem',
        '88': '22rem',
        '112': '28rem',
        '128': '32rem',
      },
      fontSize: {
        '2xs': '0.625rem',
      },
      borderRadius: {
        'xl': '1rem',
        '2xl': '1.5rem',
      },
      boxShadow: {
        'dark-sm': '0 1px 2px 0 rgba(0, 0, 0, 0.3)',
        'dark-md': '0 4px 6px -1px rgba(0, 0, 0, 0.3)',
        'dark-lg': '0 10px 15px -3px rgba(0, 0, 0, 0.3)',
        'dark-xl': '0 20px 25px -5px rgba(0, 0, 0, 0.4)',
      },
      animation: {
        'shimmer': 'shimmer 1.5s ease-in-out infinite',
      },
      keyframes: {
        shimmer: {
          '0%': { backgroundPosition: '200% 0' },
          '100%': { backgroundPosition: '-200% 0' },
        },
      },
    },
  },
  plugins: [],
}

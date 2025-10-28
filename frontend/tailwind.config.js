/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: [
    './src/**/*.{js,jsx,ts,tsx,vue}',
    '../templates/**/*.html',
    '../core/templates/**/*.html',
    '../core/**/*.{js,jsx,ts,tsx,py}',
    '../config/**/*.{js,jsx,ts,tsx,py}',
  ],
  theme: {
    extend: {},
  },
}

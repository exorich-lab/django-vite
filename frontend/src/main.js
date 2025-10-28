// Import HTMX
import 'htmx.org'

// Import Alpine.js
import Alpine from 'alpinejs'

// Import our CSS
import './styles/input.css'

const THEME_STORAGE_KEY = 'django-vite-theme'
const root = document.documentElement

const readStorage = (key) => {
    try {
        return localStorage.getItem(key)
    } catch (error) {
        console.warn('Unable to read theme from storage', error)
        return null
    }
}

const writeStorage = (key, value) => {
    try {
        localStorage.setItem(key, value)
    } catch (error) {
        console.warn('Unable to persist theme to storage', error)
    }
}

const getPreferredTheme = () => {
    const storedTheme = readStorage(THEME_STORAGE_KEY)
    if (storedTheme === 'dark' || storedTheme === 'light') {
        return storedTheme
    }
    if (typeof window !== 'undefined' && typeof window.matchMedia === 'function') {
        return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
    }
    return 'light'
}

const applyTheme = (value) => {
    const theme = value === 'dark' ? 'dark' : 'light'
    root.classList.toggle('dark', theme === 'dark')
    root.setAttribute('data-theme', theme === 'dark' ? 'dark' : 'light')
    if (document.body) {
        document.body.dataset.theme = theme
    }
    return theme
}

const syncThemeToggle = (button, theme) => {
    if (!button) {
        return
    }
    button.classList.toggle('swap-active', theme === 'dark')
    button.setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme')
}

let currentTheme = applyTheme(getPreferredTheme())

let schemeQuery = null
if (typeof window !== 'undefined' && typeof window.matchMedia === 'function') {
    schemeQuery = window.matchMedia('(prefers-color-scheme: dark)')
}

const handleSchemeChange = (event) => {
    const newTheme = event.matches ? 'dark' : 'light'
    currentTheme = applyTheme(newTheme)
    const toggle = document.getElementById('theme-toggle')
    syncThemeToggle(toggle, currentTheme)
    writeStorage(THEME_STORAGE_KEY, currentTheme)
}

if (schemeQuery) {
    if (typeof schemeQuery.addEventListener === 'function') {
        schemeQuery.addEventListener('change', handleSchemeChange)
    } else if (typeof schemeQuery.addListener === 'function') {
        schemeQuery.addListener(handleSchemeChange)
    }
}

// Initialize Alpine.js
window.Alpine = Alpine
Alpine.start()

// HTMX configuration
if (typeof htmx !== 'undefined') {
    htmx.config.globalViewTransitions = true
}

// Custom JavaScript for demo purposes
document.addEventListener('DOMContentLoaded', () => {
    console.log('Django Vite Starter loaded successfully!')
    
    const themeToggle = document.getElementById('theme-toggle')
    document.body.dataset.theme = currentTheme
    root.setAttribute('data-theme', currentTheme)
    syncThemeToggle(themeToggle, currentTheme)

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            currentTheme = applyTheme(currentTheme === 'dark' ? 'light' : 'dark')
            writeStorage(THEME_STORAGE_KEY, currentTheme)
            syncThemeToggle(themeToggle, currentTheme)
        })
    }
})

// Export for potential use in other modules
export { Alpine }

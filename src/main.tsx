import { createRoot, hydrateRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'

const root = document.getElementById('root')!

// In production the homepage HTML is already in the page (rendered at build time by
// scripts/prerender.mjs), so React attaches to it instead of rebuilding every element.
// In development the container is empty and the app renders from scratch.
if (root.firstElementChild) {
  hydrateRoot(root, <App />)
} else {
  createRoot(root).render(<App />)
}

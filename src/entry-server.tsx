// Build-time entry: renders the homepage to static HTML so crawlers and
// non-JS readers get the full content (see scripts/prerender.mjs).
import { renderToString } from 'react-dom/server';
import App from './App';
import { faqs } from './sections/HomeGuide';

export function render(): string {
  return renderToString(<App />);
}

// The homepage FAQs, so the build can publish them as FAQPage structured data too.
export function homeFaqs(): { q: string; a: string }[] {
  return faqs;
}

// Build-time entry: renders the homepage to static HTML so crawlers and
// non-JS readers get the full content (see scripts/prerender.mjs).
import { renderToString } from 'react-dom/server';
import App from './App';

export function render(): string {
  return renderToString(<App />);
}

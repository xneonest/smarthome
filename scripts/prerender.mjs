// Injects the server-rendered homepage into dist/index.html after `vite build`.
// Runs as the last step of `npm run build`.
import { readFile, writeFile, rm } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const root = process.cwd();
const htmlPath = path.join(root, 'dist', 'index.html');
const MARKER = '<!--app-html-->';

const { render, homeFaqs } = await import(pathToFileURL(path.join(root, 'dist-ssr', 'entry-server.js')).href);
const appHtml = render();

let html = await readFile(htmlPath, 'utf8');
if (!html.includes(MARKER)) throw new Error(`prerender: ${MARKER} not found in dist/index.html`);
if (!appHtml.includes('<h1')) throw new Error('prerender: rendered homepage has no <h1>');
html = html.replace(MARKER, appHtml);

// FAQPage structured data, generated from the same list the page shows.
const faqLd = {
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  '@id': 'https://neonestx.com/#faq',
  mainEntity: homeFaqs().map((f) => ({
    '@type': 'Question',
    name: f.q,
    acceptedAnswer: { '@type': 'Answer', text: f.a },
  })),
};
html = html.replace(
  '</head>',
  `  <script type="application/ld+json">${JSON.stringify(faqLd).replace(/</g, '\\u003c')}</script>\n  </head>`,
);
await writeFile(htmlPath, html);
await rm(path.join(root, 'dist-ssr'), { recursive: true, force: true });

const words = appHtml.replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
console.log(`prerender: homepage HTML injected (${words} words, ${(appHtml.match(/<img /g) || []).length} images)`);

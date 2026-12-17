import { defineConfig } from 'astro/config';

// The site lives at its own domain, so pages sit at the top level.
// Redirects keep links to pages from the earlier version of the site working.
export default defineConfig({
  site: 'https://collinstover.com',
  redirects: {
    '/research': '/',
    '/holdings/air': '/research/air',
    '/holdings/ktos': '/research/ktos',
    '/holdings/caci': '/',
    '/holdings/kmi': '/',
    '/holdings/etn': '/',
    '/mandate': '/about',
  },
});

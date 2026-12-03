# VION — Digital Laboratory

Marketing site for VION, a sovereign health intelligence interface. Built with
Vite, React 19, TypeScript, and Tailwind CSS v4. Deployed on Vercel
(vion-global.com).

## Landing page (December 2026)

The live page is the static `index.html` at the repo root. It is generated, so do not edit it by hand.

- Master source: `preview/v6.src.html`
- Generate: `python3 tools/make_index.py` (writes `index.html` with the title, search metadata and asset paths)
- Images, favicons, `robots.txt`, `sitemap.xml` and the share image live in `public/`
- `npm run build` then produces `dist/` for Vercel

The earlier React app (`App.tsx`, `components/`) is still in the repo but is no longer loaded by `index.html`.

## Prerequisites

- Node.js 20+

## Run locally

```bash
npm install
npm run dev      # starts the dev server on http://localhost:3000
```

## Other scripts

```bash
npm run build    # production build to dist/
npm run preview  # preview the production build locally
npm run lint     # eslint (zero-warning policy)
```

## Deployment

Production is hosted on Vercel and connected to the `vion-global.com` domain.
Vercel auto-detects the Vite framework preset: it runs `npm install` then
`npm run build` and serves `dist/`. No environment variables are required.

> Note: `node_modules/` and `dist/` are intentionally git-ignored. Never commit
> them — committed dependencies are platform-specific and will break the build
> on other machines (e.g. Linux CI / Vercel).

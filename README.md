# Simon Teague's portfolio

Source for [simonteague.xyz](https://simonteague.xyz), my personal portfolio covering projects, résumé, and contact links.

## Stack

The site is a static Astro build using TypeScript, CSS, and pnpm. Pushes to `main` deploy to GitHub Pages through `.github/workflows/pages.yml`, which runs `pnpm test` (an Astro build plus smoke checks in `tests/smoke.mjs`) on Node 24.

## Local development

Node 24 and pnpm are required.

```bash
pnpm install
pnpm dev
```

Other scripts from `package.json`:

| Command        | Purpose                                  |
| -------------- | ---------------------------------------- |
| `pnpm build`   | Build the static site to `dist/`         |
| `pnpm preview` | Preview the built site                   |
| `pnpm test`    | Build and run the smoke test             |
| `pnpm check`   | Run Astro checks and Prettier validation |
| `pnpm format`  | Format files with Prettier               |

## Editing content

- Project entries live in `src/data/projects.ts`. Each has a name, illustration mark, summary, description, and optional tools, source, or archive links.
- Page structure and copy are in `src/pages/index.astro` and the components in `src/components/`. Styles are in `src/styles/site.css`.
- The résumé PDF is `public/resume.pdf`. The build also copies it to `simon_teague_resume.pdf` for the legacy URL.
- Project marks are SVGs in `public/marks/`. The hero illustration source and reproduction steps are in `art/source/REPRODUCE.md`.
- Design notes and tokens are in `DESIGN.md` and `PRODUCT.md`.

## Deployment

The GitHub Actions workflow sets `PAGES_BASE_PATH` from the Pages output and uploads `dist/`. `astro.config.mjs` reads that variable as the site base path, so the build works both at the domain root and under a subpath.

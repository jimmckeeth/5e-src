# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Dev server (http://localhost:5050/index.html)
npm run serve:dev

# Tests
npm test                  # all: JS lint + unit + CSS + data
npm run test:js           # ESLint
npm run test:unit         # Jest unit tests
npm run test:css          # SCSS lint
npm run test:data         # data integrity tests (slow)
npm run test:json         # JSON validity
npm run test:tags         # tag validity

# Linting (auto-fix)
npm run lint              # lint JS + CSS + data
npm run lint:js           # ESLint --fix
npm run lint:css          # Prettier + stylelint --fix
npm run lint:data         # prettify JSON data files

# Code generation
npm run gen               # regenerate all generated files
npm run gen:search-index  # search index only
npm run gen:pages         # page files only

# Build
npm run build             # clean-jsons + gen + CSS + service worker (prod)
npm run build:css         # compile SCSS → CSS
npm run build:sw          # service worker (dev)
npm run build:sw:prod     # service worker (prod)

# Version bump
npm run version-bump -- patch   # or minor, major, or explicit version
```

## Architecture

5etools is a static web application—no backend, no build step required for development. Each HTML page (e.g., `bestiary.html`, `spells.html`) loads its own JS entry point from `js/`.

### Key directories

- **`js/`** — all frontend JavaScript. Each page has a corresponding `<page>.js` entry point. Shared utilities in `utils*.js` files.
  - `render.js` — central entry renderer; handles the `{@tag}` inline syntax used throughout data
  - `parser.js` — parses/converts D&D data structures to display values
  - `utils-dataloader.js` — loads and merges JSON data files (core + homebrew)
  - `utils-brew.js` / `js/utils-brew/` — homebrew loading, management, and merging
  - `utils-list.js`, `list2.js` — list/filter UI components
  - `filter/` — filter system used across all list pages
  - `utils-ui.js` / `js/utils-ui/` — shared UI utilities
  - `utils-config/` — user settings/config registry
- **`data/`** — all D&D content as JSON. Files map to content types (`spells-phb.json`, `bestiary/bestiary-mm.json`, etc.). `data/generated/` contains programmatically-built files (minified; do not hand-edit).
- **`scss/`** — SCSS source, compiled to `css/`. Uses BEM naming.
- **`node/`** — Node.js scripts for build, codegen, linting, and utilities. Not bundled.
- **`test/`** — data integrity tests, JSON validation, tag tests, and Jest unit tests in `test/jest/`.
- **`lib/`** — vendored third-party libraries (ace editor, localforage, elasticlunr, peerjs, etc.).
- **`homebrew/`** — local homebrew JSON files.

### Data format conventions

- JSON indented with **tabs**, one value per line (matching `JSON.stringify` default). Files in `data/generated/` are minified.
- Character replacements: `'` → `'`, `""`  → `"`, em dash → `\u2014`, en dash → `\u2013`, minus → `\u2212`.
- Dash conventions: hyphen for hyphenated words; `\u2013` for numeric ranges; `\u2014` for parenthetical dashes (no surrounding spaces); `\u2212` for unary minus (penalties).
- `{@tag content}` inline syntax is used throughout data for cross-references. Only tag intentional mechanical references, never casual usage or text within `quote` blocks.
- `_copy` entries inherit from another entity with modifications—only create when there are meaningful crunch differences or unique art.

### Code style

- **Tabs** for indentation (JS and JSON).
- **Double quotes** for JS strings.
- `const`/`let` only—no `var`.
- Prefer template literals.
- Trailing commas in multiline arrays/objects/params.
- No `console.*` calls in committed code.
- Avoid ALT-modified keyboard shortcuts (not available on macOS/Linux); use SHIFT- or CTRL-modified instead.
- jQuery usage is being phased out (ESLint warns via custom `vet-jquery` plugin).

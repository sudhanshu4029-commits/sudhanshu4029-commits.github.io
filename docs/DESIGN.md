# Design guide

The look is called **Ledger**: a finance-document feel (fact sheets, exhibits, guilloche security-print detail) with live motion so the site feels alive. It opens in **light mode by default** on a plain white background, with a dark mode behind the sun button. The choice is saved in `localStorage` under `theme`.

The owner rejected anything that looks "Claude-ish" (navy, cream with serif and rust) and asked for no yellowish or cream backgrounds. Keep the light background white.

## Palette (CSS variables in `src/style.css`)

| Token | Light (default) | Dark | Use |
|---|---|---|---|
| `--bg` | `#FFFFFF` | `#0F1210` | page |
| `--panel` | `#FFFFFF` | `#161A17` | cards, fact sheet, exhibits |
| `--rule` | `#E3E5E1` | `#2A302B` | hairlines |
| `--text` | `#121815` | `#ECE8DF` | body |
| `--muted` | `#5C635E` | `#A9AA9F` | secondary text |
| `--green` | `#1F6B4E` | `#3E9C74` | primary accent, positive values, buttons |
| `--brass` | `#9A7433` | `#C2A06A` | eyebrows, exhibit labels, highlights (use sparingly) |
| `--ox` | `#A3372F` | `#D9705F` | negative values, warnings, "lagged" bars |

## Type

- Headings: **Newsreader** (serif), weight 500.
- Body: **IBM Plex Sans**.
- Numbers, labels and eyebrows: **IBM Plex Mono**, with tabular figures.
- All three load from Google Fonts in the page head.

## Building blocks (`src/site_lib.py`)

| Block | Function | Notes |
|---|---|---|
| Fact sheet | `stats()` + meta in `project()` | 4 key figures, plus date, status and tools |
| Process flow | `flow(steps, label)` | numbered steps in one row; 2 columns on phones |
| Screenshot grid | `shots([(file, caption)], 1)` | numbered "Exhibit n" captions, click to open full size |
| Chart exhibit | `chartfig(svg, caption, legend)` | wraps any inline SVG chart |
| Charts | `robustness_svg`, `bars_svg`, `funnel_svg`, `dots_svg` | inline SVG drawn with CSS variables, so they follow the theme |
| KMCH explorer | `kmch_explorer()` + `KMCH_JS` | sliders and grid, shown as % versus base only |

Exhibit numbers are assigned in display order automatically (`@N@` placeholders).

## Motion (`src/motion.js`)

Each page sets `<body data-bg="…">` (chosen in `src/build.py`, `BG` map) and gets its own live canvas background:

| Page | `data-bg` | Idea |
|---|---|---|
| Home | `paths` | Monte Carlo price paths drawing themselves |
| KMCH | `ecg` | heart-monitor traces (a hospital) |
| Golden Thread | `thread` | one gold thread weaving through grey ones |
| 7 AM Desk | `stream` | a stream of filings, material ones glowing |
| Indian IT | `network` | nodes, links and data packets |
| Dabur | `leaves` | leaves drifting up (Ayurveda, FMCG) |
| F1 | `race` | speed streaks and passing cars |
| Disclosure, 404 | `guilloche` | a slowly breathing security-print rosette |

For a new project, add a new mode in `motion.js` (an `init.x` and a `draw.x` function) that matches its content, then map its slug in `BG`.

Readability rules (keep them): the canvas is masked to about 30% behind the centre reading column (`.bgcanvas` mask in `style.css`), and text has a soft halo in the background colour. Motion must never cover words.

Page motion: sections rise in on scroll (`.rv` / `.in`), numbers count up (fact sheet, proof strip and work list; labels containing "FY" or "year" are skipped), chart bars grow, cards light up under the cursor (`.spot`), and a ticker of results runs on the home page.

Everything stops for `prefers-reduced-motion` and pauses when the tab is hidden.

## Accessibility checklist

Skip link, visible focus (brass outline), a `title` and `desc` on every chart, alt text on every screenshot, slider `aria-valuetext`, contrast checked in both themes, and a 390 px phone layout with no sideways scroll.

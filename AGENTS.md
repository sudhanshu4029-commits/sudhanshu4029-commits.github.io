# Instructions for AI assistants and maintainers

This repository is Sudhanshu Singh's public portfolio site. Recruiters, interviewers and his resume PDFs link to it. Treat it as a published professional document.

## The goal of the site

Show a recruiter in a few seconds that he builds finance work **that can be checked**: valuation models, equity research and research systems where every number traces back to a source. Credibility comes first and the striking look second. Each project page shows the problem, the method, the real outputs (screenshots and charts), the results **and what failed**.

## Rules that must never be broken

1. **SEBI-safe content.** He is not a SEBI-registered research analyst or adviser. Never publish a rating (buy, sell, hold, accumulate and so on), a target price, an expected return, a per-share fair value presented as a target, or a live stock call. The KMCH explorer shows **only % change versus the base case**. Every equity page carries the disclosure. See [docs/CONTENT_RULES.md](docs/CONTENT_RULES.md).
2. **Private systems stay private.** The 7 AM Desk and The Golden Thread are shown only as case studies with dated or redacted outputs. Never publish their code, data files, API keys, live briefs, subscriber data, holdings, capital or stock picks.
3. **URLs are permanent.** `/kmch/`, `/golden-thread/`, `/7am-desk/`, `/f1/`, `/indian-it/`, `/dabur/` are printed as links inside his resume PDFs. Never rename or remove them. New projects get new slugs.
4. **No resumes or role-specific pages on the site.**
5. **Projects are listed newest first.**
6. **Accuracy over polish.** Every figure must come from the project's own files. If a number is not verified, leave it out. Keep the "what failed" sections honest.
7. **The owner reviews before anything goes live.** Build, preview and show him every changed page. Push to `main` only after he says so.
8. Do not put his private details (beyond the email, phone and LinkedIn already on the site) into the repo, commit messages or requests to outside services.

## Workflow

1. Read `README.md`, then the doc for your task (`docs/ADD_A_PROJECT.md` for new work).
2. Edit `src/build.py` (content), `src/site_lib.py` (blocks and charts), `src/style.css` or `src/motion.js`. Never hand-edit generated HTML.
3. Run `python3 src/build.py`, then preview with `python3 -m http.server`.
4. Check: light and dark themes, a 390 px wide phone, reduced motion, no text hidden by motion, every image loads, and the disclosure is present.
5. Show the owner a preview. After his OK, commit with a clear message and push to `main`.
6. Update `docs/PROJECTS.md` and `docs/HISTORY.md` in the same commit.

## Style of writing on the site

Plain, specific British/Indian English. Short sentences. Numbers with units and dates ("as of 18 Dec 2026"). No hype words, no emoji. Name the method and the evidence. Admit limits.

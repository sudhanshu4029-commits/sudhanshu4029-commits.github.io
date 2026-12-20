# Adding or updating a project

## Add a new project

1. **Gather the material**: the final model or report, 4–10 screenshots, and the key verified figures. Redact anything the rules forbid ([CONTENT_RULES.md](CONTENT_RULES.md)): ratings, targets, expected returns, private data.
2. **Add the images** to `img/`, named `<slug>-<what>.png` (for example `acme-dcf.png`). Use PNG or JPG at a width of about 1400 px or less.
3. **Add a `pages.append(project(...))` block** in `src/build.py`. Projects are listed newest first, so put the block **above** the current newest one. Copy an existing block as a template. The arguments are:

```python
pages.append(project(
    "slug",                       # URL: /slug/  (permanent once published)
    "Title", "Kicker · subject · method",
    "One-sentence summary used on the home page and as the page description.",
    "Mon YYYY", "Status line (dated)", private_system_bool,
    ["Tool", "Tool"],
    [("figure", "what it is"), ...4 items],      # fact sheet
    dict(
        home_stat=("figure", "label for the home page list"),
        problem="<p>…</p>",
        approach=ul([...]),
        how=flow([("Step", "detail"), ...], "aria label"),
        explore=...,              # optional interactive block
        results=ul([...]),        # can start with chartfig(...) exhibits
        shots=shots([("slug-x.png", "caption"), ...], 1),
        failed=ul([...]),         # keep it honest
        skills=chips([...]),
        disclaimer=True,          # False only for non-investment projects (for example F1)
        scripts="",               # optional page-specific <script>
    )))
```

4. **Pick its motion**: add `"slug": "mode"` to the `BG` map near the end of `src/build.py`. Use an existing mode or write a new one in `src/motion.js` that fits the subject (see [DESIGN.md](DESIGN.md)).
5. **Update the home page** if needed: the proof strip, the ticker (`_T` list) and the "Six projects" count in `src/build.py`.
6. **Build and check**: run `python3 src/build.py`, preview locally, and check both themes, a phone width and every exhibit.
7. **Owner review**, then commit and push. Update [PROJECTS.md](PROJECTS.md) and [HISTORY.md](HISTORY.md) in the same commit.
8. **Resume links (optional)**: if the new project should be linked from the resume PDFs, extend `PROJ` in `tools/add_resume_links.py` and rerun it on the resume folder. Never change existing links.

## Update an existing project

Edit its block in `src/build.py`, rebuild, review and push. Keep the slug. When figures change, update the date in the status line.

## Update the Golden Thread robustness chart

Regenerate `data/gt_robustness.json` from the new robustness grid CSV in the private repository. Use the same bins (−5% to 52.5%, 2.5% wide), recompute median, p10 and the share beating the Nifty 500, then rebuild. Keep the p10 wording accurate.

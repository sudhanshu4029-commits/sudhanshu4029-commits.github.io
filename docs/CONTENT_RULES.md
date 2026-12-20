# Content rules

## 1. Investment content (SEBI)

The owner holds NISM Series XV but is **not** registered with SEBI as a research analyst or investment adviser. The site is educational.

| Allowed | Not allowed |
|---|---|
| Method, model structure, assumptions, drivers | Ratings: buy, sell, hold, accumulate, reduce, strong buy |
| Historical financials and ratios from filings | Target prices, upside or downside to a target, expected returns |
| DCF outputs as **% change versus the base case** (KMCH explorer) | A per-share fair value framed as what the stock "should" trade at |
| Reverse DCF ("the price already assumes ~18% growth a year") | Statements like "undervalued, buy before…" |
| Backtest results clearly labelled as research after modelled costs and tax | Live signals, current holdings, the owner's capital or returns |
| Dated, redacted sample outputs of private systems | Live briefs, current stock names from the systems, family or subscriber picks |

Every equity or investing project page keeps `disclaimer=True` (the default in `project()`), which adds the flag under the title and the Disclosure section. The site-wide `/disclaimer/` page must stay.

Screenshots that show a rating, target or return must be cropped or blacked out **before** they go into `img/`.

## 2. Privacy

- No code, data files, API keys or configuration from the private repositories.
- No subscriber or family names, email lists or personal holdings.
- Nothing confidential from employers (for example Polymath Advisors, where he is an Investment Banking Analyst). The CV line naming the role is fine.
- The KMCH page uses the general portfolio version of the research only. The research was also adapted for a specific external submission: never name that organisation or use that version.
- The KMCH Excel model is available **on request only** (mailto button). Do not upload it.

## 3. Accuracy

- Every number on the site must be traceable to the project's own files. When files disagree, use the model or pitch figure and note the conflict in `docs/PROJECTS.md`.
- Golden Thread robustness: the 10th-percentile run (13.2%) is **below** the Nifty 500 (15.8%), within the tolerance set before the test. Never write that p10 beat the index.
- Date every market-dependent figure ("prices as of 18 Dec 2026").
- Keep each project's "What failed" section. It is a deliberate signal of honesty.

## 4. Things that are fine to show

Email, phone and LinkedIn (already on the site), the CV summary, credentials (CFA Level I passed, NISM XV), the course and school.

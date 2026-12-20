"""Builds the portfolio site into the repository root.

Run from anywhere:  python3 src/build.py
Content (all six projects, home page, disclosure) lives in this file.
Helpers, page shell and charts live in src/site_lib.py. Read docs/ADD_A_PROJECT.md before editing."""
import os as _os
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "site_lib.py")).read())

pages = []
rsvg, rn, rmed, rp10, rbeat = robustness_svg()

pages.append(project(
    "kmch", "Kovai Medical Center & Hospital (KMCH)", "Equity research · hospitals · five-year view",
    "Independent equity research on a Coimbatore hospital group: a two-stage screen down to one company, a read of the full FY26 annual report, a driver-based three-statement model, scenarios, DCF and a governance check.",
    "Dec 2026", "Completed 18 Dec 2026 · prices as of that date", False,
    ["Excel", "Three-statement model", "DCF and reverse DCF", "Scenario analysis", "Screener", "Python cross-check"],
    [("15", "companies through a two-stage screen"), ("144", "pages of the FY26 annual report read"),
     ("1,293", "model formulas, zero errors"), ("3", "scenarios: bear, base and bull")],
    dict(
        problem="<p>Find one Indian listed company (market cap ₹2,000–10,000 crore) worth owning for five years, chosen the way a governance-first value investor would: quality and governance first, price second. Then test the idea hard enough to know what would prove it wrong.</p>",
        approach=ul([
            "<b>Screen, then reject.</b> The first idea, RailTel, passed the numbers but failed the deep dive (one independent director, 175 receivable days, negative half-year operating cash flow). Its failures became filters in a stricter second screen: ROCE, cash conversion, debtor days, pledging and a \"why now\" test.",
            "<b>Read the annual report in order.</b> MD&amp;A, then segments, cash flow, related parties, contingent liabilities and the auditor's report, checking management's story against the numbers at each step.",
            "<b>Model the drivers.</b> Inpatient revenue = operating beds × 365 × occupancy × revenue per occupied bed-day. The model reproduces reported revenue and profit for FY22–FY26 before it forecasts FY27–FY31.",
            "<b>Value it three ways.</b> Bear, base and bull scenarios that change occupancy, pricing and the exit multiple; a DCF with a hospital-sector beta; and a reverse DCF to see what the market price already assumes.",
            "<b>Check governance and risks.</b> Board, promoter stake, related-party purchases, pay and succession, and disclosure, each marked pass or watch, plus the three risks that would prove the thesis wrong."]),
        how=flow([("Screen", "15 companies, then 9 with a 'why now'"), ("Pick and reject", "RailTel out, KMCH in"),
                  ("Annual report", "FY26 read in full, plus filings"), ("KPI build", "beds × occupancy × price"),
                  ("Integrated model", "P&L, balance sheet, cash flow FY22–FY31"), ("Valuation", "scenarios, DCF, reverse DCF"),
                  ("Governance and risks", "pass / watch, what proves me wrong")], "How the KMCH research was built"),
        explore=kmch_explorer() + '<p class="small">Why a % and not a price: this page is a study of method, so it shows how sensitive the value is to two assumptions, never a target.</p>',
        scripts=KMCH_JS,
        home_stat=("~18%", "growth a year the price already assumes (reverse DCF)"),
        results=ul([
            "<b>The business:</b> about 2,035 beds and its own medical college. FY26 revenue ₹1,586 crore (inpatient 67%, outpatient 26%, education 7%), EBITDA margin 28%, pre-tax ROCE 22.4%, operating cash flow 1.5× profit and almost no net debt.",
            "<b>Where growth came from:</b> over FY23–FY26 inpatient revenue rose 56% while operating beds fell 4%. Price and mix added 42% and occupancy rose from 55% to 63%. The next leg needs new beds.",
            "<b>Against peers:</b> at the time, KMCH traded at 28.9× trailing earnings against 45–76× for listed hospitals, with the highest EBITDA margin and the second-highest ROCE in the group.",
            "<b>Valuation:</b> a DCF with a 12.2% WACC and a 14× exit EV/EBITDA gave ₹7,620 a share against a ₹7,246 price; a strict perpetuity DCF gave ₹4,309. The reverse DCF showed the price already needs about 18% cash-flow growth a year, close to the base model's 17.7% EPS growth. My conclusion: a quality business at a fair price, not deep value.",
            "<b>Governance:</b> two passes (board and audit; promoter stake with no pledging) and three watch items (related-party purchases at about 6% of revenue, succession, and no earnings calls)."]),
        shots=shots([("kmch-screen.png", "The core screen on Screener: 15 companies passed the quality and balance-sheet filters (16 Dec 2026)."),
                     ("kmch-screen-whynow.png", "The same screen with both 'why now' filters added: 9 companies left for the deep dives."),
                     ("kmch-kpis.png", "The five KPIs that drive the hospital, with a check that beds × occupancy × price reproduces reported inpatient revenue."),
                     ("kmch-peers.png", "Peer comparison with six listed hospitals: valuation, returns, margins and operating KPIs."),
                     ("kmch-model-inputs.png", "Excel model, Inputs & Scenarios sheet: one cell switches the whole model between base, bull and bear. Blue is an input, black a formula, grey an actual."),
                     ("kmch-model-integrated.png", "Excel model, integrated sheet: the revenue build from beds, occupancy and price, then the P&L, balance sheet and cash flow for FY22A–FY31E. The balance-sheet check reads OK in every year."),
                     ("kmch-model-ratios.png", "Excel model, ratio analysis: growth, margins, returns, working capital and leverage, plus the FY27 forecast tested against H1 FY27 actuals."),
                     ("kmch-model-dcf.png", "Excel model, DCF sheet: CAPM cost of equity with a hospital-sector beta, free cash flow to the firm, perpetuity and exit-multiple methods, and sensitivity tables."),
                     ("kmch-scenarios.png", "Scenario drivers: occupancy, pricing and exit multiple change; beds and capex stay the same in every case."),
                     ("kmch-governance.png", "The governance check, marked pass or watch from the FY26 annual report and H1 FY27 filings."),
                     ("kmch-checks.png", "Model checks and the assumption audit: every base-case input tested against evidence.")], 1)
              + '<p class="request"><a class="btn" href="mailto:' + EMAIL + '?subject=KMCH%20financial%20model%20request">Request the Excel model</a><span class="small">The full model (12 sheets, 1,293 formulas) is shared by email on request.</span></p>',
        failed=ul([
            "My first pick, RailTel, looked fine on a screen and failed on governance and cash. I kept the rejection on record and turned it into screening rules.",
            "The first draft had errors I caught in review: a promoter stake I said had risen (it had been steady at about 56.5%), a Chennai project described as \"pending regulatory review\" when the filing says no such thing, and bear and bull cases that kept the base margin. Each was corrected and logged in the audit trail.",
            "KMCH holds no earnings calls, so management commentary came from annual reports and investor notes from AGMs. Next I would add primary research (doctors, insurers, competing hospitals) and read the FY24 and FY25 reports in full."]),
        skills=chips(["Stock screening", "Annual report analysis", "Three-statement modelling", "KPI-driven forecasting",
                      "DCF and reverse DCF", "WACC and beta", "Scenario analysis", "Peer comparison", "Governance review"]),
    )))

pages.append(project(
    "golden-thread", "The Golden Thread", "Quant investing research system · Python",
    "A personal, evidence-tested investing system for Indian equities: every result is measured after Indian costs and capital-gains tax, and ideas that fail their test are switched off.",
    "Dec 2026", "Live since 12 Dec 2026 · code private", True,
    ["Python", "DuckDB", "pandas / NumPy", "Claude Agent SDK", "matplotlib", "Jinja2", "pytest"],
    [("57", "market series in one facts store"), ("15+", "strategies tested after Indian costs and tax"),
     ("828", "robustness runs of the core strategy"), ("880", "automated tests")],
    dict(
        problem="<p>Most personal investors act on noise, judge strategies before tax, and tweak rules until the past looks good. I wanted a weekly routine for my own investing that is measured, not guessed, and that is honest about what does not work.</p>",
        approach=ul([
            "One store of market facts: Indian equities and sectors, F&amp;O, FII/DII flows, commodities, currency, bonds and global markets.",
            "A fixed six-item checklist labels each week's market A, B, C or D: trend, 12-month return vs cash, breadth, new highs vs lows, drawdown and volatility.",
            "Rules and pass marks written down <em>before</em> any backtest runs: a result must hold in both halves of history and since 2024, with at least 30 trades and no more than 60% of the gain from the top five trades.",
            "Every result is after 2026 Indian costs (STT, stamp duty, slippage) and capital-gains tax on FIFO lots, judged against the Nifty 500 and cash.",
            "Code owns every number. An LLM is called once a week to write the words, and a checker withholds the text if any figure does not match the facts file."]),
        how=flow([("57 series", "NSE, niftyindices and global data"), ("Facts store", "DuckDB, no look-ahead"),
                  ("Market type", "six-item checklist, A to D"), ("Base rates", "what history did next"),
                  ("Strategy tests", "after costs and tax"), ("One LLM call", "words only, then a number checker"),
                  ("Weekly brief", "charts and a short note")], "How The Golden Thread works"),
        shots=shots([("gt-brief-top.png", "The weekly brief: the market checklist (A · Uptrend, 3 of 6 checks) and the week at a glance. Week to 4 Dec 2026."),
                     ("gt-trend-sectors.png", "Two of the brief's charts: the Nifty 50 against its 200-day average, and sector returns relative to the Nifty 500."),
                     ("gt-market-map.png", "The market map: one heatmap of 1-week to year-to-date changes across Indian and global markets."),
                     ("gt-valuation.png", "How expensive is the market: today's P/E, P/B and dividend yield against their own history since 2012.")], 1),
        home_stat=("22.9%", "median after-tax return a year across 828 runs, vs 15.8% for the Nifty 500"),
        results="<p class=\"note\">These are research results from backtests after modelled costs and tax, over Oct 2020 to Dec 2026. They are not returns anyone should expect.</p>"
              + chartfig(rsvg, f"All {rn} runs of the core momentum strategy (different start months, slot counts and tie-breaks), drawn from the system's own results file. Bars left of the Nifty line are runs that lagged the index.",
                         legend([("Beat the Nifty 500", "var(--green)"), ("Lagged the Nifty 500", "var(--ox)"), ("Median run", "var(--brass)")])) + ul([
            f"The core momentum strategy was re-run {rn} ways. The median run made <b>22.9% a year</b> after tax vs <b>15.8%</b> for the Nifty 500, and <b>{rbeat:.1%}</b> of runs beat the index. The 10th-percentile run made 13.2%, below the Nifty but within the tolerance set before the test. Since 2024 the median run made 17.8% vs 7.6%.",
            "Stepping out of the market on a bad outlook failed its test: <b>4.8% a year vs 15.6%</b> for staying invested. Switched off.",
            "Timing how much to hold on the market-type label also failed. Market type now chooses <em>which</em> strategies run, never how much to hold.",
            "An \"early leaders\" small-cap screen lost to randomly chosen stocks, so it stays a watch list only.",
            "A filter that drops \"lottery\" stocks with recent one-day spikes passed in both halves of history."]),
        failed=ul([
            "Most of the popular ideas I tested failed after tax. Keeping the failures on record is the point of the system.",
            "The first live Saturday ran on week-old prices because one data refresh was not scheduled. I fixed it the same day and added a health check that flags stale data. Lesson: a dependency you don't schedule will go stale.",
            "The strategy's gains lean on a few big winners (median worst fall about 34%), and the history is short (stock data from 2019). I'd extend the data and re-test at the yearly review rather than change rules quietly.",
            "It runs on one laptop. Moving it off the laptop is next."]),
        skills=chips(["After-tax backtesting", "Robustness and out-of-sample testing", "Pre-registered pass criteria",
                      "Portfolio construction and sizing rules", "Indian tax and transaction costs", "DuckDB / SQL",
                      "LLMs with numeric grounding checks"]),
    )))

pages.append(project(
    "7am-desk", "The 7 AM Desk", "AI research agent · Indian equity filings",
    "An overnight AI research agent that reads every BSE and NSE filing from NSE 500 companies, verifies each event against the source, sizes it against the company and delivers a two-minute brief before the market opens.",
    "Nov 2026", "Live since 27 Nov 2026 · code private", True,
    ["Python", "DuckDB", "Claude", "Qwen via Ollama", "pydantic / JSON Schema", "Jinja2", "pytest", "Event study"],
    [("900–2,000", "filings read each morning"), ("~2,600", "events in my own event study"),
     ("95%", "label agreement on 320 re-checks"), ("460+", "automated tests")],
    dict(
        problem="<p>Indian exchanges publish up to 2,000 announcements a day, most of them routine paperwork. About two-thirds of the material ones land after the 3:30 PM close, so the morning before the 9:15 open is when a summary is needed and when there is least time. Headlines restate filings without the number, or its size relative to the company: ₹500 crore is a third of one company's revenue and a rounding error for another.</p>",
        approach=ul([
            "Filter, verify, size, react, rank. The output is an event digest, never advice: no buy, sell or hold, no targets.",
            "Code owns the facts. AI only does narrow, checkable jobs: labelling filings, extracting one number with a word-for-word quote, and writing a few sentences.",
            "Materiality = type weight × size × novelty × certainty. Size is always relative: an order against trailing revenue, a deal against market cap, a rating move in notches.",
            "Market reaction is the abnormal return against the Nifty 500 (market model, β over 250 sessions) in units of the stock's own volatility, so 3σ means rare for that stock.",
            "The type weights came from my own event study, not from opinion."]),
        how=flow([("BSE + NSE filings", "900–2,000 a morning"), ("Rules", "drop routine paperwork"),
                  ("Local AI", "labels event or not"), ("Claude", "extracts the number with a quote"),
                  ("Code verifies", "finds the quote, parses ₹ and %"), ("Score + react", "materiality, abnormal return in σ"),
                  ("Two gates", "every number checked; fail = nothing sent"), ("Brief", "email before 7 AM")],
                 "How The 7 AM Desk works") + "<p class=\"small\">Thirteen steps in all, from about 6:00 AM; a typical morning delivers by 6:35 to 6:50.</p>",
        shots=shots([("7am-brief-redacted.png", "A real brief from 11 Dec 2026, company names hidden: the funnel (799 filings read, 1 material), then each item with its size, reaction, history and source quote."),
                     ("7am-event-study.png", "From my event study of ~2,600 events: how often each filing type moved the stock more than 2σ on the filing day, against the same events on ordinary days."),
                     ("7am-timing.png", "How much of the day-0 move is already in the opening price, by when the filing was made.")], 1),
        home_stat=("85.9%", "of numbers extracted correctly in a blind test; event type 94 of 94"),
        results=chartfig(funnel_svg([("Filings read", 4869), ("From NSE 500 companies", 715), ("Kept after the rules", 467),
                                     ("Verified events", 193), ("Material", 5)], "One week of the desk, 14 to 18 Dec 2026"),
                         "One week of the desk, 14 to 18 Dec 2026 (five briefs). Bar length on a log scale. From the weekly workbook the system writes every Friday.")
              + chartfig(bars_svg([("Material filings", "5 with a known day-0 move", [0.0, 0.10775, 0.0613]),
                                   ("Below the threshold", "183 with a known day-0 move", [14/183, 0.08495, 0.05868])],
                                  ["This week", "History for such filings", "Ordinary days"], ["", "br", "mu"],
                                  "Share of filings that moved their stock more than 2 sigma on the day", 0.12),
                         "The weekly ranking check: did the filings ranked material move more than 2σ on the day? This week, none of the 5 did, against 7.7% of the 183 ranked below the line. Five filings is far too few to judge, so the check runs every week and the record builds up.",
                         legend([("This week", "var(--green)"), ("History for such filings", "var(--brass)"), ("Ordinary days", "var(--muted)")]))
              + ul([
            "Results announcements moved the stock more than 2σ on day 0 <b>38.9%</b> of the time, <b>5.9×</b> as often as ordinary days. Order wins 13.7% (2.2×). Fund raises showed no edge. These results set the materiality weights.",
            "<b>95%</b> label agreement when 320 sampled events were re-checked.",
            "Blind evaluation: event type right 94 of 94 times; material filings wrongly dropped 4 of 200 (2.0%). Number and unit extraction was 79 of 92 (85.9%), short of my 95% target, and drove the next fixes.",
            "Hand-checks of the version 2 sections: capital returns 28 of 30 right, call claims 24 of 25, results numbers 7 of 8.",
            "Since 27 Nov the desk also writes a weekly workbook every Friday: how each named stock moved after its brief (abnormal return, not a call), the ranking check above, big moves that had no filing, and next week's calendar.",
            "Any past morning can be replayed offline, and a test feeds the system a poisoned AI answer to prove the brief is blocked."]),
        failed=ul([
            "The first live morning: the laptop slept, woke without internet and two tasks collided. The brief still went out, late and with stale prices. I fixed it the same day: runs now wait for the network, retry prices and keep the laptop awake.",
            "The first evaluation found real bugs: Indian-format amounts such as 1,23,45,678 misread, and re-uploaded filings counted twice. The second round was fully blind.",
            "Known limits: NSE 500 only, scanned PDFs can't be verified, and the history lines rest on one three-month window.",
            "Next: move off the laptop, extend the event study past one results season, and publish blind precision and recall."]),
        skills=chips(["Event studies and abnormal returns", "Materiality and relative sizing", "Source verification and reconciliation",
                      "LLM pipelines with grounding checks", "Evaluation design", "Testing and audit trails", "SEBI-aware compliance design"]),
    )))

pages.append(project(
    "f1", "Formula 1, 1950–2024", "Power BI dashboard · data modelling",
    "A seven-page interactive Power BI report on 75 seasons of Formula 1: raw relational data to a clean model, DAX measures, dashboards, AI-assisted exploration and 20 written findings.",
    "Aug 2026", "Completed · PGDM coursework", False,
    ["Power BI", "DAX", "Star schema", "Key Influencers", "Copilot"],
    [("75", "seasons of data"), ("1,130", "races"), ("14", "linked tables"), ("7", "report pages")],
    dict(
        disclaimer=False,
        home_stat=("42.5%", "of pole positions became race wins, 1950–2024"),
        problem="<p>Turn 75 seasons of raw relational data into a report a reader can filter and understand in minutes, and answer 20 analytical questions with evidence rather than impressions.</p>",
        approach=ul([
            "Modelled 14 linked CSV tables (races, results, qualifying, lap times, pit stops, standings, drivers, constructors, circuits) as a star schema.",
            "Wrote DAX measures for win rate, podiums, average finish, pole conversion, beat-teammate % and an overtaking index.",
            "Built seven pages (Overview, Drivers, Constructors, Circuits, Race Day, AI Insights, Findings) with year, era, session and constructor filters and a custom theme.",
            "Used Power BI Key Influencers and Copilot, and checked every AI output against the data before using it."]),
        how=flow([("14 CSV tables", "1950–2024"), ("Star schema", "facts and dimensions"), ("DAX measures", "win rate, pole conversion…"),
                  ("Seven pages", "filters by year, era, team"), ("AI insights", "checked against the data"), ("20 findings", "written answers")],
                 "How the F1 dashboard was built"),
        shots=shots([("f1-page-1.png", "Overview: 75 seasons, 1.13K races, 861 drivers, 211 constructors, 77 circuits."),
                     ("f1-page-2.png", "Drivers page."), ("f1-page-3.png", "Constructors page."), ("f1-page-4.png", "Circuits page."),
                     ("f1-page-5.png", "Race Day page."), ("f1-page-6.png", "AI Insights page (Key Influencers and Copilot, each checked)."),
                     ("f1-page-7.png", "Findings: 20 analytical questions answered from the data.")], 1),
        results=ul([
            "Grid position is the strongest driver of a top-10 finish, but only <b>42.5%</b> of pole positions became wins.",
            "Success is concentrated: Lewis Hamilton leads with 105 wins, 104 poles and a 28.1% win rate across 374 entries; Ferrari leads all constructors on points.",
            "The calendar has grown steadily; Italy has hosted the most races (107)."]),
        failed="<p>Next time I would test the AI-suggested influencers statistically on their own page, and refresh the data beyond 2024.</p>",
        skills=chips(["Data modelling", "DAX", "Dashboard design", "Power BI", "Checking AI output against data"]),
    )))

pages.append(project(
    "indian-it", "Indian IT Services", "Sector valuation · DCF and trading comps",
    "Five Indian IT services companies (Wipro, Infosys, HCLTech, Cyient and Coforge) valued on one consistent FCFF DCF template with company-specific WACCs, cross-checked with trading comparables.",
    "Feb 2026", "Completed · prices as of 22 Feb 2026", False,
    ["Excel", "FCFF DCF", "Beta regression", "Trading comps", "Annual reports"],
    [("5", "companies on one template"), ("12.1–14.3%", "company WACCs"), ("5-year", "betas I regressed myself"), ("FY23A–FY30E", "model horizon")],
    dict(
        home_stat=("12.1–14.3%", "WACC range from betas I regressed for each company"),
        problem="<p>Value five IT services companies of different size and business mix consistently, so that differences in value come from the businesses and not from the model.</p>",
        approach=ul([
            "One FCFF DCF template for all five, FY23A actuals to FY30E, with scenario and sensitivity tables.",
            "A WACC per company from a five-year beta I regressed against the Nifty 50; risk-free rate from the 10-year G-Sec yield (6.67%) and a 7% equity risk premium.",
            "Trading comps on EV/Revenue, EV/EBITDA and P/E across the peer group.",
            "Normalised Cyient's cash flows for one-off costs that distorted reported results.",
            "Read each company's FY2025 annual report and Q3 results, and compared my work with broker reports."]),
        how=flow([("Annual reports", "and quarterly results"), ("Drivers", "growth, margins, capex, NWC"), ("Statements", "income and FCFF build"),
                  ("Beta + WACC", "per company"), ("DCF", "exit-multiple terminal value"), ("Comps", "cross-check")],
                 "How the Indian IT valuation was built"),
        shots=shots([("indian-it-beta-wipro.png", "The beta regression behind the WACC, run on Bloomberg (BETA): Wipro's weekly returns against the Nifty 50 over five years, raw beta 1.016, adjusted 1.010, R² 0.25."),
                      ("indian-it-wacc-wipro.png", "Wipro: drivers, simplified income statement, free cash flow build and WACC."),
                      ("indian-it-dcf-wipro.png", "Wipro: discounted cash flow and intrinsic equity value per share (ratings and targets not shown)."),
                      ("indian-it-comps.png", "Trading comparables across the five companies.")], 1),
        results="<p class=\"note\">Valuation analysis for study only. Ratings and target prices from the original project are not shown.</p>"
              + chartfig(dots_svg([("Wipro", 1.010, 0.12129), ("Infosys", 0.929, 0.12842), ("HCLTech", 0.937, 0.13212),
                                   ("Cyient", 1.018, 0.13778), ("Coforge", 1.112, 0.14335)], "Beta and WACC for the five companies"),
                         "Each company's own beta (five-year weekly regression against the Nifty 50, adjusted) and the WACC it produced, read from the model. The dashed line marks a beta of 1.")
              + ul([
            "Company WACCs ranged from 12.1% to 14.3%, driven by each company's own beta and capital structure.",
            "Cyient: reported results were distorted by one-off costs; on normalised cash flows the core business is highly profitable.",
            "Coforge: fast growth comes largely from acquisitions such as Encora, which absorb operating cash flow.",
            "HCLTech: software products add recurring cash flow alongside services.",
            "Infosys: cost discipline protects margins in a downturn.",
            "Wipro: slow revenue growth hides cost cuts and margin gains."]),
        failed="<p>Next time I would show each value's sensitivity to WACC and terminal growth side by side for all five companies, and roll the model forward with later quarterly results.</p>",
        skills=chips(["FCFF DCF", "WACC and beta regression", "Trading comps", "Normalising earnings", "Sector templates", "Reading annual reports"]),
    )))

pages.append(project(
    "dabur", "Dabur India", "Equity valuation · three-statement model",
    "An integrated three-statement model, DCF on two terminal methods, five-peer comps and Base, Bull and Bear scenarios for a large Indian FMCG company, built alone from Bloomberg financials.",
    "Jan 2026", "Completed · valuation date 21 Jan 2026", False,
    ["Excel", "Bloomberg", "Python (beta regression)", "DCF", "Trading comps"],
    [("FY23A–FY30E", "integrated model"), ("3", "segments built separately"), ("3", "scenarios from one switch"), ("12.0%", "WACC")],
    dict(
        home_stat=("3", "scenarios flowing through all three statements"),
        problem="<p>Build a full equity valuation of a large FMCG company alone, from raw financials to a valuation range, with scenarios that flow through all three statements.</p>",
        approach=ul([
            "Integrated three-statement model (P&amp;L, balance sheet, cash flow) from Bloomberg financials, FY23A to FY30E.",
            "Segment revenue build: Home &amp; Personal Care (57% of sales), Healthcare (25%) and Foods &amp; Beverages (17%); working capital on days.",
            "Base, Bull and Bear scenarios from one switch, each with its own DCF and statements.",
            "DCF on perpetuity growth (4%) and exit multiple; WACC 12.0% with a beta of 0.77 from a five-year monthly regression against the Nifty 50.",
            "Five-peer trading comps and a football-field summary with the 52-week range."]),
        how=flow([("Bloomberg data", "FY23A actuals"), ("Segment build", "three businesses"), ("Three statements", "P&L, BS, CF"),
                  ("Scenario switch", "Base, Bull, Bear"), ("DCF + comps", "two terminal methods"), ("Football field", "valuation range")],
                 "How the Dabur model was built"),
        shots=shots([("dabur-football-field.png", "Football field: valuation ranges from trading comps, two DCF methods and the 52-week range (rating and target removed)."),
                     ("dabur-dcf.png", "Base-case DCF: assumptions, cost of capital, free cash flow and intrinsic value (return summary removed)."),
                     ("dabur-three-statement.png", "Base-case three-statement model, FY23A to FY30E."),
                     ("dabur-comps.png", "Comparable company analysis.")], 1),
        results="<p class=\"note\">Valuation analysis for study only. The rating and target price from the original project are not shown.</p>" + ul([
            "Revenue CAGR 5.14% (FY23–25A) and 5.15% forecast (FY26–30E); average EBITDA margin 19.35% historical and 20.35% forecast.",
            "Valuation ranges per share: trading comps ₹553–631, DCF exit multiple ₹312–648, DCF perpetuity ₹89–224, against a 52-week range of ₹433–577.",
            "Even in the Bear case, gross margin holds near 44.4%. Main risks: about 45% of sales are rural, so a weak monsoon hits volumes, and new competition in personal care could cap margins."]),
        failed="<p>The perpetuity DCF sits far below the exit-multiple DCF and the market price, so the terminal assumptions drive most of the answer. Next time I would add a reverse DCF to show what growth the market price implies.</p>",
        skills=chips(["Three-statement modelling", "Segment builds", "DCF (two terminal methods)", "WACC and beta regression", "Trading comps", "Scenario design"]),
    )))

# ---------------------------------------------------------------- home
JUMP.extend([(p["title"], p["kicker"].split(" · ")[0], p["slug"] + "/") for p in PROJECTS])
JUMP.extend([("About and experience", "Home", "#about"), ("Contact", "Home", "#contact"), ("Disclosure", "Legal", "disclaimer/")])

rows = []
for i, p in enumerate(PROJECTS):
    n, l = p["home"]
    rows.append(f'''<li><a href="{p["slug"]}/">
<span class="d">{i+1:02d} · {esc(p["date"]).upper()}</span>
<span class="t"><b>{esc(p["title"])}</b><em>{esc(p["kicker"])}</em><span class="o">{esc(p["oneliner"])}</span></span>
<span class="k"><b>{esc(n)}</b><span>{esc(l)}</span></span><span class="arr" aria-hidden="true">→</span></a></li>''')

hsvg = robustness_svg(compact=True)[0]
_T = [("KMCH", "reverse DCF", "<i>~18%</i> growth priced in"), ("GOLDEN THREAD", "median of 828 runs", "<i>22.9%</i> vs 15.8% Nifty 500"),
      ("GOLDEN THREAD", "p10 run", "<em>13.2%</em> below Nifty, kept on record"), ("7 AM DESK", "filings, week to 18 Dec", "<i>4,869</i> read · 5 material"),
      ("7 AM DESK", "blind test", "<i>94/94</i> event types"), ("7 AM DESK", "number extraction", "<em>85.9%</em> vs 95% target"),
      ("INDIAN IT", "WACC range", "<i>12.1–14.3%</i>"), ("F1", "poles that became wins", "<i>42.5%</i>"), ("KMCH", "model", "<i>1,293</i> formulas · 0 errors")]
_tk = "".join(f"<span><b>{a}</b> · {b_} · {c}</span>" for a, b_, c in _T)
TICKER = f'<div class="ticker" aria-label="Key figures"><div class="tt">{_tk}{_tk}</div></div>'
home = f'''<div class="wrap">
<section class="hero">
<div>
<p class="eyebrow">Finance · Valuation · Research systems</p>
<h1>Valuation models and research systems, <em>built to be checked.</em></h1>
<p class="lede">I'm Sudhanshu Singh, a PGDM (Finance) student at FORE School of Management. I build equity research, DCF models and AI research tools where every number traces back to a source.</p>
<div class="cta"><a class="btn" href="#work">See the work <span aria-hidden="true">↓</span></a><a class="btn ghost" href="mailto:{EMAIL}">Email me</a></div>
<p class="cred"><span>CFA Level I passed</span><span>NISM XV Research Analyst</span><span>IB Analyst, Polymath Advisors</span></p>
</div>
<figure class="panel" style="margin:0">
<div class="ph"><b>Exhibit 1 · The Golden Thread</b><span>828 runs · after tax</span></div>
<div class="pb">{hsvg}</div>
<div class="pf">Every variation of my momentum strategy, re-run after Indian costs and tax. A research result, not a return to expect. <a href="golden-thread/">Read the case →</a></div>
</figure>
</section>
{TICKER}<div class="proof">
<div><b>900–2,000</b><span>filings read and ranked every morning by the 7 AM Desk</span></div>
<div><b>94/94</b><span>event types right in a blind test of that desk</span></div>
<div><b>828</b><span>robustness runs before trusting one strategy</span></div>
<div><b>1,293</b><span>formulas in the KMCH model, zero errors</span></div>
</div>
<section id="work" class="sec">
<div class="sechead"><h2>Selected work</h2><p>Six projects, newest first. Each shows the problem, the method, the real outputs and what failed.</p></div>
<ol class="index">{"".join(rows)}</ol>
</section>
<section id="about" class="sec">
<div class="sechead"><h2>About</h2><p>Finance training on top of two years and eight months of building software.</p></div>
<div class="cvgrid">
<dl class="meta">
<div><dt>Education</dt><dd>PGDM (Finance), FORE School of Management, New Delhi · Class of 2027</dd></div>
<div><dt>Experience</dt><dd>Investment Banking Analyst, Polymath Advisors<br>Programmer Analyst, Cognizant (2 years 8 months)</dd></div>
<div><dt>Credentials</dt><dd>CFA Program Level I (passed) · NISM Series XV Research Analyst</dd></div>
<div><dt>Focus</dt><dd>Valuation and financial modelling, equity research, investment research systems</dd></div>
</dl>
<div><p class="small" style="margin:12px 0 12px">Skills across the projects</p><div class="skills">{"".join(f'<span class="chip">{esc(x)}</span>' for x in ["DCF and reverse DCF", "Three-statement models", "Trading comps", "WACC and beta regression", "Scenario analysis", "Annual report analysis", "Event studies", "After-tax backtesting", "Python", "DuckDB / SQL", "Excel", "Bloomberg", "Power BI and DAX", "LLM pipelines with checks"])}</div></div>
</div>
</section>
<section id="contact" class="sec" style="padding-bottom:56px">
<div class="sechead"><h2>Contact</h2><p>Happy to walk through any model or system in an interview.</p></div>
<dl class="meta"><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
<div><dt>Phone</dt><dd>{PHONE}</dd></div>
<div><dt>LinkedIn</dt><dd><a href="{LINKEDIN}">linkedin.com/in/singh-sudhanshu</a></dd></div></dl>
</section></div>'''

disclaimer_page = f'''<article class="cs"><div class="wrap"><header class="titleblock" style="grid-template-columns:1fr"><div><p class="kicker">Legal</p><h1>Disclosure</h1></div></header><div class="body"><section><h2>Disclosure</h2><div class="sc"><p>{esc(DISCLAIMER)}</p>
<p>The projects on this site were built for education and personal study. The Golden Thread and The 7 AM Desk are private systems; they are shown here only as case studies. No live outputs, holdings or stock calls are published here, and samples are dated, past outputs built from public exchange and market data.</p>
<p>The KMCH, Dabur India and Indian IT Services projects were research and valuation exercises completed in December 2026, January 2026 and February 2026. Their ratings, target prices and expected returns are deliberately not shown, and the figures reflect market data as of those dates only. The interactive KMCH table shows only percentage changes from the model's base case, not a value or price.</p>
<p>Nothing on this site should be relied on to make an investment decision. Please consult a SEBI-registered adviser for advice.</p></div></section></div></div></article>'''

notfound = '<div class="wrap"><section class="hero" style="grid-template-columns:1fr"><div><p class="eyebrow">404</p><h1>Page not found.</h1><p class="lede"><a href="/">Back to all work</a></p></div></section></div>'

def write(rel, content):
    path = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(content)

# remove only pages this script generates; img/, src/, data/, docs/ and tools/ are never touched
for _d in [p["slug"] for p in PROJECTS] + ["disclaimer"]:
    if os.path.exists(os.path.join(SITE, _d)):
        shutil.rmtree(os.path.join(SITE, _d))
write("index.html", page(f"{NAME} · Finance project portfolio",
      "Valuation models, equity research and AI research systems by Sudhanshu Singh, PGDM (Finance), FORE School of Management.",
      home, "", 0, bg="paths"))
for k, (slug, title, desc, body, scripts) in enumerate(pages):
    prev_ = pages[k - 1] if k > 0 else None
    next_ = pages[k + 1] if k + 1 < len(pages) else None
    nav = '<nav class="next">' + (f'<a href="../{prev_[0]}/"><small>Previous</small>← {esc(prev_[1])}</a>' if prev_ else '<a href="../#work"><small>Index</small>← All work</a>')
    nav += (f'<a href="../{next_[0]}/" style="text-align:right"><small>Next</small>{esc(next_[1])} →</a>' if next_ else '<a href="../#work" style="text-align:right"><small>Index</small>All work →</a>') + "</nav>"
    BG = {"kmch": "ecg", "golden-thread": "thread", "7am-desk": "stream", "indian-it": "network", "dabur": "leaves", "f1": "race"}
    write(f"{slug}/index.html", page(f"{title} · {NAME}", desc, body.replace("@@NEXT@@", nav), f"{slug}/", 1, scripts, bg=BG.get(slug, "guilloche")))
write("disclaimer/index.html", page(f"Disclosure · {NAME}", "Educational use and not-investment-advice note.", disclaimer_page, "disclaimer/", 1))
write("404.html", page(f"Not found · {NAME}", "Page not found.", notfound, "404.html", 0).replace('href="./', 'href="/'))
write(".nojekyll", "")
write("assets/favicon.svg", FAVICON)
shutil.copy(f"{SRC}/style.css", f"{SITE}/assets/style.css")
shutil.copy(f"{SRC}/motion.js", f"{SITE}/assets/motion.js")
# images are kept directly in img/ (source and output are the same folder); check every one the pages use exists
import re as _re
_missing = set()
for _root, _, _fs in os.walk(SITE):
    if any(x in _root for x in ("/.git", "/src", "/tools", "/docs", "/data")):
        continue
    for _f in _fs:
        if _f.endswith(".html"):
            for _m in _re.findall(r'img/([\w.-]+\.(?:png|jpe?g|webp|svg))', open(os.path.join(_root, _f), encoding="utf-8").read()):
                if not os.path.exists(os.path.join(SITE, "img", _m)):
                    _missing.add(_m)
if _missing:
    raise SystemExit(f"Missing images in img/: {sorted(_missing)}")
print("built", [p["slug"] for p in PROJECTS], "median", round(rmed, 2), "p10", round(rp10, 2), "beat", round(rbeat, 3))

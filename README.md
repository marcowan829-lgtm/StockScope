# StockScope

One Streamlit app combining the market dashboard and the English StockScope Learn V20 course.

## Structure

- `dashboard/app.py`: Yahoo Finance downloads, quote snapshots, return/risk calculations, Plotly charts, and direct navigation to Home, Market Overview, Screener, and Stock Research. Its `main()` function renders the selected section; index details open from Home or search.
- `dashboard/.streamlit/config.toml`: the dashboard's light theme and Streamlit settings. Run from `dashboard/` so Streamlit loads this configuration.
- `dashboard/watchlist_design.py`: local company logos, index badges and the compact watchlist row layout. Bundled marks and source credits are in `dashboard/assets/company-icons/`.
- `dashboard/chart_help.py`: beginner-friendly chart guides and the native right-hand help drawer, opened by the ? buttons beside charts.
- `dashboard/learning_integration.py`: book-icon launcher, white study-path drawer, and navigation between markets and lessons in the same session.
- `learn/app.py`: the V20 course (English, with Traditional Chinese as the default in the live app), including Learning Home, technical indicators, synthetic candle examples, eight learning units, Orange Grove / earnings case studies, a virtual Portfolio Review, quizzes and session progress. It renders inside the main app and can also run independently.
- Both modules use the same Python dependencies. Data caches and user selections are held by Streamlit; there is no application database or brokerage integration.
- `tests/`: offline regression tests for both apps, including page rendering and interactions with deterministic market data.

## Dashboard

US-stock research workbench (intraday watch plus historical analysis).

| Top navigation | Functions |
| --- | --- |
| Home | Main indices, selected-symbol chart, and the session watchlist |
| Market Overview | Group return heatmap, gainers/losers, volume leaders, and universe table |
| Screener | Return/volatility filters, sorting, shortlist export, and rebased comparison / risk charts |
| Stock Research | Individual price history, return/risk metrics, and company fundamentals |

Older bookmarks named Live Quotes or Returns & Risk still open Market Overview or Screener.

The watchlist uses clickable rows with a circular company mark or index badge, full name, ticker chip, latest price, and daily absolute/percentage change. The selected symbol has a blue border. Add names with **＋**; remove them through **Manage watchlist**. Icons are bundled locally, with initial badges for symbols without a bundled logo.

Each chart has a **?** button. It opens a guide on the right with reading steps, a made-up numerical example, what the chart can tell you, and common misunderstandings. Home and index price guides follow the selected Candle/Line/Area view. Close with **×**, **Esc**, or a click outside the guide.

Chart-help popups also include a **Want to learn more?** description and an arrow button that opens the relevant lesson directly. Candle guides link to Lesson 02A Candlestick Patterns.

The guide opens with an annotated example drawing: three numbered notes, curved arrows, and highlighted values. Each chart family has its own illustration in `dashboard/chart_examples.py`. Longer explanations are available in the collapsed **Read more** section. Drawings use fictional data and include accessible text descriptions.

## How to run (open the local website)

You need **Python 3.11+** and internet (the app downloads market data with `yfinance`). Type each line, then press Enter. Stay inside the `dashboard` folder when you start Streamlit.

If you downloaded a ZIP instead of cloning, unzip it and `cd` into that folder first (it may be named `StockScope-main`). Then `cd dashboard` and run the Streamlit command for your computer.

After Streamlit starts, the terminal prints a **Local URL**. Open this in your browser:

**http://localhost:8501**

Leave the terminal open while you use the site. Closing it, or pressing `Ctrl+C` (Windows) / `Control+C` (Mac), stops the app.

### Windows

Open **Command Prompt**, **PowerShell**, or the VS Code terminal.

**First time** (clone, install, start):

```bat
git clone https://github.com/marcowan829-lgtm/StockScope.git
cd StockScope
cd dashboard
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If `python` is not found, use `py` in place of `python` on every line (`py -m pip …`, `py -m streamlit run app.py`).

**Already have the folder** (update and start):

```bat
cd StockScope
git pull origin main
cd dashboard
python -m streamlit run app.py
```

Shortcut: in File Explorer, open the `dashboard` folder and double-click `start_windows.bat`.

In VS Code: File → Open Folder → choose `StockScope`, then Terminal → New Terminal, and run the `cd dashboard` / `python -m streamlit run app.py` commands above.

### Mac (Apple laptop or desktop)

Open **Terminal** (Spotlight, search “Terminal”) or the VS Code terminal. On a Mac, use `python3`, not `python`.

**First time** (clone, install, start):

```bash
git clone https://github.com/marcowan829-lgtm/StockScope.git
cd StockScope
cd dashboard
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

**Already have the folder** (update and start):

```bash
cd StockScope
git pull origin main
cd dashboard
python3 -m streamlit run app.py
```

If `python3` is not found, install Python 3.11+ from https://www.python.org/downloads/ or with Homebrew: `brew install python`.

### If the page looks old

An old Streamlit process is still running. Stop it in that terminal with `Ctrl+C` / `Control+C`, then start again from the `dashboard` folder after `git pull`.

## Integrated learning

The first visit opens a five-step **account-opening checklist** (brokerage account, research, plan, order type, confirmation). There is no extra “start” click: the first question is on the screen immediately, and the rest of the site appears only after you finish. After that, click the **book icon inside the semicircle at the right edge** of a market page. A white study-path drawer lists all lessons, the **Practice Challenge**, **Portfolio Review**, the final quiz and Data & Methods. Click any item to display it across the content area below the existing site navigation. Lesson 04 uses the fictional Orange Grove Drinks case; Lesson 05 includes an earnings case study; Practice Challenge is eight sequential dated market calls; Portfolio Review tracks eight virtual $100,000 decisions. The site opens in Traditional Chinese (`?lang=en` switches to English). The study path stays in the book-button popup, so lesson pages have no permanent study-path panel. Learning Home, lessons, cards, quiz results and chart backgrounds all use white surfaces. Use **Back to markets** to return; the watchlist, chart settings and completed lessons remain in the session.

Learner-facing text is available in English and Hong Kong Traditional Chinese. Indicator and financial-statement names follow [TradingView Technical Ratings](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/), [candlestick terminology](https://www.tradingview.com/support/solutions/43000745269-introduction-to-candlestick-charts-and-patterns/) and [financial data terminology](https://www.tradingview.com/support/solutions/43000543506-how-to-access-financial-data-on-tradingview/). The explanations are written independently for beginners.

The source learning folder is preserved separately. `learn/app.py` remains available as a standalone course, but a second server is not needed for the combined website. Progress is session-based and may reset when the app/server restarts.

## Development checks

From the repository root, with a Python 3.11+ virtual environment active:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
python -m ruff check --select F,E9 dashboard learn tests
python -m compileall -q dashboard learn tests
```

Tests mock Yahoo Finance and do not require network access. They cover navigation, chart ranges/types, watchlist selection handling, missing/duplicate data, market outages, technical indicators, financial lesson controls, and quiz submission/retry flows.

`dashboard/test_intraday.py` remains a manual network diagnostic; run it directly with Python when investigating the live feed.

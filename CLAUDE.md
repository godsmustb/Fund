# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **Stock Analysis Web Application** built with Streamlit that provides real-time stock market data visualization and analysis. The app fetches data from Yahoo Finance API and presents it through an interactive web interface with TradingView charts.

**Tech Stack**: Python, Streamlit, yfinance, pandas, TradingView widgets

## Development Commands

### Setup
```bash
# Install dependencies
pip install -r "Fund Requirements.txt"
```

### Running the Application
```bash
# Start the Streamlit development server
streamlit run Fund.py

# The app will be accessible at http://localhost:8501
```

### Running with Custom Port
```bash
streamlit run Fund.py --server.port 8080
```

### Running in Production
```bash
streamlit run Fund.py --server.address 0.0.0.0 --server.port 8501
```

## Architecture

### Single-File Application Structure
The entire application is contained in `Fund.py` (174 lines). This is intentional for simplicity and educational purposes.

**Data Flow**:
1. User inputs ticker symbol → 2. `fetch_data()` caches and retrieves data from Yahoo Finance → 3. Streamlit renders multiple sections (charts, info, options, news)

### Key Architectural Decisions

**Caching Strategy**:
- The `@st.cache_resource` decorator on `fetch_data()` prevents redundant API calls
- Cache persists across reruns but NOT across user sessions
- If data needs to be refreshed, users must restart the app or clear cache

**Data Fetching Pattern**:
- Single function (`fetch_data`) retrieves ALL data types in one call
- Returns a tuple: `(info, history, earnings, recommendations, options, dividends, news)`
- If fetching fails, all values return as `None` and the app stops with `st.stop()`

**UI Component Layout**:
- Sticky floating search bar (CSS `position: sticky`)
- Two-column layouts for company info and fundamentals
- Sequential vertical sections for options, dividends, news
- Wide layout mode (`layout="wide"`) maximizes screen real estate

### External Dependencies

**TradingView Widget** (Fund.py:93-113):
- Embedded via HTML `<script>` injection using `st.components.v1.html()`
- Requires internet connection to load TradingView's external JavaScript
- Symbol updates dynamically based on user input
- Fixed to daily (D) interval and dark theme

**Yahoo Finance API**:
- Accessed through `yfinance` library
- Free tier with rate limits (not explicitly handled in code)
- Data availability varies by stock (options, dividends may be missing)

### Styling System

Custom CSS is injected via `st.markdown()` with `unsafe_allow_html=True` (Fund.py:9-56):
- Black background (`#000000`)
- Dark gray inputs and buttons (`#333333`, `#444444`)
- White text for readability
- Sticky positioning for search bar

## Important Notes for Development

### Data Availability
- Not all stocks have options data (check `if options:` before displaying)
- Dividend history may be empty for non-dividend-paying stocks
- Historical data is fixed to 1 year (`period="1y"`)
- News may be unavailable for smaller/OTC stocks

### Error Handling
- Currently minimal: only catches exceptions in `fetch_data()`
- Invalid ticker symbols will trigger error message and stop app
- No validation for user input (uppercase conversion only)

### Performance Considerations
- Initial load for a new ticker can take 2-5 seconds (API call)
- Cached responses are instant on subsequent reruns
- TradingView widget adds ~1-2 seconds to page load
- Options data can be large for highly-traded stocks (thousands of rows)

### Limitations to Be Aware Of
1. **No user authentication** - all data is public
2. **No database** - no data persistence between sessions
3. **Single stock at a time** - no portfolio or comparison features
4. **Static 1-year period** - cannot customize date ranges
5. **Rate limiting** - Yahoo Finance may throttle requests (not handled)

## Common Modifications

### To Add Historical Data Period Selection
Modify `fetch_data()` to accept a period parameter and update the `ticker.history(period="1y")` call.

### To Enable Multi-Stock Comparison
You'll need to restructure the app to loop through multiple tickers and store data in a list/dict structure.

### To Add Data Export (CSV/Excel)
Use pandas `.to_csv()` or `.to_excel()` methods on dataframes and provide download buttons via `st.download_button()`.

### To Implement User Portfolios
Requires adding a database (SQLite, PostgreSQL) and authentication system (streamlit-authenticator library).

## Deployment Notes

**Streamlit Cloud** (Recommended):
- Free tier available at share.streamlit.io
- Automatically detects `Fund Requirements.txt`
- Supports custom domains

**Other Platforms**:
- Heroku: Requires `Procfile` and `setup.sh`
- AWS/GCP: Requires containerization (Docker)
- Railway/Render: Native Streamlit support

## Dependencies

All dependencies are in `Fund Requirements.txt`:
- `streamlit` - Web framework
- `yfinance` - Yahoo Finance API wrapper
- `pandas` - Data manipulation

No version pinning is specified, which may cause compatibility issues. Consider pinning versions in production.

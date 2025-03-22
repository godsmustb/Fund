import streamlit as st
import yfinance as yf
import pandas as pd

# Set page title and icon
st.set_page_config(page_title="Stock Analysis App", page_icon="📈", layout="wide")

# Custom CSS for black background and floating search bar
st.markdown(
    """
    <style>
    .stApp {
        background-color: black;
        color: white;
    }
    .stTextInput>div>div>input {
        background-color: #333333;
        color: white;
        border: 1px solid #555555;
    }
    .stTextInput>div>div>input::placeholder {
        color: #AAAAAA;
    }
    .stButton>button {
        background-color: #444444;
        color: white;
        border: 1px solid #555555;
    }
    .stButton>button:hover {
        background-color: #555555;
    }
    .stDataFrame {
        background-color: #333333;
        color: white;
    }
    .stMarkdown {
        color: white;
    }
    .stHeader {
        color: white;
    }
    .stSubheader {
        color: white;
    }
    .floating-search {
        position: sticky;
        top: 0;
        z-index: 1000;
        background-color: black;
        padding: 10px;
        border-bottom: 1px solid #555555;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Title of the app
st.title("Stock Analysis App")

# Floating search bar
st.markdown('<div class="floating-search">', unsafe_allow_html=True)
ticker_symbol = st.text_input("Enter Company Name or Ticker Symbol (e.g., AAPL):", value="AAPL").upper()
st.markdown('</div>', unsafe_allow_html=True)

# Fetch data using yfinance
@st.cache_resource
def fetch_data(ticker_symbol):
    try:
        ticker = yf.Ticker(ticker_symbol)
        info = ticker.info
        history = ticker.history(period="1y")
        earnings = ticker.earnings
        recommendations = ticker.recommendations
        options = ticker.options
        dividends = ticker.dividends
        news = ticker.news
        return info, history, earnings, recommendations, options, dividends, news
    except Exception as e:
        st.error(f"Error fetching data for {ticker_symbol}: {e}")
        return None, None, None, None, None, None, None

info, history, earnings, recommendations, options, dividends, news = fetch_data(ticker_symbol)

if info is None:
    st.stop()

# Display company name and ticker symbol
st.header(f"{info.get('longName', 'N/A')} ({ticker_symbol})")

# TradingView Widget for Stock Chart
st.subheader("Stock Price Chart")
tradingview_widget = f"""
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-advanced-chart.js" async>
  {{
    "autosize": true,
    "symbol": "{ticker_symbol}",
    "interval": "D",
    "timezone": "Etc/UTC",
    "theme": "dark",
    "style": "1",
    "locale": "en",
    "enable_publishing": false,
    "allow_symbol_change": true,
    "calendar": false,
    "support_host": "https://www.tradingview.com"
  }}
  </script>
</div>
"""
st.components.v1.html(tradingview_widget, height=500)

# Company Information
st.subheader("Company Information")
col1, col2 = st.columns(2)

with col1:
    st.write(f"**CEO:** {info.get('ceo', 'N/A')}")
    st.write(f"**Founded:** {info.get('foundedYear', 'N/A')}")
    st.write(f"**Employees:** {info.get('fullTimeEmployees', 'N/A')}")

with col2:
    st.write(f"**Headquarters:** {info.get('city', 'N/A')}, {info.get('state', 'N/A')}, {info.get('country', 'N/A')}")
    st.write(f"**Sector:** {info.get('sector', 'N/A')}")
    st.write(f"**Industry:** {info.get('industry', 'N/A')}")

# Fundamental Data
st.subheader("Fundamental Data")
col3, col4 = st.columns(2)

with col3:
    st.write(f"**Market Cap:** ${info.get('marketCap', 'N/A'):,}")
    st.write(f"**P/E Ratio:** {info.get('trailingPE', 'N/A')}")

with col4:
    st.write(f"**Dividend Yield:** {info.get('dividendYield', 'N/A') * 100:.2f}%")
    st.write(f"**52-Week High:** ${info.get('fiftyTwoWeekHigh', 'N/A'):.2f}")
    st.write(f"**52-Week Low:** ${info.get('fiftyTwoWeekLow', 'N/A'):.2f}")

# Options Data
st.subheader("Options Data")
if options:
    selected_option_date = st.selectbox("Select Expiration Date:", options)
    option_chain = ticker.option_chain(selected_option_date)
    st.write("**Call Options:**")
    st.dataframe(option_chain.calls)
    st.write("**Put Options:**")
    st.dataframe(option_chain.puts)
else:
    st.write("No options data available.")

# Dividend History
st.subheader("Dividend History")
if not dividends.empty:
    st.write(dividends)
else:
    st.write("No dividend history available.")

# News
st.subheader("News")
if news:
    for item in news:
        st.write(f"**{item['title']}**")
        st.write(f"*Source: {item['publisher']}*")
        st.write(f"[Read more]({item['link']})")
        st.write("---")
else:
    st.write("No news available.")

# Footer
st.markdown("---")
st.markdown("**Disclaimer:** This app is for educational purposes only. The data provided may not be accurate or up-to-date.")
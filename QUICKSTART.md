# Quick Start Guide - SPEEDO Stock Scraper Bot

Get up and running with SPEEDO in under 2 minutes! 🚀

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Internet connection

## Installation (3 steps)

### 1. Clone the Repository
```bash
git clone https://github.com/WizardOfAus666/SPEEDO.git
cd SPEEDO
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Scraper
```bash
python stock_scraper.py
```

That's it! You're now scraping stock data! 📊

## Quick Examples

### Get Help
```bash
python stock_scraper.py --help
```

### Scrape a Single Stock
```bash
python stock_scraper.py -s AAPL
```

### Scrape Multiple Stocks
```bash
python stock_scraper.py -s AAPL GOOGL MSFT TSLA AMZN
```

### Run in Continuous Mode (Auto-refresh every 60 seconds)
```bash
python stock_scraper.py -c
```

### See Example Output
```bash
python example_usage.py
```

## What You Get

For each stock, SPEEDO provides:

✅ **Current Price** - Real-time market price  
✅ **Price Change** - Dollar and percentage change from previous close  
✅ **Market Data** - Open, close, high, low prices  
✅ **Volume** - Trading volume  
✅ **Market Cap** - Total market capitalization  
✅ **P/E Ratio** - Price-to-earnings ratio  
✅ **52-Week Range** - Annual high and low prices  
✅ **Dividend Yield** - Current dividend yield (if applicable)

## Output Files

Data is automatically saved to:
- `./data/stock_data_TIMESTAMP.json` - Structured JSON format
- `./data/stock_data_TIMESTAMP.csv` - Spreadsheet-friendly CSV format

## Customization

Edit `config.py` to change:
- Default stock symbols
- Refresh interval (for continuous mode)
- Output directory
- Display settings

## Supported Stock Exchanges

SPEEDO works with stocks from:
- 🇺🇸 US Markets (NYSE, NASDAQ)
- 🌍 International Markets (LSE, TSE, HKSE, etc.)
- 📈 Indices (^GSPC, ^DJI, ^IXIC)
- 💱 Cryptocurrencies (BTC-USD, ETH-USD)

## Popular Stock Symbols

**Tech Giants:**
- AAPL (Apple)
- GOOGL (Google)
- MSFT (Microsoft)
- AMZN (Amazon)
- META (Facebook)

**Electric Vehicles:**
- TSLA (Tesla)
- NIO (Nio Inc.)
- RIVN (Rivian)

**AI & Semiconductors:**
- NVDA (NVIDIA)
- AMD (AMD)
- INTC (Intel)

**Indices:**
- ^GSPC (S&P 500)
- ^DJI (Dow Jones)
- ^IXIC (NASDAQ)

**Crypto:**
- BTC-USD (Bitcoin)
- ETH-USD (Ethereum)

## Troubleshooting

**"Module not found" error?**
```bash
pip install -r requirements.txt
```

**No data returned?**
- Check your internet connection
- Verify the stock symbol is correct (use uppercase)
- Try a different symbol to test

**Want to stop continuous mode?**
Press `Ctrl+C`

## Next Steps

1. ⭐ Star the repository
2. 📖 Read the full [README.md](README.md) for advanced features
3. 🛠️ Customize `config.py` for your needs
4. 📊 Start tracking your favorite stocks!

---

**Need Help?** Check the main [README.md](README.md) or open an issue on GitHub.

Happy Scraping! 📈🚀

# SPEEDO - Stock Scraper Bot 📈

A powerful and easy-to-use stock market data scraper that fetches real-time stock information using Python.

## Features

- 🔍 **Real-time Stock Data**: Fetch current stock prices, market cap, volume, and more
- 📊 **Multiple Data Points**: Get comprehensive information including:
  - Current price and price changes
  - Previous close, open, day high/low
  - Volume and market capitalization
  - P/E ratio and dividend yield
  - 52-week high/low ranges
- 💾 **Data Export**: Automatically save data to JSON and CSV formats
- 🔄 **Continuous Monitoring**: Run in continuous mode to track stocks over time
- 🎨 **Colorful Display**: Easy-to-read colored output in the terminal
- ⚙️ **Customizable**: Configure stock symbols, refresh intervals, and output settings

## Installation

1. **Clone the repository**:
```bash
git clone https://github.com/WizardOfAus666/SPEEDO.git
cd SPEEDO
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Scrape default stocks (AAPL, GOOGL, MSFT, AMZN, TSLA) once:
```bash
python stock_scraper.py
```

### Scrape Specific Stocks

```bash
python stock_scraper.py -s AAPL MSFT TSLA
```

### Continuous Mode

Run the scraper continuously with automatic refresh:
```bash
python stock_scraper.py -c
```

### Continuous Mode with Custom Stocks

```bash
python stock_scraper.py -c -s NVDA AMD INTC
```

## Configuration

Edit `config.py` to customize the bot's behavior:

```python
# Default stock symbols to track
DEFAULT_STOCKS = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']

# Data refresh interval in seconds (for continuous mode)
REFRESH_INTERVAL = 60

# Save data to files
SAVE_TO_FILE = True
OUTPUT_DIR = './data'

# Display settings
SHOW_COLORS = True
DISPLAY_DETAILED = True
```

## Command Line Options

```
usage: stock_scraper.py [-h] [-s SYMBOLS [SYMBOLS ...]] [-c]

SPEEDO - Stock Scraper Bot

optional arguments:
  -h, --help            show this help message and exit
  -s SYMBOLS [SYMBOLS ...], --symbols SYMBOLS [SYMBOLS ...]
                        Stock symbols to scrape (e.g., AAPL MSFT GOOGL)
  -c, --continuous      Run in continuous mode

Examples:
  python stock_scraper.py                    # Run once with default stocks
  python stock_scraper.py -c                 # Run continuously
  python stock_scraper.py -s AAPL MSFT TSLA  # Scrape specific stocks
  python stock_scraper.py -c -s AAPL GOOGL   # Continuous mode with specific stocks
```

## Output

The scraper displays data in a formatted, color-coded output:

```
======================================================================
Fetching stock data...
======================================================================

Fetching AAPL... ✓
Fetching GOOGL... ✓
Fetching MSFT... ✓

Successfully fetched data for 3 stocks

======================================================================
AAPL - Apple Inc.
======================================================================
Price: $175.43 ▲ $2.15 (+1.24%)

Market Details:
  Previous Close: $173.28
  Open: $174.00
  Day Range: $173.50 - $176.20
  Volume: 45,234,567
  Market Cap: $2,750,000,000,000
  P/E Ratio: 28.45
  52 Week Range: $124.17 - $198.23
======================================================================
```

### Data Files

When `SAVE_TO_FILE` is enabled, data is saved to:
- `./data/stock_data_YYYYMMDD_HHMMSS.json` - JSON format
- `./data/stock_data_YYYYMMDD_HHMMSS.csv` - CSV format

## Requirements

- Python 3.7+
- requests
- beautifulsoup4
- yfinance
- pandas
- colorama
- python-dotenv

## Stock Symbols

Use standard stock ticker symbols:
- **AAPL** - Apple Inc.
- **GOOGL** - Alphabet Inc. (Google)
- **MSFT** - Microsoft Corporation
- **AMZN** - Amazon.com Inc.
- **TSLA** - Tesla Inc.
- **NVDA** - NVIDIA Corporation
- **META** - Meta Platforms Inc. (Facebook)
- And many more...

## Troubleshooting

**Issue**: Module not found error
```bash
pip install -r requirements.txt
```

**Issue**: No data returned for a symbol
- Verify the stock symbol is correct
- Check your internet connection
- The symbol might be delisted or not available on Yahoo Finance

**Issue**: Permission denied when saving files
- Ensure the `./data` directory has write permissions
- Or disable file saving in `config.py`: `SAVE_TO_FILE = False`

## License

This project is open source and available for educational and personal use.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Disclaimer

This tool is for informational purposes only. Do not use it for making financial decisions. Always consult with a financial advisor before making investment decisions.

---

**SPEEDO** - Fast, Reliable Stock Market Data Scraping 🚀

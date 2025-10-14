"""
Configuration file for Stock Scraper Bot
"""

# Default stock symbols to track
DEFAULT_STOCKS = [
    'AAPL',  # Apple
    'GOOGL', # Alphabet (Google)
    'MSFT',  # Microsoft
    'AMZN',  # Amazon
    'TSLA',  # Tesla
]

# Data refresh interval in seconds
REFRESH_INTERVAL = 60

# Output settings
SAVE_TO_FILE = True
OUTPUT_DIR = './data'

# Display settings
SHOW_COLORS = True
DISPLAY_DETAILED = True

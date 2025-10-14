#!/usr/bin/env python3
"""
Stock Scraper Bot - SPEEDO
A powerful stock market data scraper that fetches real-time stock information
"""

import yfinance as yf
import pandas as pd
from datetime import datetime
import os
import json
import time
from colorama import Fore, Style, init
import config

# Initialize colorama
init(autoreset=True)


class StockScraper:
    """Main Stock Scraper class"""
    
    def __init__(self, symbols=None):
        """Initialize the scraper with stock symbols"""
        self.symbols = symbols or config.DEFAULT_STOCKS
        self.data = {}
        
        # Create output directory if it doesn't exist
        if config.SAVE_TO_FILE:
            os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    
    def fetch_stock_data(self, symbol):
        """Fetch data for a single stock symbol"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            
            # Get current price and other metrics
            stock_data = {
                'symbol': symbol,
                'name': info.get('longName', 'N/A'),
                'current_price': info.get('currentPrice', info.get('regularMarketPrice', 'N/A')),
                'previous_close': info.get('previousClose', 'N/A'),
                'open': info.get('open', info.get('regularMarketOpen', 'N/A')),
                'day_high': info.get('dayHigh', info.get('regularMarketDayHigh', 'N/A')),
                'day_low': info.get('dayLow', info.get('regularMarketDayLow', 'N/A')),
                'volume': info.get('volume', info.get('regularMarketVolume', 'N/A')),
                'market_cap': info.get('marketCap', 'N/A'),
                'pe_ratio': info.get('trailingPE', 'N/A'),
                'dividend_yield': info.get('dividendYield', 'N/A'),
                '52_week_high': info.get('fiftyTwoWeekHigh', 'N/A'),
                '52_week_low': info.get('fiftyTwoWeekLow', 'N/A'),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            # Calculate price change
            if stock_data['current_price'] != 'N/A' and stock_data['previous_close'] != 'N/A':
                change = stock_data['current_price'] - stock_data['previous_close']
                change_percent = (change / stock_data['previous_close']) * 100
                stock_data['change'] = round(change, 2)
                stock_data['change_percent'] = round(change_percent, 2)
            else:
                stock_data['change'] = 'N/A'
                stock_data['change_percent'] = 'N/A'
            
            return stock_data
            
        except Exception as e:
            print(f"{Fore.RED}Error fetching data for {symbol}: {str(e)}")
            return None
    
    def fetch_all_stocks(self):
        """Fetch data for all configured stock symbols"""
        print(f"{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}Fetching stock data...")
        print(f"{Fore.CYAN}{'='*70}\n")
        
        for symbol in self.symbols:
            print(f"{Fore.YELLOW}Fetching {symbol}...", end=" ")
            data = self.fetch_stock_data(symbol)
            if data:
                self.data[symbol] = data
                print(f"{Fore.GREEN}✓")
            else:
                print(f"{Fore.RED}✗")
        
        print(f"\n{Fore.GREEN}Successfully fetched data for {len(self.data)} stocks\n")
    
    def display_stock_data(self):
        """Display fetched stock data in a formatted way"""
        if not self.data:
            print(f"{Fore.RED}No data to display!")
            return
        
        for symbol, data in self.data.items():
            self._display_single_stock(data)
    
    def _display_single_stock(self, data):
        """Display data for a single stock"""
        print(f"{Fore.CYAN}{'='*70}")
        print(f"{Fore.WHITE}{Style.BRIGHT}{data['symbol']} - {data['name']}")
        print(f"{Fore.CYAN}{'='*70}")
        
        # Price information
        price = data['current_price']
        change = data['change']
        change_percent = data['change_percent']
        
        if change != 'N/A' and change_percent != 'N/A':
            color = Fore.GREEN if change >= 0 else Fore.RED
            arrow = "▲" if change >= 0 else "▼"
            print(f"{Fore.WHITE}Price: {Style.BRIGHT}${price:.2f} "
                  f"{color}{arrow} ${abs(change):.2f} ({change_percent:+.2f}%)")
        else:
            print(f"{Fore.WHITE}Price: {Style.BRIGHT}${price if price != 'N/A' else 'N/A'}")
        
        # Additional details
        if config.DISPLAY_DETAILED:
            print(f"\n{Fore.YELLOW}Market Details:")
            print(f"  Previous Close: ${data['previous_close']:.2f}" if data['previous_close'] != 'N/A' else "  Previous Close: N/A")
            print(f"  Open: ${data['open']:.2f}" if data['open'] != 'N/A' else "  Open: N/A")
            print(f"  Day Range: ${data['day_low']:.2f} - ${data['day_high']:.2f}" 
                  if data['day_low'] != 'N/A' and data['day_high'] != 'N/A' else "  Day Range: N/A")
            
            if data['volume'] != 'N/A':
                print(f"  Volume: {data['volume']:,}")
            
            if data['market_cap'] != 'N/A':
                print(f"  Market Cap: ${data['market_cap']:,}")
            
            if data['pe_ratio'] != 'N/A':
                print(f"  P/E Ratio: {data['pe_ratio']:.2f}")
            
            if data['52_week_low'] != 'N/A' and data['52_week_high'] != 'N/A':
                print(f"  52 Week Range: ${data['52_week_low']:.2f} - ${data['52_week_high']:.2f}")
        
        print(f"{Fore.CYAN}{'='*70}\n")
    
    def save_to_file(self):
        """Save fetched data to JSON and CSV files"""
        if not self.data:
            print(f"{Fore.RED}No data to save!")
            return
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Save as JSON
        json_file = os.path.join(config.OUTPUT_DIR, f'stock_data_{timestamp}.json')
        with open(json_file, 'w') as f:
            json.dump(self.data, f, indent=4)
        print(f"{Fore.GREEN}Data saved to: {json_file}")
        
        # Save as CSV
        csv_file = os.path.join(config.OUTPUT_DIR, f'stock_data_{timestamp}.csv')
        df = pd.DataFrame.from_dict(self.data, orient='index')
        df.to_csv(csv_file, index=False)
        print(f"{Fore.GREEN}Data saved to: {csv_file}")
    
    def run(self, continuous=False):
        """Run the scraper once or continuously"""
        try:
            if continuous:
                print(f"{Fore.CYAN}{Style.BRIGHT}Stock Scraper Bot - Continuous Mode")
                print(f"{Fore.CYAN}Refresh interval: {config.REFRESH_INTERVAL} seconds")
                print(f"{Fore.YELLOW}Press Ctrl+C to stop\n")
                
                while True:
                    self.fetch_all_stocks()
                    self.display_stock_data()
                    
                    if config.SAVE_TO_FILE:
                        self.save_to_file()
                    
                    print(f"\n{Fore.YELLOW}Waiting {config.REFRESH_INTERVAL} seconds until next refresh...")
                    time.sleep(config.REFRESH_INTERVAL)
            else:
                self.fetch_all_stocks()
                self.display_stock_data()
                
                if config.SAVE_TO_FILE:
                    self.save_to_file()
        
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Scraper stopped by user")
        except Exception as e:
            print(f"\n{Fore.RED}Error: {str(e)}")


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='SPEEDO - Stock Scraper Bot',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python stock_scraper.py                    # Run once with default stocks
  python stock_scraper.py -c                 # Run continuously
  python stock_scraper.py -s AAPL MSFT TSLA  # Scrape specific stocks
  python stock_scraper.py -c -s AAPL GOOGL   # Continuous mode with specific stocks
        """
    )
    
    parser.add_argument('-s', '--symbols', nargs='+', 
                        help='Stock symbols to scrape (e.g., AAPL MSFT GOOGL)')
    parser.add_argument('-c', '--continuous', action='store_true',
                        help='Run in continuous mode')
    
    args = parser.parse_args()
    
    # Use provided symbols or default from config
    symbols = args.symbols if args.symbols else None
    
    # Create and run scraper
    scraper = StockScraper(symbols=symbols)
    scraper.run(continuous=args.continuous)


if __name__ == '__main__':
    main()

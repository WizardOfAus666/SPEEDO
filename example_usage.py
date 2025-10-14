#!/usr/bin/env python3
"""
Example usage of the Stock Scraper Bot
This demonstrates the various features without requiring network access
"""

from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)

def show_example_output():
    """Show example output of the stock scraper"""
    
    print(f"{Fore.CYAN}{Style.BRIGHT}SPEEDO - Stock Scraper Bot Example Output")
    print(f"{Fore.CYAN}{'='*70}\n")
    
    # Example data
    example_stocks = [
        {
            'symbol': 'AAPL',
            'name': 'Apple Inc.',
            'current_price': 175.43,
            'previous_close': 173.28,
            'open': 174.00,
            'day_high': 176.20,
            'day_low': 173.50,
            'volume': 45234567,
            'market_cap': 2750000000000,
            'pe_ratio': 28.45,
            '52_week_high': 198.23,
            '52_week_low': 124.17,
            'change': 2.15,
            'change_percent': 1.24
        },
        {
            'symbol': 'GOOGL',
            'name': 'Alphabet Inc.',
            'current_price': 142.87,
            'previous_close': 141.20,
            'open': 141.50,
            'day_high': 143.50,
            'day_low': 141.10,
            'volume': 32145678,
            'market_cap': 1800000000000,
            'pe_ratio': 26.15,
            '52_week_high': 151.55,
            '52_week_low': 102.21,
            'change': 1.67,
            'change_percent': 1.18
        },
        {
            'symbol': 'MSFT',
            'name': 'Microsoft Corporation',
            'current_price': 378.91,
            'previous_close': 380.45,
            'open': 379.50,
            'day_high': 381.20,
            'day_low': 377.80,
            'volume': 21456789,
            'market_cap': 2820000000000,
            'pe_ratio': 35.67,
            '52_week_high': 384.30,
            '52_week_low': 245.61,
            'change': -1.54,
            'change_percent': -0.40
        }
    ]
    
    print(f"{Fore.CYAN}Fetching stock data...")
    print(f"{Fore.CYAN}{'='*70}\n")
    
    for stock in example_stocks:
        print(f"{Fore.YELLOW}Fetching {stock['symbol']}... {Fore.GREEN}✓")
    
    print(f"\n{Fore.GREEN}Successfully fetched data for {len(example_stocks)} stocks\n")
    
    # Display each stock
    for stock in example_stocks:
        display_stock(stock)
    
    print(f"{Fore.GREEN}Data saved to: ./data/stock_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    print(f"{Fore.GREEN}Data saved to: ./data/stock_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")


def display_stock(data):
    """Display formatted stock data"""
    print(f"{Fore.CYAN}{'='*70}")
    print(f"{Fore.WHITE}{Style.BRIGHT}{data['symbol']} - {data['name']}")
    print(f"{Fore.CYAN}{'='*70}")
    
    # Price information
    change = data['change']
    change_percent = data['change_percent']
    
    color = Fore.GREEN if change >= 0 else Fore.RED
    arrow = "▲" if change >= 0 else "▼"
    print(f"{Fore.WHITE}Price: {Style.BRIGHT}${data['current_price']:.2f} "
          f"{color}{arrow} ${abs(change):.2f} ({change_percent:+.2f}%)")
    
    # Additional details
    print(f"\n{Fore.YELLOW}Market Details:")
    print(f"  Previous Close: ${data['previous_close']:.2f}")
    print(f"  Open: ${data['open']:.2f}")
    print(f"  Day Range: ${data['day_low']:.2f} - ${data['day_high']:.2f}")
    print(f"  Volume: {data['volume']:,}")
    print(f"  Market Cap: ${data['market_cap']:,}")
    print(f"  P/E Ratio: {data['pe_ratio']:.2f}")
    print(f"  52 Week Range: ${data['52_week_low']:.2f} - ${data['52_week_high']:.2f}")
    
    print(f"{Fore.CYAN}{'='*70}\n")


def show_usage_examples():
    """Show usage examples"""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}Usage Examples:")
    print(f"{Fore.CYAN}{'='*70}\n")
    
    examples = [
        ("Run once with default stocks", "python stock_scraper.py"),
        ("Run continuously", "python stock_scraper.py -c"),
        ("Scrape specific stocks", "python stock_scraper.py -s AAPL MSFT TSLA"),
        ("Continuous with specific stocks", "python stock_scraper.py -c -s AAPL GOOGL"),
    ]
    
    for description, command in examples:
        print(f"{Fore.YELLOW}{description}:")
        print(f"{Fore.WHITE}  $ {command}\n")


if __name__ == '__main__':
    print("\n")
    show_example_output()
    show_usage_examples()
    print(f"{Fore.CYAN}{'='*70}")
    print(f"{Fore.GREEN}{Style.BRIGHT}SPEEDO - Fast, Reliable Stock Market Data Scraping 🚀")
    print(f"{Fore.CYAN}{'='*70}\n")

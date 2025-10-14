#!/usr/bin/env python3
"""
Basic tests for the Stock Scraper Bot
"""

import unittest
import os
import sys
from unittest.mock import Mock, patch
import json

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stock_scraper import StockScraper
import config


class TestStockScraper(unittest.TestCase):
    """Test cases for StockScraper class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.scraper = StockScraper(symbols=['TEST'])
    
    def test_initialization(self):
        """Test scraper initialization"""
        self.assertIsNotNone(self.scraper)
        self.assertEqual(self.scraper.symbols, ['TEST'])
        self.assertEqual(self.scraper.data, {})
    
    def test_initialization_with_defaults(self):
        """Test scraper initialization with default stocks"""
        scraper = StockScraper()
        self.assertEqual(scraper.symbols, config.DEFAULT_STOCKS)
    
    def test_output_directory_creation(self):
        """Test that output directory is created"""
        if config.SAVE_TO_FILE:
            self.assertTrue(os.path.exists(config.OUTPUT_DIR))
    
    def test_fetch_stock_data_structure(self):
        """Test the structure of stock data"""
        # Mock the yfinance Ticker
        with patch('yfinance.Ticker') as mock_ticker:
            # Create a mock ticker object
            mock_ticker_instance = Mock()
            mock_ticker.return_value = mock_ticker_instance
            
            # Mock the info property
            mock_ticker_instance.info = {
                'longName': 'Test Company Inc.',
                'currentPrice': 100.0,
                'previousClose': 98.0,
                'open': 99.0,
                'dayHigh': 101.0,
                'dayLow': 97.0,
                'volume': 1000000,
                'marketCap': 1000000000,
                'trailingPE': 15.5,
                'dividendYield': 0.02,
                'fiftyTwoWeekHigh': 120.0,
                'fiftyTwoWeekLow': 80.0
            }
            
            # Fetch data
            data = self.scraper.fetch_stock_data('TEST')
            
            # Verify data structure
            self.assertIsNotNone(data)
            self.assertIn('symbol', data)
            self.assertIn('name', data)
            self.assertIn('current_price', data)
            self.assertIn('previous_close', data)
            self.assertIn('change', data)
            self.assertIn('change_percent', data)
            self.assertIn('timestamp', data)
            
            # Verify calculations
            self.assertEqual(data['symbol'], 'TEST')
            self.assertEqual(data['current_price'], 100.0)
            self.assertEqual(data['change'], 2.0)
            self.assertAlmostEqual(data['change_percent'], 2.04, places=1)
    
    def test_multiple_stocks(self):
        """Test scraping multiple stocks"""
        scraper = StockScraper(symbols=['AAPL', 'GOOGL', 'MSFT'])
        self.assertEqual(len(scraper.symbols), 3)
        self.assertIn('AAPL', scraper.symbols)
        self.assertIn('GOOGL', scraper.symbols)
        self.assertIn('MSFT', scraper.symbols)
    
    def test_config_values(self):
        """Test that config values are accessible"""
        self.assertIsNotNone(config.DEFAULT_STOCKS)
        self.assertIsInstance(config.DEFAULT_STOCKS, list)
        self.assertGreater(len(config.DEFAULT_STOCKS), 0)
        self.assertIsInstance(config.REFRESH_INTERVAL, int)
        self.assertGreater(config.REFRESH_INTERVAL, 0)
    
    def test_display_functions_exist(self):
        """Test that display functions exist"""
        self.assertTrue(hasattr(self.scraper, 'display_stock_data'))
        self.assertTrue(hasattr(self.scraper, '_display_single_stock'))
        self.assertTrue(hasattr(self.scraper, 'save_to_file'))
    
    def test_save_to_file_no_data(self):
        """Test save_to_file with no data"""
        # Should not raise an error
        try:
            self.scraper.save_to_file()
        except Exception as e:
            self.fail(f"save_to_file raised an exception: {e}")


class TestConfig(unittest.TestCase):
    """Test configuration module"""
    
    def test_default_stocks_format(self):
        """Test that default stocks are in correct format"""
        for symbol in config.DEFAULT_STOCKS:
            self.assertIsInstance(symbol, str)
            self.assertEqual(symbol, symbol.upper())
            self.assertGreater(len(symbol), 0)
    
    def test_refresh_interval_valid(self):
        """Test that refresh interval is valid"""
        self.assertIsInstance(config.REFRESH_INTERVAL, int)
        self.assertGreater(config.REFRESH_INTERVAL, 0)
        self.assertLess(config.REFRESH_INTERVAL, 3600)  # Less than 1 hour
    
    def test_boolean_settings(self):
        """Test boolean configuration settings"""
        self.assertIsInstance(config.SAVE_TO_FILE, bool)
        self.assertIsInstance(config.SHOW_COLORS, bool)
        self.assertIsInstance(config.DISPLAY_DETAILED, bool)


def run_tests():
    """Run all tests"""
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestStockScraper))
    suite.addTests(loader.loadTestsFromTestCase(TestConfig))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)

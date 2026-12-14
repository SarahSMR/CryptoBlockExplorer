# test_cryptoblockexplorer.py
"""
Tests for CryptoBlockExplorer module.
"""

import unittest
from cryptoblockexplorer import CryptoBlockExplorer

class TestCryptoBlockExplorer(unittest.TestCase):
    """Test cases for CryptoBlockExplorer class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoBlockExplorer()
        self.assertIsInstance(instance, CryptoBlockExplorer)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoBlockExplorer()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

# test_nftvaultlab.py
"""
Tests for NFTVaultLab module.
"""

import unittest
from nftvaultlab import NFTVaultLab

class TestNFTVaultLab(unittest.TestCase):
    """Test cases for NFTVaultLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTVaultLab()
        self.assertIsInstance(instance, NFTVaultLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTVaultLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

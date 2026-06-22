# test_glitchpillar.py
"""
Tests for GlitchPillar module.
"""

import unittest
from glitchpillar import GlitchPillar

class TestGlitchPillar(unittest.TestCase):
    """Test cases for GlitchPillar class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = GlitchPillar()
        self.assertIsInstance(instance, GlitchPillar)
        
    def test_run_method(self):
        """Test the run method."""
        instance = GlitchPillar()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

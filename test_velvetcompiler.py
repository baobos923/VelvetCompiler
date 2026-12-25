# test_velvetcompiler.py
"""
Tests for VelvetCompiler module.
"""

import unittest
from velvetcompiler import VelvetCompiler

class TestVelvetCompiler(unittest.TestCase):
    """Test cases for VelvetCompiler class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = VelvetCompiler()
        self.assertIsInstance(instance, VelvetCompiler)
        
    def test_run_method(self):
        """Test the run method."""
        instance = VelvetCompiler()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

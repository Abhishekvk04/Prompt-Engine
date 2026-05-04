"""
Unit tests for Ollama client.
"""

import unittest
from src.ollama_client import OllamaClient

class TestOllamaClient(unittest.TestCase):
    """Test suite for OllamaClient."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.client = OllamaClient()
    
    def test_client_initialization(self):
        """Test OllamaClient initialization."""
        self.assertIsNotNone(self.client.endpoint)
        self.assertIsNotNone(self.client.model)
        self.assertEqual(self.client.model, "llama3.1:latest")
    
    def test_health_check_structure(self):
        """Test that health check returns proper tuple structure."""
        is_healthy, message = self.client.check_health()
        self.assertIsInstance(is_healthy, bool)
        self.assertIsInstance(message, str)
    
    def test_model_availability_structure(self):
        """Test that model availability check returns proper tuple structure."""
        is_available, message = self.client.check_model_availability()
        self.assertIsInstance(is_available, bool)
        self.assertIsInstance(message, str)

if __name__ == '__main__':
    unittest.main()

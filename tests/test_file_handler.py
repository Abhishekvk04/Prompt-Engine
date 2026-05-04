"""
Unit tests for file handler.
"""

import unittest
import os
import tempfile
from utils.file_handler import save_prompt_to_txt, _format_export_content

class TestFileHandler(unittest.TestCase):
    """Test suite for file handler."""
    
    def test_format_export_content(self):
        """Test export content formatting."""
        inputs = {
            'task': 'Write a blog post',
            'condition': 'For technical audience',
            'strict_rules': 'Must be 500+ words',
            'target_audience': None,
            'desired_tone': None,
            'output_format': None,
            'constraints': None,
            'examples_context': None,
            'additional_requirements': None
        }
        prompt = "This is a test prompt."
        timestamp = "20240101_120000"
        
        content = _format_export_content(prompt, inputs, timestamp)
        
        self.assertIn("GENERATED PROMPT", content)
        self.assertIn("INPUT PARAMETERS", content)
        self.assertIn("Write a blog post", content)
        self.assertIn("This is a test prompt.", content)
        self.assertIn(timestamp, content)

if __name__ == '__main__':
    unittest.main()

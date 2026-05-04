"""
Unit tests for prompt generator.
"""

import unittest
from src.prompt_generator import validate_inputs, create_summary_stats

class TestPromptGenerator(unittest.TestCase):
    """Test suite for prompt generator utilities."""
    
    def test_validate_inputs_with_valid_data(self):
        """Test validation with complete required inputs."""
        inputs = {
            'task': 'Write a blog post',
            'condition': 'For technical audience',
            'strict_rules': 'Must be 500+ words'
        }
        is_valid, errors = validate_inputs(inputs)
        self.assertTrue(is_valid)
        self.assertEqual(len(errors), 0)
    
    def test_validate_inputs_missing_task(self):
        """Test validation with missing task."""
        inputs = {
            'task': '',
            'condition': 'For technical audience',
            'strict_rules': 'Must be 500+ words'
        }
        is_valid, errors = validate_inputs(inputs)
        self.assertFalse(is_valid)
        self.assertGreater(len(errors), 0)
    
    def test_validate_inputs_missing_condition(self):
        """Test validation with missing condition."""
        inputs = {
            'task': 'Write a blog post',
            'condition': '',
            'strict_rules': 'Must be 500+ words'
        }
        is_valid, errors = validate_inputs(inputs)
        self.assertFalse(is_valid)
        self.assertGreater(len(errors), 0)
    
    def test_validate_inputs_missing_rules(self):
        """Test validation with missing strict rules."""
        inputs = {
            'task': 'Write a blog post',
            'condition': 'For technical audience',
            'strict_rules': ''
        }
        is_valid, errors = validate_inputs(inputs)
        self.assertFalse(is_valid)
        self.assertGreater(len(errors), 0)
    
    def test_create_summary_stats(self):
        """Test summary statistics creation."""
        inputs = {
            'task': 'Write a blog post',
            'condition': 'For technical audience',
            'strict_rules': 'Must be 500+ words',
            'additional_requirements': None
        }
        stats = create_summary_stats(inputs, 45.5)
        
        self.assertIn('model', stats)
        self.assertIn('generation_time', stats)
        self.assertIn('total_input_chars', stats)
        self.assertIn('inputs_provided', stats)

if __name__ == '__main__':
    unittest.main()

#!/usr/bin/env python
"""Manual test suite for Prompt Generator core modules."""

import sys
sys.path.insert(0, '.')

print("=" * 70)
print("PROMPT GENERATOR - MANUAL TEST SUITE")
print("=" * 70)

# Test 1: Configuration
print("\n[TEST 1] Configuration Module")
print("-" * 70)
try:
    from config.settings import OLLAMA_API_ENDPOINT, OLLAMA_MODEL, OUTPUT_DIR
    print(f"✓ Config loaded successfully")
    print(f"  - Model: {OLLAMA_MODEL}")
    print(f"  - Endpoint: {OLLAMA_API_ENDPOINT}")
    print(f"  - Output Dir: {OUTPUT_DIR}")
except Exception as e:
    print(f"✗ Config loading failed: {e}")

# Test 2: Prompt Generator - Validation
print("\n[TEST 2] Prompt Generator - Input Validation")
print("-" * 70)
try:
    from src.prompt_generator import validate_inputs
    
    # Test 2a: Valid inputs
    valid_inputs = {
        'task': 'Write a blog post',
        'condition': 'For technical audience',
        'strict_rules': 'Must be 500+ words'
    }
    is_valid, errors = validate_inputs(valid_inputs)
    print(f"✓ Valid inputs test: {is_valid} (errors: {len(errors)})")
    
    # Test 2b: Missing task
    invalid_inputs = {
        'task': '',
        'condition': 'For technical audience',
        'strict_rules': 'Must be 500+ words'
    }
    is_invalid, errors_invalid = validate_inputs(invalid_inputs)
    print(f"✓ Invalid inputs caught: {not is_invalid} (caught {len(errors_invalid)} error(s))")
    
except Exception as e:
    print(f"✗ Validation test failed: {e}")

# Test 3: Prompt Generator - Building
print("\n[TEST 3] Prompt Generator - Input Building")
print("-" * 70)
try:
    from src.prompt_generator import build_generation_input
    
    inputs = {
        'task': 'Write API documentation',
        'condition': 'For REST API',
        'strict_rules': 'Include examples',
        'target_audience': 'Developers',
        'desired_tone': 'Technical',
        'output_format': 'Sections',
        'constraints': '< 5000 words',
        'examples_context': 'REST API examples',
        'additional_requirements': 'Include code'
    }
    
    system_prompt, user_input = build_generation_input(inputs)
    print(f"✓ Prompt building successful")
    print(f"  - System prompt: {len(system_prompt)} chars")
    print(f"  - User input: {len(user_input)} chars")
    print(f"  - Contains TASK field: {'TASK:' in user_input}")
    print(f"  - Contains CONDITION field: {'CONDITION:' in user_input}")
    
except Exception as e:
    print(f"✗ Prompt building failed: {e}")

# Test 4: File Handler
print("\n[TEST 4] File Handler - Export Formatting")
print("-" * 70)
try:
    from utils.file_handler import _format_export_content
    
    test_inputs = {
        'task': 'Test task',
        'condition': 'Test condition',
        'strict_rules': 'Test rules',
        'target_audience': None,
        'desired_tone': None,
        'output_format': None,
        'constraints': None,
        'examples_context': None,
        'additional_requirements': None
    }
    
    test_prompt = "This is a test prompt content."
    timestamp = "20240421_120000"
    
    exported = _format_export_content(test_prompt, test_inputs, timestamp)
    
    print(f"✓ Export formatting successful")
    print(f"  - Has GENERATED PROMPT header: {'GENERATED PROMPT' in exported}")
    print(f"  - Has INPUT PARAMETERS: {'INPUT PARAMETERS' in exported}")
    print(f"  - Has prompt content: {'This is a test prompt' in exported}")
    print(f"  - Has timestamp: {timestamp in exported}")
    print(f"  - Total length: {len(exported)} chars")
    
except Exception as e:
    print(f"✗ File handler test failed: {e}")

# Test 5: Ollama Client
print("\n[TEST 5] Ollama Client - Health & Availability")
print("-" * 70)
try:
    from src.ollama_client import OllamaClient
    
    client = OllamaClient()
    print(f"✓ OllamaClient initialized")
    print(f"  - Endpoint: {client.endpoint}")
    print(f"  - Model: {client.model}")
    
    # Check health
    is_healthy, health_msg = client.check_health()
    print(f"✓ Health check: {'PASS' if is_healthy else 'FAIL'}")
    print(f"  - Status: {health_msg}")
    
    # Check model
    is_available, model_msg = client.check_model_availability()
    print(f"✓ Model check: {'PASS' if is_available else 'FAIL'}")
    print(f"  - Status: {model_msg}")
    
except Exception as e:
    print(f"✗ Ollama client test failed: {e}")

# Test 6: Logger
print("\n[TEST 6] Logger Module")
print("-" * 70)
try:
    from utils.logger import log_generation_request, log_generation_success
    
    test_inputs = {'task': 'Test task', 'condition': 'Test condition'}
    log_generation_request(test_inputs)
    log_generation_success(15.5)
    print(f"✓ Logger working correctly")
    print(f"  - Logging system initialized")
    
except Exception as e:
    print(f"✗ Logger test failed: {e}")

print("\n" + "=" * 70)
print("TEST SUITE COMPLETED")
print("=" * 70)

#!/usr/bin/env python
"""Integration test - Full prompt generation cycle."""

import sys
import time
sys.path.insert(0, '.')

from src.ollama_client import OllamaClient
from src.prompt_generator import build_generation_input, format_generated_prompt

print("=" * 70)
print("INTEGRATION TEST - FULL GENERATION CYCLE")
print("=" * 70)

# Initialize client with an available model
client = OllamaClient()
client.model = "llama3.2:latest"  # Use available model for testing

print(f"\nUsing Model: {client.model}")
print(f"Endpoint: {client.endpoint}\n")

# Check health
is_healthy, msg = client.check_health()
if not is_healthy:
    print(f"❌ Ollama not available: {msg}")
    sys.exit(1)

print(f"✓ Ollama Status: OK\n")

# Test inputs
test_inputs = {
    'task': 'Create a prompt for writing a technical tutorial',
    'condition': 'For beginner programmers learning Python',
    'strict_rules': 'Must include code examples, clear explanations, and common mistakes to avoid',
    'target_audience': 'Beginner Python developers',
    'desired_tone': 'Friendly but professional',
    'output_format': 'Step-by-step guide with code blocks',
    'constraints': 'Keep it concise (under 2000 words)',
    'examples_context': 'Focus on practical examples with real-world use cases',
    'additional_requirements': 'Include testing best practices, error handling'
}

print("📝 Test Input Parameters:")
print(f"  - Task: {test_inputs['task']}")
print(f"  - Condition: {test_inputs['condition']}")
print(f"  - Rules: {test_inputs['strict_rules']}\n")

# Build generation input
print("🔨 Building generation input...")
system_prompt, user_input = build_generation_input(test_inputs)
print(f"  - System prompt: {len(system_prompt)} chars")
print(f"  - User input: {len(user_input)} chars\n")

# Generate prompt
print("⏳ Generating prompt with Ollama (this may take 20-30 seconds)...\n")
print("-" * 70)

start_time = time.time()
success, generated_text, error, gen_time = client.generate_prompt(system_prompt, user_input)
end_time = time.time()

print("-" * 70)

if success:
    print(f"\n✅ Generation SUCCESSFUL!")
    print(f"  - Time taken: {gen_time:.2f} seconds")
    print(f"  - Output length: {len(generated_text)} chars\n")
    
    # Format the output
    formatted = format_generated_prompt(generated_text)
    
    print("📋 Generated Prompt Preview (first 500 chars):")
    print("-" * 70)
    print(formatted[:500])
    if len(formatted) > 500:
        print("\n... [truncated] ...\n")
        print(formatted[-200:])
    print("-" * 70)
    
    print(f"\n✓ Full prompt length: {len(formatted)} chars")
    
else:
    print(f"\n❌ Generation FAILED!")
    print(f"  - Error: {error}\n")

print("\n" + "=" * 70)
print("INTEGRATION TEST COMPLETED")
print("=" * 70)

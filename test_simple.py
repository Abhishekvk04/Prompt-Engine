#!/usr/bin/env python
"""Test with simpler model and request."""

import sys
import time
sys.path.insert(0, '.')

from src.ollama_client import OllamaClient

print("Testing Ollama with different models...\n")

client = OllamaClient()

# Get available models
print("Step 1: Check available models")
print("-" * 50)
try:
    import requests
    response = requests.get(f"{client.endpoint}/api/tags", timeout=5)
    if response.status_code == 200:
        models = response.json().get('models', [])
        print(f"Available models ({len(models)}):")
        for model in models:
            print(f"  - {model['name']}")
    else:
        print(f"Error: {response.status_code}")
except Exception as e:
    print(f"Error: {e}")

# Try simple generation with gemma
print("\nStep 2: Testing with gemma:2b model")
print("-" * 50)

client.model = "gemma:2b"
print(f"Using: {client.model}")

system_msg = "You are a helpful assistant. Respond concisely."
user_msg = "What is the capital of France? Answer in one sentence."

print(f"\nSystem: {system_msg}")
print(f"User: {user_msg}\n")

print("Generating response... (may take 10-20 seconds)")

start = time.time()
success, response, error, gen_time = client.generate_prompt(system_msg, user_msg)
elapsed = time.time() - start

if success:
    print(f"✅ SUCCESS! Generated in {gen_time:.2f}s (total elapsed: {elapsed:.2f}s)")
    print(f"\nResponse:\n{response}")
else:
    print(f"❌ FAILED: {error}")
    print(f"   Status code or connection issue detected")

print("\n" + "=" * 50)
print("Test completed!")

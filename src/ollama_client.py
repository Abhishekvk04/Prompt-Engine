"""
Ollama API client for the Prompt Generator application.
Handles communication with local Ollama instance.
"""

import requests
import time
from config.settings import OLLAMA_API_ENDPOINT, OLLAMA_MODEL, OLLAMA_TIMEOUT, GENERATION_PARAMS
from utils.logger import log_ollama_health_check, log_generation_error

class OllamaClient:
    """Client for interacting with Ollama API."""
    
    def __init__(self, endpoint=OLLAMA_API_ENDPOINT, model=OLLAMA_MODEL):
        self.endpoint = endpoint
        self.model = model
        self.timeout = OLLAMA_TIMEOUT
    
    def check_health(self):
        """
        Check if Ollama service is running and accessible.
        
        Returns:
            tuple: (is_healthy: bool, message: str)
        """
        try:
            response = requests.get(
                f"{self.endpoint}/api/tags",
                timeout=5
            )
            if response.status_code == 200:
                log_ollama_health_check(True, f"Status: {response.status_code}")
                return True, "Ollama is running and accessible"
            else:
                log_ollama_health_check(False, f"Status: {response.status_code}")
                return False, f"Ollama returned status code {response.status_code}"
        except requests.exceptions.ConnectionError:
            msg = f"Cannot connect to Ollama at {self.endpoint}. Is it running?"
            log_ollama_health_check(False, msg)
            return False, msg
        except requests.exceptions.Timeout:
            msg = "Connection to Ollama timed out"
            log_ollama_health_check(False, msg)
            return False, msg
        except Exception as e:
            msg = f"Error checking Ollama health: {str(e)}"
            log_ollama_health_check(False, msg)
            return False, msg
    
    def check_model_availability(self):
        """
        Check if the specified model is available.
        
        Returns:
            tuple: (is_available: bool, message: str)
        """
        try:
            response = requests.get(
                f"{self.endpoint}/api/tags",
                timeout=5
            )
            if response.status_code == 200:
                models = response.json().get('models', [])
                model_names = [m['name'] for m in models]
                
                if self.model in model_names:
                    return True, f"Model {self.model} is available"
                else:
                    available = ', '.join(model_names) if model_names else "No models"
                    return False, f"Model {self.model} not found. Available: {available}"
            else:
                return False, f"Failed to fetch models. Status: {response.status_code}"
        except Exception as e:
            return False, f"Error checking model availability: {str(e)}"
    
    def generate_prompt(self, system_prompt, user_input):
        """
        Generate a prompt using Ollama with streaming.
        
        Args:
            system_prompt (str): System instructions for the model
            user_input (str): User's input/context for generation
            
        Returns:
            tuple: (success: bool, content: str, error: str)
        """
        try:
            start_time = time.time()
            full_response = ""
            
            response = requests.post(
                f"{self.endpoint}/api/generate",
                json={
                    "model": self.model,
                    "prompt": user_input,
                    "system": system_prompt,
                    "stream": False,
                    "temperature": GENERATION_PARAMS.get("temperature", 0.7),
                    "top_p": GENERATION_PARAMS.get("top_p", 0.9),
                    "top_k": GENERATION_PARAMS.get("top_k", 40),
                },
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                full_response = result.get('response', '')
                generation_time = time.time() - start_time
                return True, full_response, None, generation_time
            else:
                error = f"Ollama returned status code {response.status_code}"
                log_generation_error(error)
                return False, "", error, 0
        
        except requests.exceptions.Timeout:
            error = f"Generation timed out after {self.timeout} seconds"
            log_generation_error(error)
            return False, "", error, 0
        except requests.exceptions.ConnectionError:
            error = f"Cannot connect to Ollama at {self.endpoint}"
            log_generation_error(error)
            return False, "", error, 0
        except Exception as e:
            error = f"Generation error: {str(e)}"
            log_generation_error(error)
            return False, "", error, 0

# Global client instance
_client = None

def get_ollama_client():
    """Get or create the global Ollama client instance."""
    global _client
    if _client is None:
        _client = OllamaClient()
    return _client

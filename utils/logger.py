"""
Logger utility for the Prompt Generator application.
Handles logging for debugging and monitoring.
"""

import logging
import os
from datetime import datetime
from config.settings import DEBUG

# Create logs directory if it doesn't exist
LOGS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

# Configure logger
log_filename = os.path.join(LOGS_DIR, f"prompt_generator_{datetime.now().strftime('%Y%m%d')}.log")
logging.basicConfig(
    level=logging.DEBUG if DEBUG else logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(log_filename),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def log_generation_request(inputs):
    """Log a generation request with user inputs."""
    logger.info(f"Generation request: Task={inputs.get('task', 'N/A')[:50]}...")

def log_generation_success(generation_time):
    """Log successful prompt generation."""
    logger.info(f"Prompt generated successfully in {generation_time:.2f} seconds")

def log_generation_error(error):
    """Log generation errors."""
    logger.error(f"Generation error: {str(error)}", exc_info=True)

def log_ollama_health_check(is_healthy, message=""):
    """Log Ollama health check result."""
    if is_healthy:
        logger.info(f"Ollama health check: OK {message}")
    else:
        logger.error(f"Ollama health check failed: {message}")

def log_file_export(filepath):
    """Log successful file export."""
    logger.info(f"Prompt exported to: {filepath}")

"""
File handler utility for saving and managing generated prompts.
"""

import os
from datetime import datetime
from config.settings import OUTPUT_DIR
from utils.logger import log_file_export

def save_prompt_to_txt(prompt_content, inputs):
    """
    Save generated prompt to a .txt file with metadata.
    
    Args:
        prompt_content (str): The generated prompt text
        inputs (dict): Original user inputs used for generation
        
    Returns:
        str: Path to the saved file
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    task_name = inputs.get('task', 'prompt').replace(' ', '_')[:30]
    filename = f"prompt_{task_name}_{timestamp}.txt"
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    # Format content with metadata
    content = _format_export_content(prompt_content, inputs, timestamp)
    
    # Write to file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    log_file_export(filepath)
    return filepath

def _format_export_content(prompt_content, inputs, timestamp):
    """Format the exported content with metadata."""
    metadata = f"""================================================================================
GENERATED PROMPT
Generated: {timestamp}
================================================================================

INPUT PARAMETERS
----------------
Task: {inputs.get('task', 'N/A')}
Condition: {inputs.get('condition', 'N/A')}
Strict Rules: {inputs.get('strict_rules', 'N/A')}
Target Audience: {inputs.get('target_audience', 'N/A')}
Desired Tone: {inputs.get('desired_tone', 'N/A')}
Expected Output Format: {inputs.get('output_format', 'N/A')}
Constraints: {inputs.get('constraints', 'N/A')}
Examples/Context: {inputs.get('examples_context', 'N/A')}
Additional Requirements: {inputs.get('additional_requirements', 'N/A')}
Auto-fill Used: {inputs.get('autofill_used', 'N/A')}

================================================================================
GENERATED PROMPT
================================================================================

{prompt_content}

================================================================================
End of Prompt
================================================================================
"""
    return metadata

def get_saved_prompts():
    """
    Get a list of all saved prompts in the outputs directory.
    
    Returns:
        list: List of (filename, filepath) tuples sorted by modification time
    """
    if not os.path.exists(OUTPUT_DIR):
        return []
    
    prompts = []
    for filename in os.listdir(OUTPUT_DIR):
        if filename.endswith('.txt'):
            filepath = os.path.join(OUTPUT_DIR, filename)
            prompts.append((filename, filepath))
    
    # Sort by modification time (newest first)
    prompts.sort(key=lambda x: os.path.getmtime(x[1]), reverse=True)
    return prompts

"""
Prompt generator logic for composing user inputs into LLM prompts.
"""

import json
import os
import re
from config.settings import OLLAMA_MODEL

AUTOFILL_FIELDS = [
    "task",
    "condition",
    "strict_rules",
    "target_audience",
    "desired_tone",
    "output_format",
    "constraints",
    "examples_context",
    "additional_requirements",
    "refinement_notes",
]

def build_generation_input(inputs):
    """
    Convert user form inputs into structured input for Ollama.
    
    Args:
        inputs (dict): Dictionary containing all user inputs
        
    Returns:
        str: Formatted input string for the LLM
    """
    # Load the system prompt template
    system_prompt_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "config",
        "system_prompt.txt"
    )
    
    with open(system_prompt_path, 'r', encoding='utf-8') as f:
        system_prompt = f.read()
    
    # Build the user input section
    user_input = f"""
TASK: {inputs.get('task', 'Not specified')}

CONDITION: {inputs.get('condition', 'Not specified')}

STRICT RULES: {inputs.get('strict_rules', 'Not specified')}

TARGET AUDIENCE: {inputs.get('target_audience', 'Not specified')}

DESIRED TONE: {inputs.get('desired_tone', 'Not specified')}

EXPECTED OUTPUT FORMAT: {inputs.get('output_format', 'Not specified')}

CONSTRAINTS: {inputs.get('constraints', 'Not specified')}

EXAMPLES/CONTEXT: {inputs.get('examples_context', 'Not specified')}

ADDITIONAL REQUIREMENTS: {inputs.get('additional_requirements', 'Not specified')}

REFINEMENT NOTES: {inputs.get('refinement_notes', 'Not specified')}
"""
    
    return system_prompt, user_input.strip()

def build_autofill_input(seed_text, existing_inputs=None):
    """
    Build the system and user inputs for AI autofill.

    Args:
        seed_text (str): Short task seed or summary
        existing_inputs (dict): Current user inputs to preserve

    Returns:
        tuple: (system_prompt, user_input)
    """
    autofill_prompt_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "config",
        "autofill_prompt.txt"
    )

    with open(autofill_prompt_path, 'r', encoding='utf-8') as f:
        system_prompt = f.read()

    safe_seed = (seed_text or "").strip()
    safe_existing = {
        k: v for k, v in (existing_inputs or {}).items()
        if k in AUTOFILL_FIELDS and v
    }

    user_input = (
        f"SEED:\n{safe_seed}\n\n"
        f"EXISTING_INPUTS_JSON:\n{json.dumps(safe_existing, ensure_ascii=True)}\n"
    )

    return system_prompt, user_input.strip()

def parse_autofill_response(raw_output):
    """
    Parse the model response into a dict of autofill fields.

    Returns:
        tuple: (success: bool, result: dict, error: str)
    """
    if not raw_output:
        return False, {}, "Empty autofill response"

    text = raw_output.strip()

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            return False, {}, "Autofill response did not contain JSON"
        try:
            data = json.loads(match.group(0))
        except json.JSONDecodeError:
            return False, {}, "Failed to parse autofill JSON"

    if not isinstance(data, dict):
        return False, {}, "Autofill response was not a JSON object"

    result = {}
    for key in AUTOFILL_FIELDS:
        value = data.get(key, "")
        if value is None:
            value = ""
        if not isinstance(value, str):
            value = str(value)
        result[key] = value.strip()

    return True, result, None

def format_generated_prompt(raw_output):
    """
    Clean and format the raw LLM output.
    
    Args:
        raw_output (str): Raw response from Ollama
        
    Returns:
        str: Cleaned and formatted prompt
    """
    # Remove any leading/trailing whitespace
    formatted = raw_output.strip()
    
    # Ensure proper spacing between sections
    formatted = formatted.replace("\n\n\n", "\n\n")
    
    return formatted

def validate_inputs(inputs):
    """
    Validate that required inputs are provided.
    
    Args:
        inputs (dict): User inputs to validate
        
    Returns:
        tuple: (is_valid: bool, error_messages: list)
    """
    errors = []
    
    # Check required fields
    if not inputs.get('task') or not inputs.get('task').strip():
        errors.append("❌ Task is required and cannot be empty")
    
    if not inputs.get('condition') or not inputs.get('condition').strip():
        errors.append("❌ Condition is required and cannot be empty")
    
    if not inputs.get('strict_rules') or not inputs.get('strict_rules').strip():
        errors.append("❌ Strict Rules are required and cannot be empty")
    
    # Check minimum lengths to avoid trivial inputs
    if inputs.get('task') and len(inputs.get('task', '')) < 5:
        errors.append("⚠️ Task should be at least 5 characters long")
    
    if inputs.get('condition') and len(inputs.get('condition', '')) < 5:
        errors.append("⚠️ Condition should be at least 5 characters long")
    
    if inputs.get('strict_rules') and len(inputs.get('strict_rules', '')) < 5:
        errors.append("⚠️ Strict Rules should be at least 5 characters long")
    
    return len(errors) == 0, errors

def create_summary_stats(inputs, generation_time):
    """
    Create summary statistics about the generation.
    
    Args:
        inputs (dict): User inputs
        generation_time (float): Time taken to generate in seconds
        
    Returns:
        dict: Statistics dictionary
    """
    total_input_chars = sum(
        len(str(v)) for v in inputs.values() if v
    )
    
    return {
        "model": OLLAMA_MODEL,
        "generation_time": f"{generation_time:.2f}s",
        "total_input_chars": total_input_chars,
        "inputs_provided": len([v for v in inputs.values() if v])
    }

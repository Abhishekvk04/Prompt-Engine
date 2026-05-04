"""
Main Streamlit application for the Prompt Generator.
"""

import streamlit as st
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from config.settings import APP_TITLE, APP_ICON, DEBUG
from src.ollama_client import get_ollama_client
from src.prompt_generator import (
    build_generation_input,
    build_autofill_input,
    parse_autofill_response,
    format_generated_prompt,
    validate_inputs,
    create_summary_stats
)
from utils.file_handler import save_prompt_to_txt, get_saved_prompts
from utils.logger import log_generation_request, log_generation_success

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title=f"{APP_TITLE}",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap');
    :root {
        --pg-text: #0f172a;
        --pg-muted: #475569;
        --pg-bg: #ffffff;
    }
    .stApp {
        background: radial-gradient(circle at 10% 10%, #f9fafb, #f1f5f9 45%, #eef2f7 100%);
        color: var(--pg-text);
    }
    .block-container {
        padding-top: 2rem;
        max-width: 1200px;
    }
    h1, h2, h3 {
        font-family: "IBM Plex Sans", "Segoe UI", sans-serif;
        letter-spacing: -0.2px;
        color: var(--pg-text) !important;
    }
    .stMarkdown, .stMarkdown * , [data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] * {
        color: var(--pg-text) !important;
    }
    label, label *, [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] * {
        color: var(--pg-text) !important;
    }
    .stTextInput input, .stTextArea textarea, .stSelectbox select, [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {
        color: var(--pg-text) !important;
        background-color: var(--pg-bg) !important;
    }
    ::placeholder {
        color: var(--pg-muted) !important;
        opacity: 1;
    }
    .stSidebar {
        background: #0f172a;
    }
    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label {
        color: #e2e8f0 !important;
    }
    .stSidebar [data-testid="stAlert"] {
        background: #0f2a1f;
        border: 1px solid #1f3f31;
        color: #e2e8f0;
    }
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
    }
    .stButton > button[kind="primary"] {
        background: #ef4444;
        color: #ffffff;
        border: 1px solid #ef4444;
    }
    .stButton > button[kind="primary"]:hover {
        background: #dc2626;
        border-color: #dc2626;
    }
    .stButton > button:not([kind="primary"]) {
        background: #111827;
        color: #f8fafc;
        border: 1px solid #111827;
    }
    .stButton > button:not([kind="primary"]):hover {
        background: #0f172a;
        border-color: #0f172a;
    }
    .stButton > button * {
        color: #f8fafc !important;
    }
    .stButton > button[kind="primary"] * {
        color: #ffffff !important;
    }
    .stDownloadButton > button {
        background: #111827;
        color: #f8fafc !important;
        border: 1px solid #111827;
        border-radius: 10px;
        font-weight: 600;
    }
    .stDownloadButton > button * {
        color: #f8fafc !important;
    }
    .stDownloadButton > button:hover {
        background: #0f172a;
        border-color: #0f172a;
    }
    @media (max-width: 980px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        [data-testid="stHorizontalBlock"] {
            flex-wrap: wrap;
        }
        [data-testid="column"] {
            width: 100% !important;
            flex: 1 1 100% !important;
        }
        .stButton > button {
            width: 100%;
        }
    }
    [data-testid="stHeader"], [data-testid="stToolbar"] {
        background: rgba(15, 23, 42, 0.08);
    }
    [data-testid="stHeader"] * , [data-testid="stToolbar"] * {
        color: #0f172a !important;
        fill: #0f172a !important;
    }
    .card {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 16px 18px;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.08);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title(f"{APP_ICON} {APP_TITLE}")
st.markdown(
    "Generate comprehensive, structured prompts with the help of Ollama AI. "
    "Provide details about your task, and we'll craft a perfect prompt for you."
)

TONE_OPTIONS = [
    "Select...",
    "Professional",
    "Casual",
    "Technical",
    "Creative",
    "Formal",
    "Friendly",
    "Authoritative",
    "Persuasive",
]

FORMAT_OPTIONS = [
    "Select...",
    "Bullet points",
    "Essay/Paragraph",
    "Step-by-step instructions",
    "Code/Technical",
    "JSON structure",
    "Dialogue/Conversation",
    "Mixed format",
]

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

if "generated_prompt" not in st.session_state:
    st.session_state.generated_prompt = None

if "generation_stats" not in st.session_state:
    st.session_state.generation_stats = None

if "saved_filepath" not in st.session_state:
    st.session_state.saved_filepath = None

if "inputs_history" not in st.session_state:
    st.session_state.inputs_history = []

if "autofill_suggestions" not in st.session_state:
    st.session_state.autofill_suggestions = None

if "autofill_used" not in st.session_state:
    st.session_state.autofill_used = False

if "autofill_seed" not in st.session_state:
    st.session_state.autofill_seed = ""

def apply_autofill_suggestions(suggestions):
    """Apply AI suggestions to session state for input widgets."""
    def apply_text(key):
        value = suggestions.get(key, "")
        if value:
            st.session_state[key] = value

    apply_text("task")
    apply_text("condition")
    apply_text("strict_rules")
    apply_text("target_audience")
    apply_text("constraints")
    apply_text("examples_context")
    apply_text("additional_requirements")
    apply_text("refinement_notes")

    tone_value = suggestions.get("desired_tone", "")
    if tone_value:
        if tone_value in TONE_OPTIONS:
            st.session_state["desired_tone_select"] = tone_value
            st.session_state["custom_tone_cb"] = False
            st.session_state["custom_tone_input"] = ""
        else:
            st.session_state["desired_tone_select"] = "Select..."
            st.session_state["custom_tone_cb"] = True
            st.session_state["custom_tone_input"] = tone_value

    format_value = suggestions.get("output_format", "")
    if format_value:
        if format_value in FORMAT_OPTIONS:
            st.session_state["output_format_select"] = format_value
            st.session_state["custom_format_cb"] = False
            st.session_state["custom_format_input"] = ""
        else:
            st.session_state["output_format_select"] = "Select..."
            st.session_state["custom_format_cb"] = True
            st.session_state["custom_format_input"] = format_value

def ensure_required_suggestions(suggestions, seed_text):
    """Ensure required fields are populated even if the model returns blanks."""
    seed = (seed_text or "").strip()
    task_value = suggestions.get("task", "").strip()
    if not task_value:
        task_value = seed or "Define the main task clearly."
    if len(task_value) < 5:
        task_value = f"{task_value} (expanded)"
    suggestions["task"] = task_value

    condition_value = suggestions.get("condition", "").strip()
    if not condition_value:
        condition_value = (
            f"In the context of: {seed}" if seed else "Provide the working context and scenario."
        )
    if len(condition_value) < 5:
        condition_value = f"{condition_value} (details)"
    suggestions["condition"] = condition_value

    rules_value = suggestions.get("strict_rules", "").strip()
    if not rules_value:
        rules_value = (
            "Do not invent facts; Ask clarifying questions when needed; "
            "Keep responses concise and accurate."
        )
    if len(rules_value) < 5:
        rules_value = f"{rules_value} (rules)"
    suggestions["strict_rules"] = rules_value
    return suggestions

# ============================================================================
# SIDEBAR - STATUS & INFORMATION
# ============================================================================

with st.sidebar:
    st.header("📋 Status")
    
    # Check Ollama Health
    client = get_ollama_client()
    is_healthy, health_msg = client.check_health()
    
    if is_healthy:
        st.success(f"✅ {health_msg}")
        
        # Check model availability
        model_available, model_msg = client.check_model_availability()
        if model_available:
            st.success(f"✅ {model_msg}")
        else:
            st.warning(f"⚠️ {model_msg}")
    else:
        st.error(f"❌ {health_msg}")
        st.error(
            "Please ensure Ollama is running:\n\n"
            "```bash\nollama serve\n```"
        )
    
    st.divider()
    
    # Information
    st.header("ℹ️ Information")
    st.markdown(
        """
        **How It Works:**
        1. Fill in the required fields (Task, Condition, Rules)
        2. Add optional context for better results
        3. Click "Generate Prompt"
        4. Review and refine as needed
        5. Download your prompt
        
        **Tips:**
        - Be specific and detailed in your inputs
        - Longer inputs generally produce better prompts
        - You can regenerate as many times as you want
        - All generated prompts are saved with metadata
        """
    )
    
    st.divider()
    
    # History
    st.header("📁 Recent Prompts")
    saved = get_saved_prompts()
    if saved:
        for filename, filepath in saved[:5]:
            if st.button(f"📄 {filename}", key=f"load_{filename}"):
                with open(filepath, 'r', encoding='utf-8') as f:
                    st.success(f"Loaded: {filename}")
    else:
        st.info("No saved prompts yet")
    
    st.divider()
    
    if DEBUG:
        st.header("🔧 Debug")
        st.write(f"Session State Keys: {list(st.session_state.keys())}")

# ============================================================================
# MAIN CONTENT - INPUT FORM
# ============================================================================

st.header("📝 Input Your Requirements")

st.markdown(
    """
    <div class="card">
        <strong>Quick Start</strong><br/>
        Paste a short task summary and let AI suggest the full template fields.
        You can edit everything before generating.
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns([2, 1])
with col1:
    autofill_seed = st.text_area(
        "Quick task summary (seed)",
        placeholder="Example: Create a hiring rubric for junior frontend engineers...",
        height=80,
        key="autofill_seed"
    )

with col2:
    st.info(
        "Tip: A single sentence is enough.\n\n"
        "AI will propose required + optional fields."
    )

autofill_col1, autofill_col2, autofill_col3 = st.columns([1, 1, 2])
with autofill_col1:
    autofill_button = st.button(
        "✨ Auto-fill with AI",
        use_container_width=True,
        key="autofill_btn"
    )

with autofill_col2:
    autofill_clear_button = st.button(
        "🧹 Clear suggestions",
        use_container_width=True,
        key="autofill_clear_btn"
    )

if autofill_clear_button:
    st.session_state.autofill_suggestions = None
    st.session_state.autofill_used = False

if autofill_button:
    seed_text = (autofill_seed or "").strip() or (st.session_state.get("task") or "").strip()
    if not seed_text:
        st.warning("Please add a short task summary or fill the Task field first.")
    else:
        is_healthy, health_msg = client.check_health()
        if not is_healthy:
            st.error(f"❌ Cannot auto-fill: {health_msg}")
        else:
            with st.spinner("Thinking through suggested fields..."):
                existing_inputs = {
                    "task": st.session_state.get("task"),
                    "condition": st.session_state.get("condition"),
                    "strict_rules": st.session_state.get("strict_rules"),
                    "target_audience": st.session_state.get("target_audience"),
                    "desired_tone": st.session_state.get("custom_tone_input")
                    if st.session_state.get("custom_tone_cb")
                    else st.session_state.get("desired_tone_select"),
                    "output_format": st.session_state.get("custom_format_input")
                    if st.session_state.get("custom_format_cb")
                    else st.session_state.get("output_format_select"),
                    "constraints": st.session_state.get("constraints"),
                    "examples_context": st.session_state.get("examples_context"),
                    "additional_requirements": st.session_state.get("additional_requirements"),
                    "refinement_notes": st.session_state.get("refinement_notes"),
                }

                system_prompt, user_input = build_autofill_input(seed_text, existing_inputs)
                success, generated_text, error, _ = client.generate_prompt(
                    system_prompt,
                    user_input
                )

                if not success:
                    st.error(f"❌ Auto-fill failed: {error}")
                else:
                    ok, suggestions, parse_error = parse_autofill_response(generated_text)
                    if not ok:
                        st.error(f"❌ Auto-fill parse failed: {parse_error}")
                    else:
                        suggestions = ensure_required_suggestions(suggestions, seed_text)
                        st.session_state.autofill_suggestions = suggestions
                        st.session_state.autofill_used = False

if st.session_state.autofill_suggestions:
    with st.expander("AI suggestions (review before applying)", expanded=True):
        suggestions = st.session_state.autofill_suggestions
        preview_left, preview_right = st.columns(2)

        with preview_left:
            st.write("Task:")
            st.write(suggestions.get("task", ""))
            st.write("Condition:")
            st.write(suggestions.get("condition", ""))
            st.write("Strict rules:")
            st.write(suggestions.get("strict_rules", ""))
            st.write("Target audience:")
            st.write(suggestions.get("target_audience", ""))
            st.write("Desired tone:")
            st.write(suggestions.get("desired_tone", ""))

        with preview_right:
            st.write("Output format:")
            st.write(suggestions.get("output_format", ""))
            st.write("Constraints:")
            st.write(suggestions.get("constraints", ""))
            st.write("Examples/context:")
            st.write(suggestions.get("examples_context", ""))
            st.write("Additional requirements:")
            st.write(suggestions.get("additional_requirements", ""))
            st.write("Refinement notes:")
            st.write(suggestions.get("refinement_notes", ""))

        apply_col1, apply_col2 = st.columns(2)
        with apply_col1:
            if st.button("✅ Apply suggestions", use_container_width=True):
                apply_autofill_suggestions(suggestions)
                st.session_state.autofill_used = True
                st.success("Applied AI suggestions")
        with apply_col2:
            if st.button("❌ Discard", use_container_width=True):
                st.session_state.autofill_suggestions = None
                st.session_state.autofill_used = False

st.divider()

# Required Fields (Column 1)
col1, col2 = st.columns(2)

with col1:
    task = st.text_area(
        "🎯 **Task** (Required)",
        placeholder="What do you want the prompt to accomplish? Be specific.",
        height=100,
        key="task",
        help="This is the main objective"
    )

with col2:
    condition = st.text_area(
        "📍 **Condition** (Required)",
        placeholder="Under what context or scenario? What is the situation?",
        height=100,
        key="condition",
        help="Background and context for the task"
    )

# Required Fields (Column 2)
col1, col2 = st.columns(2)

with col1:
    strict_rules = st.text_area(
        "⚠️ **Strict Rules** (Required)",
        placeholder="What must be done? What must never happen? Hard constraints.",
        height=100,
        key="strict_rules",
        help="Non-negotiable requirements and constraints"
    )

with col2:
    target_audience = st.text_area(
        "👥 **Target Audience** (Optional)",
        placeholder="Who is this prompt for? (e.g., beginners, experts, specific role)",
        height=100,
        key="target_audience",
        help="Helps tailor the prompt to the right audience"
    )

st.divider()

st.subheader("🎨 Tone, Format, and Constraints")

# Optional Fields (Grid Layout)
col1, col2, col3 = st.columns(3)

with col1:
    desired_tone = st.selectbox(
        "**Desired Tone**",
        options=TONE_OPTIONS,
        key="desired_tone_select"
    )
    desired_tone = None if desired_tone == "Select..." else desired_tone
    
    # Add custom tone option
    if st.checkbox("Custom tone?", key="custom_tone_cb"):
        desired_tone = st.text_input("Enter custom tone:", key="custom_tone_input")

with col2:
    output_format = st.selectbox(
        "**Expected Output Format**",
        options=FORMAT_OPTIONS,
        key="output_format_select"
    )
    output_format = None if output_format == "Select..." else output_format
    
    # Add custom format option
    if st.checkbox("Custom format?", key="custom_format_cb"):
        output_format = st.text_input("Enter custom format:", key="custom_format_input")

with col3:
    constraints = st.text_area(
        "**Constraints** (Optional)",
        placeholder="Length limits, scope, limitations, time constraints...",
        height=70,
        key="constraints",
        help="Any additional constraints or limitations"
    )

st.divider()

# Extended Optional Fields
col1, col2 = st.columns(2)

with col1:
    examples_context = st.text_area(
        "📚 **Examples/Context** (Optional)",
        placeholder="Provide examples, reference materials, or background information that helps...",
        height=100,
        key="examples_context",
        help="Examples or context to improve results"
    )

with col2:
    additional_requirements = st.text_area(
        "🔧 **Additional Requirements** (Optional)",
        placeholder="Edge cases, special handling, other important details...",
        height=100,
        key="additional_requirements",
        help="Anything else that's important"
    )

refinement_notes = st.text_area(
    "🔄 **Refinement Notes** (Optional)",
    placeholder="For regeneration: what should we improve or adjust?",
    height=60,
    key="refinement_notes",
    help="Used when regenerating to guide improvements"
)

# ============================================================================
# GENERATION LOGIC
# ============================================================================

col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    generate_button = st.button(
        "🚀 Generate Prompt",
        type="primary",
        use_container_width=True,
        key="generate_btn"
    )

with col2:
    regenerate_button = st.button(
        "🔄 Regenerate",
        use_container_width=True,
        key="regenerate_btn",
        disabled=(st.session_state.generated_prompt is None)
    )

with col3:
    clear_button = st.button(
        "🗑️ Clear All",
        use_container_width=True,
        key="clear_btn"
    )

# ============================================================================
# HANDLE BUTTON CLICKS
# ============================================================================

if clear_button:
    st.session_state.generated_prompt = None
    st.session_state.generation_stats = None
    st.session_state.saved_filepath = None
    st.rerun()

if generate_button or regenerate_button:
    # Collect all inputs
    inputs = {
        'task': task,
        'condition': condition,
        'strict_rules': strict_rules,
        'target_audience': target_audience,
        'desired_tone': desired_tone,
        'output_format': output_format,
        'constraints': constraints,
        'examples_context': examples_context,
        'additional_requirements': additional_requirements,
        'refinement_notes': refinement_notes,
        'autofill_used': st.session_state.autofill_used,
    }
    
    # Validate inputs
    is_valid, error_messages = validate_inputs(inputs)
    
    if not is_valid:
        st.error("⚠️ Please fix the following issues:")
        for error in error_messages:
            st.write(error)
    else:
        # Log generation request
        log_generation_request(inputs)
        
        # Check Ollama health before generation
        is_healthy, health_msg = client.check_health()
        if not is_healthy:
            st.error(f"❌ Cannot generate: {health_msg}")
        else:
            # Begin generation
            # Show wait time warning
            wait_msg = st.warning(
                "⏳ **Generating prompt...**\n\n"
                "⚠️ This may take 30-120 seconds depending on the model:\n"
                "- `gemma:2b`: ~12 seconds\n"
                "- `llama3.2:latest`: ~30-40 seconds\n"
                "- `deepseek-r1:latest`: 3-10 minutes (complex reasoning)\n\n"
                "Please wait...",
                icon="⏱️"
            )
            
            try:
                with st.spinner("Generating (this may take a few minutes)..."):
                    # Build LLM input
                    system_prompt, user_input = build_generation_input(inputs)
                    
                    # Generate prompt
                    success, generated_text, error, gen_time = client.generate_prompt(
                        system_prompt,
                        user_input
                    )
                    
                    if success:
                        # Format and store result
                        formatted_prompt = format_generated_prompt(generated_text)
                        st.session_state.generated_prompt = formatted_prompt
                        st.session_state.generation_stats = create_summary_stats(inputs, gen_time)
                        
                        # Log success
                        log_generation_success(gen_time)
                        wait_msg.empty()  # Clear the wait message
                        st.success(f"✅ Prompt generated successfully in {gen_time:.2f}s")
                    else:
                        wait_msg.empty()  # Clear the wait message
                        st.error(f"❌ Generation failed: {error}")
            
            except Exception as e:
                wait_msg.empty()  # Clear the wait message
                st.error(f"❌ Unexpected error: {str(e)}")

# ============================================================================
# DISPLAY GENERATED PROMPT
# ============================================================================

if st.session_state.generated_prompt:
    st.divider()
    st.header("✨ Generated Prompt")
    
    # Display statistics
    if st.session_state.generation_stats:
        stats = st.session_state.generation_stats
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Model", stats['model'])
        with col2:
            st.metric("Generation Time", stats['generation_time'])
        with col3:
            st.metric("Input Size", f"{stats['total_input_chars']} chars")
        with col4:
            st.metric("Fields Used", stats['inputs_provided'])
    
    st.divider()
    
    # Display the prompt
    st.markdown(
        """
        <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-left: 4px solid #1f77b4;">
        """,
        unsafe_allow_html=True
    )
    st.write(st.session_state.generated_prompt)
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.divider()
    
    # Export options
    st.subheader("💾 Export & Save")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Download button
        download_data = st.session_state.generated_prompt
        st.download_button(
            label="⬇️ Download as .txt",
            data=download_data,
            file_name=f"prompt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col2:
        # Save to outputs directory
        if st.button("💾 Save to Outputs", use_container_width=True):
            try:
                inputs = {
                    'task': task,
                    'condition': condition,
                    'strict_rules': strict_rules,
                    'target_audience': target_audience,
                    'desired_tone': desired_tone,
                    'output_format': output_format,
                    'constraints': constraints,
                    'examples_context': examples_context,
                    'additional_requirements': additional_requirements,
                    'refinement_notes': refinement_notes,
                    'autofill_used': st.session_state.autofill_used,
                }
                filepath = save_prompt_to_txt(st.session_state.generated_prompt, inputs)
                st.success(f"✅ Saved to: {filepath}")
                st.session_state.saved_filepath = filepath
            except Exception as e:
                st.error(f"❌ Save failed: {str(e)}")
    
    # Copy to clipboard
    col1, col2 = st.columns(2)
    with col1:
        st.info("💡 Tip: Use the 'Download as .txt' button to save the complete prompt with metadata!")

# ============================================================================
# FOOTER
# ============================================================================

st.divider()
st.markdown(
    """
    <div style="text-align: center; font-size: 0.85em; color: #666;">
    <p>Prompt Generator powered by Ollama (llama3.1:latest) • 
    <a href="https://github.com" target="_blank">GitHub</a>
    </p>
    </div>
    """,
    unsafe_allow_html=True
)

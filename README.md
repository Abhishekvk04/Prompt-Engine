# Prompt Generator

An intelligent prompt engineering application that guides users through a comprehensive process to create well-structured, detailed prompts using local Ollama language models (llama3.1:latest).

## Features

✨ **Comprehensive Input Form** — Collect task, conditions, rules, audience, tone, format, constraints, and examples
🤖 **AI-Powered Generation** — Ollama llama3.1:latest generates detailed, structured prompts
🔄 **Iterative Refinement** — Modify inputs and regenerate until satisfied
💾 **Easy Export** — Save generated prompts as .txt files with metadata
✅ **Health Checks** — Automatically verify Ollama is running before generation
📋 **Detailed Output** — Each prompt includes structure, context, requirements, rules, and quality standards

## Requirements

- **Python 3.8+**
- **Ollama** (running locally on port 11434)
- **llama3.1:latest** model installed in Ollama

## Installation

### 1. Clone/Download the Project
```bash
cd c:\Abhi_Coding_Files\Prompt_project
```

### 2. Install Ollama
Download from [ollama.ai](https://ollama.ai) and install on your system.

### 3. Pull the Model
Open a terminal and run:
```bash
ollama pull llama3.1:latest
```

### 4. Start Ollama
```bash
ollama serve
```
The Ollama API should be available at `http://localhost:11434`

### 5. Set Up Python Environment
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 6. Configure (Optional)
Copy `.env.example` to `.env` and adjust settings if needed:
```bash
cp .env.example .env
```

## Usage

### Run the Application
```bash
streamlit run src/app.py
```

The application will open in your browser at `http://localhost:8501`

### How to Generate a Prompt

1. **Fill the Form**:
   - **Task** (required): What do you want the prompt to accomplish?
   - **Condition** (required): Under what context/scenario?
   - **Strict Rules** (required): What are the hard constraints?
   - **Target Audience**: Who is this for?
   - **Desired Tone**: Professional, casual, technical, creative?
   - **Expected Output Format**: Bullet points, essay, code, JSON, etc.
   - **Constraints**: Length, scope, limitations
   - **Examples/Context**: Background information or examples
   - **Additional Requirements**: Anything else important

2. **Generate**:
   - Click the **"Generate Prompt"** button
   - Wait for Ollama to generate (30-60 seconds typical)
   - The structured prompt will display

3. **Refine**:
   - Modify any input fields
   - Click **"Regenerate"** to create a new prompt with updated inputs
   - Repeat until satisfied

4. **Export**:
   - Click **"Download as .txt"** to save the prompt
   - Files are saved to `outputs/` with timestamp

## Project Structure

```
Prompt_project/
├── src/
│   ├── app.py                 # Main Streamlit application
│   ├── ollama_client.py       # Ollama API integration
│   ├── prompt_generator.py    # Prompt generation logic
│   └── __init__.py
├── config/
│   ├── settings.py            # Configuration settings
│   ├── system_prompt.txt      # LLM system prompt template
│   └── __init__.py
├── utils/
│   ├── file_handler.py        # File export functionality
│   ├── logger.py              # Logging utilities
│   └── __init__.py
├── outputs/                   # Generated prompt files (gitignored)
├── tests/                     # Unit tests
├── requirements.txt           # Python dependencies
├── .env.example               # Example environment variables
├── .gitignore                 # Git ignore patterns
└── README.md                  # This file
```

## Troubleshooting

### "Connection refused" or "Cannot connect to Ollama"
- **Verify Ollama is running**: Open terminal and run `ollama serve`
- **Check endpoint**: Default is `http://localhost:11434`. Verify port 11434 is available.
- **Customize endpoint**: Edit `.env` or `config/settings.py` to change `OLLAMA_API_ENDPOINT`

### Generation is very slow
- This is normal for local LLM inference. First generation typically takes 30-60 seconds.
- Subsequent generations may be cached faster depending on your hardware.
- You can check system resources (CPU/RAM/GPU) to optimize performance.

### "Model not found"
- Ensure llama3.1:latest is installed: `ollama pull llama3.1:latest`
- Verify model is available: `ollama list`

### Generated prompts are not detailed enough
- The quality depends on the system prompt engineering. Edit `config/system_prompt.txt` and refine the instructions.
- Try adjusting generation parameters in `config/settings.py` (temperature, top_p).

## Configuration

Edit `config/settings.py` or `.env` to customize:

```python
OLLAMA_API_ENDPOINT = "http://localhost:11434"  # Ollama API URL
OLLAMA_MODEL = "llama3.1:latest"                # Model to use
OLLAMA_TIMEOUT = 300                            # Timeout in seconds
GENERATION_PARAMS = {
    "temperature": 0.7,  # 0.0-1.0, higher = more creative
    "top_p": 0.9,        # 0.0-1.0, diversity control
    "top_k": 40,         # Filter top K tokens
}
```

## Development

### Running Tests
```bash
pytest tests/
```

### Debug Mode
Set `DEBUG=True` in `.env` or `config/settings.py` for verbose logging.

## Roadmap

- [ ] Support for multiple Ollama models
- [ ] Batch prompt generation
- [ ] Prompt history/versions
- [ ] Custom templates library
- [ ] Export to multiple formats (MD, JSON, PDF)
- [ ] Web API endpoints
- [ ] Prompt performance analytics

## License

MIT License

## Support

For issues or suggestions, please open an issue or contact the development team.

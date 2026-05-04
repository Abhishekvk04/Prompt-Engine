# Quick Setup Guide

## Prerequisites
- **Windows/Mac/Linux** with 4GB+ RAM
- **Python 3.8+** installed
- **Ollama** installed and running

## Step 1: Prepare Ollama

### Install Ollama
1. Download from [ollama.ai](https://ollama.ai)
2. Run the installer for your OS
3. Restart your computer

### Pull the Model
Open a terminal/PowerShell and run:
```bash
ollama pull llama3.1:latest
```

### Start Ollama Service
In a terminal, run:
```bash
ollama serve
```
**Leave this running while you use the Prompt Generator.**

Verify it's working:
```bash
curl http://localhost:11434/api/tags
```

## Step 2: Run Prompt Generator

### Option A: Using Run Script (Easiest)

**On Windows:**
```batch
run.bat
```

**On Mac/Linux:**
```bash
bash run.sh
```

These scripts will:
- Create a Python virtual environment (if needed)
- Install dependencies
- Check for Ollama
- Launch the app

### Option B: Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run src/app.py
```

## Step 3: Access the Application

1. Open your browser to **http://localhost:8501**
2. You should see the Prompt Generator interface
3. Fill in the form and click "Generate Prompt"

## Troubleshooting

### "Connection refused" Error
- Make sure `ollama serve` is running in a separate terminal
- Verify port 11434 is accessible: `curl http://localhost:11434/api/tags`

### "Model not found" Error
- Run `ollama pull llama3.1:latest` to download the model
- Verify with `ollama list`

### Streamlit won't start
- Ensure Python 3.8+ is installed
- Try `pip install --upgrade streamlit`
- Check internet connection for dependency downloads

### Very slow generation
- This is expected for local LLMs. First run takes 30-60 seconds.
- Check CPU/RAM usage; close other resource-heavy apps
- Upgrading to a GPU-capable system will improve performance

## Next Steps

1. **Customize System Prompt**: Edit `config/system_prompt.txt` to improve generation quality
2. **Adjust Settings**: Edit `config/settings.py` or `.env` for different models/endpoints
3. **Run Tests**: Execute `pytest tests/` to verify installation
4. **Review Outputs**: Check the `outputs/` directory for saved prompts

## Key Files

| File | Purpose |
|------|---------|
| `src/app.py` | Main Streamlit UI |
| `src/ollama_client.py` | Ollama API integration |
| `src/prompt_generator.py` | Generation logic |
| `config/settings.py` | Configuration |
| `config/system_prompt.txt` | LLM instructions (customize this!) |
| `.env` | Environment variables |
| `outputs/` | Saved prompt files |

## Support

- **Ollama Docs**: https://github.com/ollama/ollama
- **Streamlit Docs**: https://docs.streamlit.io/
- **Python**: https://docs.python.org/3/

Enjoy prompt generation! 🚀

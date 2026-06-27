# 📧 Task 1: AI-Powered Email Responder

**Optimus Automate Virtual Internship — AI Automation**

## Overview
An intelligent email automation tool built with **Streamlit + Anthropic Claude**. It reads incoming emails, classifies them by intent (Inquiry, Complaint, Support, General), and drafts professional AI-generated replies.

## Features
- ✅ Email intent classification (Inquiry / Complaint / Support / General)
- ✅ Confidence score per classification
- ✅ Key concern extraction
- ✅ Tone-aware reply generation (Professional / Friendly / Formal / Empathetic)
- ✅ Editable draft before download
- ✅ Sample emails for quick demo
- ✅ Session history with stats
- ✅ Download reply as `.txt`

## Tech Stack
| Tool | Purpose |
|------|---------|
| Streamlit | UI framework |
| Anthropic Claude (claude-sonnet-4-6) | LLM for classification & reply generation |
| Python 3.9+ | Backend |

## Setup & Run

```bash
# 1. Clone / enter project folder
cd task1_email_responder

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

## Usage
1. Enter your **Anthropic API key** in the sidebar
2. Fill in your company name and agent name
3. Choose a tone (Professional, Friendly, etc.)
4. Load a sample email or paste your own
5. Click **Analyze & Generate Reply**
6. Edit the draft if needed → Download or copy

## Project Structure
```
task1_email_responder/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Screenshots
> Run `streamlit run app.py` to see the live demo.

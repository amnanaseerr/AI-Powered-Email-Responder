"""
TASK 1: AI-Powered Email Responder
Optimus Automate Virtual Internship
"""

import streamlit as st
import anthropic
import json
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Email Responder",
    page_icon="📧",
    layout="wide"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background: #f0f4f8; }
    .title-block { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: white; padding: 2rem; border-radius: 12px; margin-bottom: 1.5rem; }
    .category-badge { display: inline-block; padding: 4px 14px; border-radius: 20px;
        font-size: 0.8rem; font-weight: 700; letter-spacing: 0.5px; }
    .badge-inquiry { background: #dbeafe; color: #1d4ed8; }
    .badge-complaint { background: #fee2e2; color: #dc2626; }
    .badge-support { background: #d1fae5; color: #059669; }
    .badge-general { background: #f3f4f6; color: #374151; }
    .email-box { background: white; padding: 1.5rem; border-radius: 10px;
        border-left: 4px solid #0f3460; margin: 1rem 0; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
    .reply-box { background: white; padding: 1.5rem; border-radius: 10px;
        border-left: 4px solid #059669; margin: 1rem 0; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
    .metric-card { background: white; padding: 1rem; border-radius: 10px; text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06); }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="title-block">
    <h1 style="margin:0; font-size:2rem;">📧 AI-Powered Email Responder</h1>
    <p style="margin:0.5rem 0 0; opacity:0.8;">Automatically categorize emails & draft intelligent replies using Claude AI</p>
</div>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "draft" not in st.session_state:
    st.session_state.draft = ""
if "category" not in st.session_state:
    st.session_state.category = ""
if "confidence" not in st.session_state:
    st.session_state.confidence = ""

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input("Anthropic API Key", type="password", placeholder="sk-ant-...")
    company_name = st.text_input("Your Company Name", value="TechCorp Solutions")
    agent_name = st.text_input("Support Agent Name", value="Support Team")
    tone = st.selectbox("Reply Tone", ["Professional", "Friendly", "Formal", "Empathetic"])
    
    st.divider()
    st.header("📊 Session Stats")
    total = len(st.session_state.history)
    if total:
        cats = [h["category"] for h in st.session_state.history]
        st.metric("Emails Processed", total)
        for cat in ["Inquiry", "Complaint", "Support", "General"]:
            count = cats.count(cat)
            if count:
                st.write(f"**{cat}:** {count}")
    else:
        st.info("No emails processed yet.")
    
    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.rerun()

# ── Helpers ───────────────────────────────────────────────────────────────────
SAMPLE_EMAILS = {
    "Product Inquiry": "Hi, I'm interested in your premium subscription plan. Can you tell me what features are included and what the pricing looks like? I run a small startup with 5 employees.",
    "Customer Complaint": "I am extremely frustrated! I placed an order 2 weeks ago (Order #45823) and still haven't received it. Every time I call, no one picks up. This is absolutely unacceptable service!",
    "Technical Support": "Hello, I'm having trouble logging into my account. I tried resetting my password but the reset email never arrives. I've checked my spam folder too. Can you please help?",
    "General Feedback": "Just wanted to say that your product has really improved our team's productivity. The new dashboard is much more intuitive. Keep up the great work!"
}

CATEGORY_COLORS = {
    "Inquiry": "badge-inquiry",
    "Complaint": "badge-complaint",
    "Support": "badge-support",
    "General": "badge-general"
}

def classify_and_reply(email_text: str, sender: str, subject: str,
                        company: str, agent: str, tone: str, api_key: str):
    """Call Claude to classify the email and draft a reply."""
    client = anthropic.Anthropic(api_key=api_key)
    
    prompt = f"""You are an expert email assistant for {company}.

Analyze the following email and:
1. Classify it into exactly ONE category: Inquiry, Complaint, Support, or General
2. Provide a confidence level: High, Medium, or Low
3. Extract the key concern in one sentence
4. Draft a {tone.lower()} reply from {agent}

Email Details:
- From: {sender}
- Subject: {subject}
- Body: {email_text}

Respond ONLY in this exact JSON format (no markdown, no extra text):
{{
  "category": "Inquiry|Complaint|Support|General",
  "confidence": "High|Medium|Low",
  "key_concern": "one sentence summary of the main issue",
  "reply_subject": "Re: {subject}",
  "reply_body": "full email reply text here"
}}"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    
    raw = response.content[0].text.strip()
    # Strip markdown if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw.strip())


# ── Main UI ───────────────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📥 Input Email")
    
    # Sample loader
    sample_choice = st.selectbox("Load a sample email:", ["— none —"] + list(SAMPLE_EMAILS.keys()))
    if sample_choice != "— none —":
        st.session_state["_sample_body"] = SAMPLE_EMAILS[sample_choice]
    
    sender = st.text_input("From (sender email)", value="customer@example.com")
    subject = st.text_input("Subject", value="Question about your services")
    email_body = st.text_area(
        "Email Body",
        value=st.session_state.get("_sample_body", ""),
        height=220,
        placeholder="Paste or type the email content here..."
    )
    
    process_btn = st.button("⚡ Analyze & Generate Reply", type="primary", use_container_width=True)

with col2:
    st.subheader("📤 AI Analysis & Draft Reply")
    
    if process_btn:
        if not api_key:
            st.error("Please enter your Anthropic API key in the sidebar.")
        elif not email_body.strip():
            st.warning("Please enter an email body to analyze.")
        else:
            with st.spinner("Claude is reading the email..."):
                try:
                    result = classify_and_reply(
                        email_body, sender, subject,
                        company_name, agent_name, tone, api_key
                    )
                    st.session_state.draft = result["reply_body"]
                    st.session_state.category = result["category"]
                    st.session_state.confidence = result["confidence"]
                    st.session_state.key_concern = result["key_concern"]
                    st.session_state.reply_subject = result["reply_subject"]
                    
                    # Add to history
                    st.session_state.history.append({
                        "timestamp": datetime.now().strftime("%H:%M:%S"),
                        "sender": sender,
                        "subject": subject,
                        "category": result["category"],
                        "key_concern": result["key_concern"]
                    })
                except json.JSONDecodeError:
                    st.error("Parsing error. Please try again.")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    if st.session_state.draft:
        cat = st.session_state.category
        badge_class = CATEGORY_COLORS.get(cat, "badge-general")
        
        st.markdown(f"""
        <div class="email-box">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem;">
                <strong>Classification</strong>
                <span class="category-badge {badge_class}">{cat}</span>
            </div>
            <div style="margin-top:0.5rem;">
                <small style="color:#6b7280;">Confidence: <strong>{st.session_state.confidence}</strong></small><br>
                <small style="color:#6b7280;">Key concern: {st.session_state.key_concern}</small>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("**📝 Draft Reply:**")
        edited_reply = st.text_area(
            "Edit the draft before sending:",
            value=st.session_state.draft,
            height=280,
            label_visibility="collapsed"
        )
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("♻️ Regenerate", use_container_width=True):
                st.session_state.draft = ""
                st.rerun()
        with c2:
            st.download_button(
                "⬇️ Download Reply",
                data=f"Subject: {st.session_state.reply_subject}\n\n{edited_reply}",
                file_name="email_reply.txt",
                mime="text/plain",
                use_container_width=True
            )

# ── History Table ─────────────────────────────────────────────────────────────
if st.session_state.history:
    st.divider()
    st.subheader("📋 Email History")
    for i, h in enumerate(reversed(st.session_state.history), 1):
        badge_class = CATEGORY_COLORS.get(h["category"], "badge-general")
        st.markdown(f"""
        <div class="email-box" style="padding: 0.8rem 1.2rem;">
            <div style="display:flex; justify-content:space-between;">
                <span><strong>{h['sender']}</strong> — {h['subject']}</span>
                <span class="category-badge {badge_class}">{h['category']}</span>
            </div>
            <small style="color:#9ca3af;">{h['timestamp']} · {h['key_concern']}</small>
        </div>
        """, unsafe_allow_html=True)

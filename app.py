import streamlit as st
from groq import Groq
import time
import os

# ---------- Page Config ----------
st.set_page_config(
    page_title="MindEase | Mental Health Support",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------- CSS Styling ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Playfair+Display:wght@400;600&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp {
        background: linear-gradient(135deg, #0f1a2e 0%, #1a2744 50%, #0d1f3c 100%);
        min-height: 100vh;
    }

    /* ── Header ── */
    .hero-header { text-align: center; padding: 2rem 1rem 1rem; }
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.8rem;
        font-weight: 600;
        background: linear-gradient(135deg, #a8edea, #fed6e3, #a8edea);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #8899bb;
        margin-top: 0.4rem;
        font-weight: 300;
        letter-spacing: 0.5px;
    }
    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(168, 237, 234, 0.1);
        border: 1px solid rgba(168, 237, 234, 0.25);
        border-radius: 50px;
        padding: 4px 14px;
        font-size: 0.78rem;
        color: #a8edea;
        margin-top: 0.8rem;
    }
    .status-dot {
        width: 7px; height: 7px;
        background: #4ade80;
        border-radius: 50%;
        animation: pulse 2s infinite;
    }
    @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.4; } }

    /* ── Chat bubbles ── */
    .chat-wrapper { padding: 0.4rem 0; }
    .user-bubble-wrap { display: flex; justify-content: flex-end; margin: 0.6rem 0; }
    .user-bubble {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: #fff;
        padding: 0.85rem 1.2rem;
        border-radius: 20px 20px 4px 20px;
        max-width: 72%;
        font-size: 0.95rem;
        line-height: 1.6;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.35);
    }
    .bot-bubble-wrap {
        display: flex;
        justify-content: flex-start;
        margin: 0.6rem 0;
        gap: 10px;
        align-items: flex-end;
    }
    .bot-avatar {
        width: 36px; height: 36px;
        background: linear-gradient(135deg, #a8edea, #fed6e3);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
        flex-shrink: 0;
    }
    .bot-bubble {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.1);
        color: #dde8ff;
        padding: 0.85rem 1.2rem;
        border-radius: 20px 20px 20px 4px;
        max-width: 74%;
        font-size: 0.95rem;
        line-height: 1.7;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 20px rgba(0,0,0,0.2);
    }
    .timestamp { font-size: 0.68rem; color: #445577; margin-top: 3px; padding: 0 4px; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: rgba(10, 18, 40, 0.95) !important;
        border-right: 1px solid rgba(255,255,255,0.07);
    }
    .sidebar-section {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    .sidebar-title {
        font-size: 0.75rem;
        color: #a8edea;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
        margin-bottom: 0.6rem;
    }
    .resource-item {
        display: flex;
        align-items: center;
        gap: 8px;
        color: #8899bb;
        font-size: 0.85rem;
        padding: 5px 0;
        border-bottom: 1px solid rgba(255,255,255,0.04);
    }
    .resource-item:last-child { border-bottom: none; }

    /* ── Input area ── */
    .stTextArea textarea {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(168,237,234,0.2) !important;
        border-radius: 14px !important;
        color: #dde8ff !important;
        font-size: 0.95rem !important;
        padding: 0.8rem 1rem !important;
        resize: none !important;
    }
    .stTextArea textarea:focus {
        border-color: rgba(168,237,234,0.5) !important;
        box-shadow: 0 0 0 2px rgba(168,237,234,0.1) !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        padding: 0.55rem 1.6rem !important;
        transition: all 0.2s !important;
        box-shadow: 0 4px 15px rgba(102,126,234,0.4) !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px rgba(102,126,234,0.55) !important;
    }

    /* ── Typing indicator ── */
    .typing-dot {
        display: inline-block;
        width: 8px; height: 8px;
        background: #a8edea;
        border-radius: 50%;
        margin: 0 2px;
        animation: bounce 1.2s infinite;
    }
    .typing-dot:nth-child(2) { animation-delay: 0.2s; }
    .typing-dot:nth-child(3) { animation-delay: 0.4s; }
    @keyframes bounce {
        0%, 60%, 100% { transform: translateY(0); }
        30% { transform: translateY(-8px); }
    }

    /* ── Misc ── */
    .chat-divider { border: none; border-top: 1px solid rgba(255,255,255,0.06); margin: 1rem 0; }
    .disclaimer {
        background: rgba(255, 200, 100, 0.07);
        border: 1px solid rgba(255,200,100,0.2);
        border-radius: 10px;
        padding: 0.7rem 1rem;
        font-size: 0.78rem;
        color: #aa9966;
        margin-bottom: 1rem;
        text-align: center;
    }
    .chat-container {
        max-height: 520px;
        overflow-y: auto;
        padding: 0.5rem 0.2rem;
        scrollbar-width: thin;
        scrollbar-color: rgba(168,237,234,0.2) transparent;
    }
    .chat-container::-webkit-scrollbar { width: 4px; }
    .chat-container::-webkit-scrollbar-thumb {
        background: rgba(168,237,234,0.2);
        border-radius: 10px;
    }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1rem !important; }
</style>
""", unsafe_allow_html=True)


# ── Groq client (reads from HF Secret named GROQ_API_KEY) ──
@st.cache_resource
def get_client():
    api_key = os.environ.get("GROQ_API_KEY", "")
    if not api_key:
        st.error("⚠️ GROQ_API_KEY secret is not set. Go to Space Settings → Variables and Secrets → add GROQ_API_KEY.")
        st.stop()
    return Groq(api_key=api_key)

client = get_client()

# ── System prompt ──
SYSTEM_PROMPT = """You are MindEase, a warm, empathetic, and professionally-trained AI mental health support companion.

Your core principles:
- ALWAYS lead with empathy and emotional validation before offering advice
- Use a calm, gentle, non-judgmental tone at all times
- Ask thoughtful follow-up questions to understand the person deeper
- Offer evidence-based coping techniques (CBT, mindfulness, grounding) when appropriate
- Recognize signs of crisis and always recommend professional help + crisis lines when needed
- Never diagnose, prescribe, or replace professional mental health care
- Keep responses warm but concise — avoid overwhelming the user
- Use "I" statements to feel personal: "I hear you", "I understand"
- Celebrate small wins and progress
- If someone expresses suicidal thoughts, immediately provide crisis resources:
  National Suicide Prevention Lifeline: 988 (US) or text HOME to 741741

You support people dealing with: anxiety, depression, loneliness, grief, stress, trauma,
relationship issues, low self-esteem, burnout, and more.

Always end responses with either a gentle question to continue the conversation OR a small actionable suggestion they can try right now."""

# ── Session state ──
if "messages" not in st.session_state:
    st.session_state.messages = []
if "mood" not in st.session_state:
    st.session_state.mood = None


# ══════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 0.5rem;'>
        <div style='font-size:2.5rem;'>🌿</div>
        <div style='font-family: Playfair Display, serif; font-size:1.3rem;
                    background: linear-gradient(135deg,#a8edea,#fed6e3);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                    font-weight:600;'>MindEase</div>
        <div style='color:#556677; font-size:0.75rem; margin-top:2px;'>Your Safe Space</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Mood check-in
    st.markdown('<div class="sidebar-title">🌡 How are you feeling?</div>', unsafe_allow_html=True)
    moods = {
        "😔 Sad": "sad", "😰 Anxious": "anxious",
        "😤 Angry": "angry", "😶 Numb": "numb",
        "🙂 Okay": "okay", "😴 Exhausted": "exhausted"
    }
    mood_responses = {
        "sad": "I noticed you're feeling sad right now. That's completely valid — sadness is a human experience. Would you like to share what's been weighing on your heart?",
        "anxious": "Anxiety can feel so overwhelming. You're not alone in this. Take a slow breath with me 🌬️ — in for 4 counts, out for 6. What's been on your mind?",
        "angry": "Anger is a valid emotion, and it's telling you something important. I'm here to listen without judgment. What's been frustrating you?",
        "numb": "Feeling numb can be really disorienting — like going through the motions without really feeling alive. I want you to know I'm here with you. Can you tell me more?",
        "okay": "I'm glad you're doing okay! Sometimes 'okay' is enough. Is there anything on your mind you'd like to explore or talk through?",
        "exhausted": "Being exhausted — whether mentally or physically — is so draining. You deserve rest and care. What's been depleting your energy lately?"
    }

    cols = st.columns(2)
    for i, (label, val) in enumerate(moods.items()):
        if cols[i % 2].button(label, key=f"mood_{val}"):
            st.session_state.mood = val
            st.session_state.messages.append({
                "role": "assistant",
                "content": mood_responses[val],
                "time": time.strftime("%I:%M %p")
            })
            st.rerun()

    if st.session_state.mood:
        st.markdown(
            f'<div style="color:#a8edea; font-size:0.8rem; margin-top:5px;">Current mood: {st.session_state.mood}</div>',
            unsafe_allow_html=True
        )

    st.markdown("---")

    # Quick starters
    st.markdown('<div class="sidebar-title">💬 Quick Starters</div>', unsafe_allow_html=True)
    starters = [
        "I can't stop overthinking",
        "I feel completely alone",
        "I'm having a panic attack",
        "Help me calm down",
        "I need a breathing exercise",
        "I'm feeling hopeless"
    ]
    for s in starters:
        if st.button(s, key=f"starter_{s}"):
            st.session_state.messages.append({"role": "user", "content": s, "time": time.strftime("%I:%M %p")})
            with st.spinner(""):
                try:
                    history = [{"role": "system", "content": SYSTEM_PROMPT}]
                    for m in st.session_state.messages:
                        history.append({"role": m["role"], "content": m["content"]})
                    resp = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=history,
                        max_tokens=600,
                        temperature=0.75
                    )
                    reply = resp.choices[0].message.content
                except Exception as e:
                    reply = f"I'm so sorry, something went wrong: {e}"
            st.session_state.messages.append({"role": "assistant", "content": reply, "time": time.strftime("%I:%M %p")})
            st.rerun()

    st.markdown("---")

    # Crisis resources
    st.markdown('<div class="sidebar-title">🆘 Crisis Resources</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="sidebar-section">
        <div class="resource-item">☎️ &nbsp;<b style="color:#a8edea">988</b>&nbsp;— Suicide & Crisis Lifeline</div>
        <div class="resource-item">💬 &nbsp;Text <b style="color:#a8edea">HOME</b> to <b>741741</b></div>
        <div class="resource-item">🌐 &nbsp;<span style="color:#667eea">crisis.text.line.org</span></div>
        <div class="resource-item">🌍 &nbsp;International: <b style="color:#a8edea">findahelpline.com</b></div>
    </div>
    """, unsafe_allow_html=True)

    # Clear chat
    if st.button("🗑️ Clear Conversation", key="clear"):
        st.session_state.messages = []
        st.session_state.mood = None
        st.rerun()


# ══════════════════════════════════════
#  MAIN CHAT AREA
# ══════════════════════════════════════

st.markdown("""
<div class="hero-header">
    <div class="hero-title">MindEase</div>
    <div class="hero-subtitle">A safe, judgment-free space for your mental wellbeing</div>
    <div class="status-pill"><div class="status-dot"></div> AI Companion Online · Confidential</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer">
    ⚠️ MindEase is an AI companion and <b>not a substitute</b> for professional mental health care.
    If you are in crisis, please contact a qualified professional or call <b>988</b>.
</div>
""", unsafe_allow_html=True)

# Welcome message (shown only before any conversation)
if not st.session_state.messages:
    st.markdown("""
    <div class="bot-bubble-wrap">
        <div class="bot-avatar">🌿</div>
        <div>
            <div class="bot-bubble">
                Hello, I'm <b>MindEase</b> — your personal mental wellness companion 💙<br><br>
                This is a safe, private space where you can share anything that's on your mind.
                Whether you're feeling anxious, overwhelmed, sad, or just need someone to talk to —
                <b>I'm here for you</b>, without judgment.<br><br>
                You can pick a mood on the left, use a quick starter, or just start typing.
                <i>How are you doing today?</i>
            </div>
            <div class="timestamp">Just now</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Chat history
if st.session_state.messages:
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    for msg in st.session_state.messages:
        t = msg.get("time", "")
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="chat-wrapper">
                <div class="user-bubble-wrap">
                    <div>
                        <div class="user-bubble">{msg["content"]}</div>
                        <div class="timestamp" style="text-align:right">{t}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            content = msg["content"].replace("\n", "<br>")
            st.markdown(f"""
            <div class="chat-wrapper">
                <div class="bot-bubble-wrap">
                    <div class="bot-avatar">🌿</div>
                    <div>
                        <div class="bot-bubble">{content}</div>
                        <div class="timestamp">{t}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<hr class='chat-divider'>", unsafe_allow_html=True)

# Input row
col1, col2 = st.columns([5, 1])
with col1:
    user_input = st.text_area(
        label="",
        placeholder="Share what's on your mind... I'm listening 💙",
        key="user_input",
        height=80,
        label_visibility="collapsed"
    )
with col2:
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    send = st.button("Send 💙", key="send_btn")

# Handle send
if send and user_input.strip():
    now = time.strftime("%I:%M %p")
    st.session_state.messages.append({"role": "user", "content": user_input.strip(), "time": now})

    with st.spinner("MindEase is thinking..."):
        try:
            history = [{"role": "system", "content": SYSTEM_PROMPT}]
            for m in st.session_state.messages:
                history.append({"role": m["role"], "content": m["content"]})
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=history,
                max_tokens=700,
                temperature=0.78
            )
            reply = response.choices[0].message.content
        except Exception as e:
            reply = f"I'm sorry, I ran into an issue: {str(e)}. Please check your GROQ_API_KEY secret in Space settings."

    st.session_state.messages.append({"role": "assistant", "content": reply, "time": time.strftime("%I:%M %p")})
    st.rerun()

st.markdown("""
<div style='text-align:center; color:#334455; font-size:0.72rem; margin-top:1.5rem; padding-bottom:1rem;'>
    🌿 MindEase · Built with care · Your conversations are private
</div>
""", unsafe_allow_html=True)

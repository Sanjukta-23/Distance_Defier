
import streamlit as st
from datetime import datetime
import zoneinfo  # This tells Python how to calculate world timezones!
import google.genai as genai

# --- Setup Gemini AI ---
# Replace with your API key before deploying!
client = genai.Client(api_key="AIzaSyD-X2MmKyK9xPz7aNgrqnLLcRBfnQuFBvU")

def generate_love_letter(raw_thoughts, tone):
    prompt = f"Turn these messy thoughts into a beautiful, heartfelt love letter for my long-distance boyfriend. The tone should be {tone}. Thoughts: '{raw_thoughts}'. Keep it under 150 words."
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return "Oops! My heart skipped a beat and I couldn't connect to the AI. Try again in a moment! 💖"

def generate_convo_starter():
    prompt = "Give me one deep, fun, or highly specific conversation starter question for a couple in a long-distance relationship. Just the question, nothing else."
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt
        )
        return response.text
    except Exception:
        return "If we could teleport to any restaurant in the world right now for dinner, where are we going?"

# --- Timezone Dictionary ---
# This links the dropdown names to the real geographical time zones
TZ_MAP = {
    "London (GMT/BST)": "Europe/London",
    "New York (EST/EDT)": "America/New_York",
    "Los Angeles (PST/PDT)": "America/Los_Angeles",
    "Tokyo (JST)": "Asia/Tokyo",
    "Sydney (AEST/AEDT)": "Australia/Sydney",
    "Dubai (GST)": "Asia/Dubai",
    "Mumbai (IST)": "Asia/Kolkata",
    "Paris/Berlin (CET)": "Europe/Paris"
}

# --- Page Config ---
st.set_page_config(page_title="Distance✨Defier", page_icon="💌", layout="centered")

# --- Custom CSS ---
st.markdown("""
<style>
    .stApp { background-color: #fff0f5; }
    .main-title { color: #d63384; text-align: center; font-family: 'Georgia', serif; font-size: 3rem; margin-bottom: 0;}
    .sub-title { color: #ff6b6b; text-align: center; font-style: italic; margin-top: 0; margin-bottom: 2rem;}
    .card { background-color: white; padding: 20px; border-radius: 15px; box-shadow: 0 4px 15px rgba(214, 51, 132, 0.1); margin-bottom: 20px; border-top: 4px solid #ffb3c6;}
    .time-box { text-align: center; padding: 15px; background: #ffe4e1; border-radius: 10px; margin: 10px 0;}
    .big-time { font-size: 2.5rem; font-weight: bold; color: #d63384; }
    .stButton>button { width: 100%; border-radius: 20px; background-color: #ffb3c6; color: #d63384; border: none; font-weight: bold;}
    .stButton>button:hover { background-color: #ff99b3; color: white; }
</style>
""", unsafe_allow_html=True)

# --- Session State ---
if 'memories' not in st.session_state:
    st.session_state.memories = []
if 'letters' not in st.session_state:
    st.session_state.letters = []
if 'daily_q' not in st.session_state:
    st.session_state.daily_q = "Click the button below for today's question! 🎲"

# --- Sidebar ---
with st.sidebar:
    st.title("💖 Settings")
    st.write("Personalize your space!")
    your_name = st.text_input("Your Name", "Me")
    his_name = st.text_input("His Name", "Him")
    
    st.divider()
    st.write("🌍 **Time Zones**")
    # Dropdowns now use the real Timezone dictionary we created above
    your_tz_name = st.selectbox("Your Location", list(TZ_MAP.keys()), index=0)
    his_tz_name = st.selectbox("His Location", list(TZ_MAP.keys()), index=1)
    
    st.divider()
    st.write("✈️ **Next Visit**")
    visit_date = st.date_input("When are you meeting next?")

# --- Main App ---
st.markdown('<h1 class="main-title">Distance✨Defier</h1>', unsafe_allow_html=True)
st.markdown(f'<p class="sub-title">Closing the miles between {your_name} & {his_name}</p>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["🌍 Time & Sync", "💬 AI Love Letters", "💌 Our Memory Jar"])

# --- TAB 1: TIME & SYNC ---
with tab1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🕰️ Timezone Sync")
    
    # Calculate the exact real-time in both locations!
    your_real_time = datetime.now(zoneinfo.ZoneInfo(TZ_MAP[your_tz_name]))
    his_real_time = datetime.now(zoneinfo.ZoneInfo(TZ_MAP[his_tz_name]))
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="time-box">
            <h3>{your_name}'s Time</h3>
            <div class="big-time">{your_real_time.strftime("%I:%M %p")}</div>
            <p>{your_tz_name}</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="time-box">
            <h3>{his_name}'s Time</h3>
            <div class="big-time">{his_real_time.strftime("%I:%M %p")}</div>
            <p>{his_tz_name}</p>
        </div>
        """, unsafe_allow_html=True)
        
    # Countdown
    if visit_date:
        days_left = (visit_date - datetime.now().date()).days
        if days_left > 0:
            st.success(f"🎉 **{days_left} days** until you see each other again! The wait is worth it.")
        elif days_left == 0:
            st.balloons()
            st.error("✈️ **TODAY IS THE DAY!** Have the best time together!")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Conversation Starter
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🎲 Daily Conversation Starter")
    st.write("Running out of things to talk about on FaceTime? Let AI pick a fun topic!")
    st.info(f"**{st.session_state.daily_q}**")
    if st.button("Generate New Question ✨"):
        with st.spinner("Thinking..."):
            st.session_state.daily_q = generate_convo_starter()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 2: AI LOVE LETTERS ---
with tab2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("✍️ EchoPen: AI Love Letter Writer")
    st.write("Can't find the right words? Just brain-dump your messy feelings below, pick a vibe, and let the AI write a beautiful message for him.")
    
    raw_text = st.text_area("Dump your messy thoughts here:", placeholder="I miss him so much today, work was hard, I wish he was here to hug me, can't wait for next month...")
    tone = st.select_slider("Pick a Vibe:", options=["Sweet & Simple", "Deeply Romantic", "Funny & Teasing", "Poetic"])
    
    if st.button("✨ Turn into Magic ✨"):
        if raw_text:
            with st.spinner("Writing with love..."):
                letter = generate_love_letter(raw_text, tone)
                st.session_state.letters.insert(0, {"date": datetime.now().strftime("%B %d, %Y"), "text": letter})
                st.success("Draft ready!")
        else:
            st.warning("Write some thoughts first!")
            
    if st.session_state.letters:
        st.markdown("### Your Letters")
        for l in st.session_state.letters:
            st.info(f"*{l['date']}*\n\n{l['text']}")
    st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 3: MEMORY Jar ---
with tab3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🫙 The Digital Memory Jar")
    st.write("Drop in little moments, funny quotes, or reasons why you love him. It builds into a beautiful timeline!")
    
    colA, colB = st.columns([3, 1])
    with colA:
        new_memory = st.text_input("What made you smile today?", placeholder="He fell asleep on FaceTime again 🥺")
    with colB:
        st.write("")
        st.write("")
        if st.button("Drop in Jar 📥"):
            if new_memory:
                st.session_state.memories.insert(0, {"date": datetime.now().strftime("%b %d"), "text": new_memory})
                st.toast("Added to the jar!")
                
    st.divider()
    if not st.session_state.memories:
        st.write("Your jar is empty! Add your first memory above.")
    else:
        for mem in st.session_state.memories:
            st.markdown(f"""
            <div style="padding: 15px; border-left: 4px solid #ffb3c6; background: #fff0f5; margin-bottom: 10px; border-radius: 0 10px 10px 0;">
                <small style="color: #ff6b6b;">{mem['date']}</small><br>
                <b>{mem['text']}</b>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
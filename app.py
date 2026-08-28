"""
Arogya Mitra — Rural Health Assistant
Streamlit front-end for the RAG-based, non-diagnostic health chatbot.

Run with:
    streamlit run app.py

Optional: set a Gemini API key (for real-time, LLM-grounded answers) via
    - Streamlit secrets: .streamlit/secrets.toml -> GEMINI_API_KEY = "..."
    - Environment variable: GEMINI_API_KEY
    - Or paste it into the sidebar at runtime (session-only, never stored)

Without a key, the app runs fully offline using the deterministic,
templated knowledge-base responses — nothing breaks.
"""

import streamlit as st

from engine import build_response, LANG_NAMES
from knowledge_base import EMERGENCY_CONTACTS, DISCLAIMER, KB
from locator import search_facilities

st.set_page_config(
    page_title="Arogya Mitra — Rural Health Assistant",
    page_icon="⚕️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp { background-color: #f5faf8; }
    section[data-testid="stSidebar"] { background-color: #eaf4f0; }
    .emergency-box {
        background-color: #fdecea;
        border-left: 6px solid #d93025;
        padding: 0.9rem 1rem;
        border-radius: 6px;
        margin-bottom: 0.6rem;
    }
    .facility-card {
        background-color: #ffffff;
        border: 1px solid #dbeee6;
        border-radius: 10px;
        padding: 0.8rem 1rem;
        margin-bottom: 0.6rem;
    }
    .app-header {
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .disclaimer-footer {
        color: #5f6b66;
        font-size: 0.85rem;
        border-top: 1px solid #dbeee6;
        padding-top: 0.6rem;
        margin-top: 0.6rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Namaste 🙏 I'm **Arogya Mitra**, a general health information "
                "assistant for rural communities. Tell me what's bothering you "
                "in your own words (English, Hindi, Telugu, and other Indian "
                "languages are fine), and I'll share general guidance and, if "
                "needed, urgent-care advice. I never diagnose or prescribe — "
                "for anything serious, always see a doctor."
            ),
        }
    ]
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

# ---------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------
with st.sidebar:
    st.markdown("## ⚕️ Arogya Mitra")
    st.caption("Rural Health Assistant — general info, not a diagnosis")

    st.markdown("### 🚨 Emergency numbers")
    st.markdown(
        '<div class="emergency-box">' +
        "<br>".join(f"<b>{k}:</b> {v}" for k, v in EMERGENCY_CONTACTS.items()) +
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown("### 🌐 Real-time answers (optional)")
    st.caption(
        "Add a Gemini API key to enable live, LLM-generated answers "
        "grounded in the knowledge base. Without a key, the app still "
        "works fully offline using the built-in knowledge base."
    )
    st.session_state.api_key = st.text_input(
        "Gemini API key", type="password", value=st.session_state.api_key,
        placeholder="Leave blank for offline mode",
    )
    use_llm = st.toggle("Use real-time generation", value=True)

    st.divider()

    st.markdown("### 📍 Find nearby facilities")
    facility_query = st.text_input(
        "Search (e.g. hospital, maternity, emergency)", key="facility_query"
    )
    if st.button("Search facilities", use_container_width=True):
        results = search_facilities(facility_query)
        for f in results:
            st.markdown(
                f"""<div class="facility-card">
                <b>{f['name']}</b> <span style="color:#5f6b66;">({f['type']})</span><br>
                📏 {f['distance_km']} km away &nbsp;|&nbsp; ☎️ {f['phone']}<br>
                <span style="color:#5f6b66;">{f['services']}</span>
                </div>""",
                unsafe_allow_html=True,
            )

    st.divider()
    with st.expander("📚 Topics covered"):
        st.write(", ".join(sorted(e["topic"] for e in KB)))

    st.markdown(f'<div class="disclaimer-footer">{DISCLAIMER}</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------
# Main chat area
# ---------------------------------------------------------------------
st.markdown(
    '<div class="app-header"><h1>⚕️ Arogya Mitra</h1></div>',
    unsafe_allow_html=True,
)
st.caption(
    "A RAG-based, non-diagnostic health information chatbot for rural "
    "communities — retrieval over a curated knowledge base, urgency "
    "detection, and optional real-time grounded generation."
)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

query = st.chat_input("Describe how you're feeling, or ask a health question…")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Checking…"):
            result = build_response(
                query,
                api_key=st.session_state.api_key or None,
                use_llm=use_llm,
            )

        if result["urgent"]:
            st.markdown(
                '<div class="emergency-box">⚠️ <b>This may need urgent care.</b> '
                'See the response below and consider calling an emergency '
                'number in the sidebar.</div>',
                unsafe_allow_html=True,
            )

        st.markdown(result["text"])

        badge_bits = [f"Detected language: {result['language_name']}"]
        if result["matches"]:
            badge_bits.append(
                "Related topics: " + ", ".join(e["topic"] for e, _ in result["matches"])
            )
        badge_bits.append(
            "Answered live by AI (grounded in KB)" if result["generated_by_llm"]
            else "Answered from curated knowledge base (offline mode)"
        )
        st.caption(" · ".join(badge_bits))

    st.session_state.messages.append({"role": "assistant", "content": result["text"]})

"""
🌾 AgroSage — Smart Agriculture Crop Process Explainer Bot
Groq LLaMA 3 + TF-IDF RAG + 5 beautiful gradient themes
"""

import streamlit as st
from groq import Groq
import time, re
from rag_engine import get_rag_instance

# ─── Groq call ────────────────────────────────────────────────────────────────

def call_groq_with_retry(api_key, model_name, prompt, temperature, max_retries=3):
    client = Groq(api_key=api_key)
    for attempt in range(max_retries):
        try:
            res = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=1024,
            )
            return res.choices[0].message.content
        except Exception as e:
            err = str(e)
            m = re.search(r'try again in\s*([\d.]+)s', err, re.IGNORECASE)
            wait = float(m.group(1)) if m else (2 ** attempt) * 3
            if ('429' in err or 'rate_limit' in err.lower()) and attempt < max_retries - 1:
                st.warning(f"⏳ Rate limit — retrying in {wait:.0f}s… ({attempt+1}/{max_retries})")
                time.sleep(wait)
                continue
            if '429' in err or 'rate_limit' in err.lower():
                raise Exception(
                    "**Rate limit hit.** Try:\n"
                    "- 🔄 Switch to `llama-3.1-8b-instant` (fastest RPM)\n"
                    "- ⏳ Wait 60s and retry\n"
                    "- 🔑 New free key at [console.groq.com](https://console.groq.com)"
                )
            raise e

# ─── Page config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="AgroSage",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── 5 Themes ─────────────────────────────────────────────────────────────────

THEMES = {
    "🌿 Forest": {
        "bg":          "#07100A",
        "bg2":         "#0C1A0F",
        "bg3":         "#112016",
        "em":          "#00D97E",
        "em_dim":      "rgba(0,217,126,0.10)",
        "em_glow":     "rgba(0,217,126,0.22)",
        "border_h":    "rgba(0,217,126,0.35)",
        "txt":         "#E8F0EC",
        "txt2":        "#8FA899",
        "txt3":        "#3D5947",
        "amber":       "#FFB830",
        "hdr_grad":    "linear-gradient(135deg, #00D97E 0%, #00A85E 100%)",
        "orb1":        "rgba(0,217,126,0.06)",
        "orb2":        "rgba(0,100,60,0.05)",
        "orb3":        "rgba(0,50,30,0.04)",
        "user_msg":    "linear-gradient(135deg, rgba(0,217,126,0.13), rgba(0,217,126,0.05))",
        "user_border": "rgba(0,217,126,0.20)",
        "avatar_user": "linear-gradient(135deg,#00D97E,#009E5C)",
        "avatar_bot":  "linear-gradient(135deg,#1A3326,#0F2018)",
        "send_fg":     "#07100A",
        "chip_bg":     "rgba(0,217,126,0.07)",
    },
    "🌾 Harvest": {
        "bg":          "#100C00",
        "bg2":         "#1A1300",
        "bg3":         "#211900",
        "em":          "#FFB830",
        "em_dim":      "rgba(255,184,48,0.10)",
        "em_glow":     "rgba(255,184,48,0.25)",
        "border_h":    "rgba(255,184,48,0.40)",
        "txt":         "#F5EDD8",
        "txt2":        "#B09A6A",
        "txt3":        "#5A4820",
        "amber":       "#FF7B00",
        "hdr_grad":    "linear-gradient(135deg, #FFD700 0%, #FFB830 50%, #E07000 100%)",
        "orb1":        "rgba(255,184,48,0.06)",
        "orb2":        "rgba(200,120,0,0.05)",
        "orb3":        "rgba(150,80,0,0.04)",
        "user_msg":    "linear-gradient(135deg, rgba(255,184,48,0.13), rgba(255,184,48,0.05))",
        "user_border": "rgba(255,184,48,0.22)",
        "avatar_user": "linear-gradient(135deg,#FFB830,#E07000)",
        "avatar_bot":  "linear-gradient(135deg,#2A1E00,#1A1300)",
        "send_fg":     "#100C00",
        "chip_bg":     "rgba(255,184,48,0.07)",
    },
    "🌊 Ocean": {
        "bg":          "#030E18",
        "bg2":         "#071525",
        "bg3":         "#0B1D30",
        "em":          "#00C4FF",
        "em_dim":      "rgba(0,196,255,0.10)",
        "em_glow":     "rgba(0,196,255,0.22)",
        "border_h":    "rgba(0,196,255,0.35)",
        "txt":         "#D8EEF8",
        "txt2":        "#6A9BB5",
        "txt3":        "#2A4D63",
        "amber":       "#00E5C8",
        "hdr_grad":    "linear-gradient(135deg, #00E5FF 0%, #00C4FF 40%, #0060D0 100%)",
        "orb1":        "rgba(0,196,255,0.06)",
        "orb2":        "rgba(0,80,180,0.05)",
        "orb3":        "rgba(0,40,120,0.05)",
        "user_msg":    "linear-gradient(135deg, rgba(0,196,255,0.13), rgba(0,196,255,0.05))",
        "user_border": "rgba(0,196,255,0.20)",
        "avatar_user": "linear-gradient(135deg,#00C4FF,#0070C0)",
        "avatar_bot":  "linear-gradient(135deg,#0B2540,#071525)",
        "send_fg":     "#030E18",
        "chip_bg":     "rgba(0,196,255,0.07)",
    },
    "🌅 Sunset": {
        "bg":          "#110608",
        "bg2":         "#1C0A0E",
        "bg3":         "#240F14",
        "em":          "#FF6B6B",
        "em_dim":      "rgba(255,107,107,0.10)",
        "em_glow":     "rgba(255,107,107,0.25)",
        "border_h":    "rgba(255,107,107,0.38)",
        "txt":         "#F8E8E8",
        "txt2":        "#B07878",
        "txt3":        "#6A3040",
        "amber":       "#FF9F43",
        "hdr_grad":    "linear-gradient(135deg, #FF6B6B 0%, #FF4500 50%, #FF9F43 100%)",
        "orb1":        "rgba(255,107,107,0.07)",
        "orb2":        "rgba(200,50,50,0.05)",
        "orb3":        "rgba(255,100,0,0.04)",
        "user_msg":    "linear-gradient(135deg, rgba(255,107,107,0.13), rgba(255,107,107,0.05))",
        "user_border": "rgba(255,107,107,0.22)",
        "avatar_user": "linear-gradient(135deg,#FF6B6B,#E03050)",
        "avatar_bot":  "linear-gradient(135deg,#2A0E14,#1C0A0E)",
        "send_fg":     "#110608",
        "chip_bg":     "rgba(255,107,107,0.07)",
    },
    "🔮 Cosmic": {
        "bg":          "#08060F",
        "bg2":         "#100D1C",
        "bg3":         "#181328",
        "em":          "#A855F7",
        "em_dim":      "rgba(168,85,247,0.10)",
        "em_glow":     "rgba(168,85,247,0.25)",
        "border_h":    "rgba(168,85,247,0.38)",
        "txt":         "#EDE8F8",
        "txt2":        "#8A78B0",
        "txt3":        "#4A3870",
        "amber":       "#F472B6",
        "hdr_grad":    "linear-gradient(135deg, #A855F7 0%, #6366F1 50%, #F472B6 100%)",
        "orb1":        "rgba(168,85,247,0.07)",
        "orb2":        "rgba(99,102,241,0.05)",
        "orb3":        "rgba(244,114,182,0.04)",
        "user_msg":    "linear-gradient(135deg, rgba(168,85,247,0.14), rgba(168,85,247,0.05))",
        "user_border": "rgba(168,85,247,0.22)",
        "avatar_user": "linear-gradient(135deg,#A855F7,#7C3AED)",
        "avatar_bot":  "linear-gradient(135deg,#1E1540,#100D1C)",
        "send_fg":     "#08060F",
        "chip_bg":     "rgba(168,85,247,0.07)",
    },
}

# ─── Session state ────────────────────────────────────────────────────────────

def ss(k, v):
    if k not in st.session_state:
        st.session_state[k] = v

ss("messages",       [])
ss("total_queries",  0)
ss("api_configured", False)
ss("groq_api_key",   "")
ss("theme",          "🌿 Forest")

# ─── Dynamic CSS injection ────────────────────────────────────────────────────

def inject_css(t: dict):
    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Outfit:wght@300;400;500&display=swap');

*, *::before, *::after {{ box-sizing: border-box; }}

:root {{
    --bg:       {t['bg']};
    --bg2:      {t['bg2']};
    --bg3:      {t['bg3']};
    --em:       {t['em']};
    --em-dim:   {t['em_dim']};
    --em-glow:  {t['em_glow']};
    --border:   rgba(255,255,255,0.07);
    --border-h: {t['border_h']};
    --txt:      {t['txt']};
    --txt2:     {t['txt2']};
    --txt3:     {t['txt3']};
    --amber:    {t['amber']};
    --r:        12px;
    --r-sm:     8px;
    --grad:     {t['hdr_grad']};
}}

/* ─── App background + animated orbs ─── */
.stApp {{
    background: var(--bg) !important;
    font-family: 'Outfit', sans-serif !important;
    color: var(--txt) !important;
}}
.stApp::before {{
    content: ''; position: fixed; inset: 0; pointer-events: none; z-index: 0;
    background:
        radial-gradient(ellipse 900px 600px at 10% 15%,  {t['orb1']} 0%, transparent 60%),
        radial-gradient(ellipse 700px 500px at 90% 80%,  {t['orb2']} 0%, transparent 55%),
        radial-gradient(ellipse 800px 400px at 50% 110%, {t['orb3']} 0%, transparent 55%);
    animation: orb-drift 18s ease-in-out infinite alternate;
}}
@keyframes orb-drift {{
    0%   {{ transform: translate(0,0) scale(1); }}
    50%  {{ transform: translate(18px,-12px) scale(1.03); }}
    100% {{ transform: translate(-10px,8px) scale(0.98); }}
}}

#MainMenu, footer, header, .stDeployButton,
[data-testid="stToolbar"], [data-testid="stDecoration"] {{ display: none !important; }}

/* ─── Sidebar ─── */
section[data-testid="stSidebar"] {{
    background: var(--bg2) !important;
    border-right: 1px solid var(--border) !important;
}}
section[data-testid="stSidebar"] > div {{ background: transparent !important; }}

/* ─── Brand ─── */
.brand {{
    display: flex; align-items: center; gap: 12px;
    padding: 4px 0 18px; border-bottom: 1px solid var(--border); margin-bottom: 18px;
}}
.brand-logo {{
    width: 42px; height: 42px; flex-shrink: 0; border-radius: 12px;
    background: var(--grad); display: flex; align-items: center; justify-content: center;
    font-size: 20px; box-shadow: 0 4px 20px var(--em-glow);
}}
.brand-name {{
    font-family: 'Syne', sans-serif; font-size: 1.18rem; font-weight: 700;
    background: var(--grad); -webkit-background-clip: text;
    -webkit-text-fill-color: transparent; background-clip: text;
    letter-spacing: -0.3px; line-height: 1.1;
}}
.brand-tag {{ font-size: 0.64rem; color: var(--txt3); letter-spacing: 0.1em; text-transform: uppercase; margin-top: 1px; }}

.sb-label {{
    font-size: 0.63rem; font-weight: 600; color: var(--txt3);
    letter-spacing: 0.12em; text-transform: uppercase; margin: 0 0 7px;
}}

/* ─── Theme buttons ─── */
.stButton > button {{
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important; color: var(--txt2) !important;
    font-size: 0.78rem !important; font-family: 'Outfit', sans-serif !important;
    font-weight: 400 !important; padding: 7px 10px !important;
    text-align: left !important; transition: all 0.18s ease !important; line-height: 1.4 !important;
}}
.stButton > button:hover {{
    background: var(--em-dim) !important; border-color: var(--border-h) !important;
    color: var(--em) !important; transform: translateX(2px) !important;
}}

/* ─── Inputs ─── */
.stTextInput input {{
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important; color: var(--txt) !important;
    font-family: 'Outfit', sans-serif !important; font-size: 0.86rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}}
.stTextInput input:focus {{
    border-color: var(--em) !important; box-shadow: 0 0 0 3px var(--em-dim) !important;
}}
.stTextInput input::placeholder {{ color: var(--txt3) !important; }}
.stTextInput label {{ display: none !important; }}

div[data-baseweb="select"] > div {{
    background: rgba(255,255,255,0.04) !important; border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important; color: var(--txt) !important;
    font-size: 0.84rem !important; font-family: 'Outfit', sans-serif !important;
}}
div[data-baseweb="select"] > div:hover {{ border-color: var(--border-h) !important; }}
div[data-baseweb="popover"] li {{ background: var(--bg3) !important; color: var(--txt) !important; font-size: 0.83rem !important; }}
div[data-baseweb="popover"] li:hover {{ background: var(--em-dim) !important; color: var(--em) !important; }}
div[data-baseweb="popover"] {{ background: var(--bg3) !important; border: 1px solid var(--border) !important; }}

.stSlider > div > div > div {{ background: var(--grad) !important; }}
.stSlider [data-testid="stThumbValue"] {{ color: var(--em) !important; font-size: 0.74rem !important; }}
.stSlider label {{ font-size: 0.76rem !important; color: var(--txt3) !important; }}

/* ─── Status pills ─── */
.pill-ok {{
    background: var(--em-dim); border: 1px solid var(--border-h);
    color: var(--em); border-radius: 20px; padding: 3px 11px;
    font-size: 0.72rem; font-weight: 500;
    display: inline-flex; align-items: center; gap: 6px;
}}
.pill-off {{
    background: rgba(255,255,255,0.04); border: 1px solid var(--border);
    color: var(--txt3); border-radius: 20px; padding: 3px 11px;
    font-size: 0.72rem; display: inline-flex; align-items: center; gap: 5px;
}}
.dot-pulse {{
    width: 6px; height: 6px; background: var(--em); border-radius: 50%;
    animation: pulse 2s ease-in-out infinite;
}}
@keyframes pulse {{ 0%,100%{{opacity:1;transform:scale(1)}} 50%{{opacity:0.35;transform:scale(0.65)}} }}

.scope-box {{
    background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.06);
    border-left: 2px solid var(--amber); border-radius: var(--r-sm);
    padding: 11px 13px; font-size: 0.75rem; color: var(--txt3); line-height: 1.65;
}}
.scope-box b {{ color: var(--amber); }}

hr {{ border: none !important; border-top: 1px solid var(--border) !important; margin: 12px 0 !important; }}

/* ─── Page header ─── */
.page-hdr {{
    padding: 28px 0 22px; border-bottom: 1px solid var(--border); margin-bottom: 30px; position: relative;
}}
.page-hdr::after {{
    content: ''; position: absolute; bottom: -1px; left: 0;
    width: 100px; height: 2px; background: var(--grad); border-radius: 2px;
}}
.page-h1 {{
    font-family: 'Syne', sans-serif; font-size: 2.0rem; font-weight: 800;
    color: var(--txt); letter-spacing: -0.5px; line-height: 1.1;
}}
.page-h1 .accent {{
    background: var(--grad); -webkit-background-clip: text;
    -webkit-text-fill-color: transparent; background-clip: text;
}}
.meta-row {{ display: flex; align-items: center; gap: 6px; flex-wrap: wrap; margin-top: 10px; }}
.meta-chip {{
    background: rgba(255,255,255,0.04); border: 1px solid var(--border);
    border-radius: 20px; padding: 3px 11px; font-size: 0.71rem; color: var(--txt2);
    display: inline-flex; align-items: center; gap: 5px;
}}

/* ─── Welcome ─── */
.welcome-eyebrow {{
    font-size: 0.68rem; letter-spacing: 0.14em; text-transform: uppercase;
    background: var(--grad); -webkit-background-clip: text;
    -webkit-text-fill-color: transparent; background-clip: text;
    font-weight: 600; margin-bottom: 7px;
}}
.welcome-heading {{
    font-family: 'Syne', sans-serif; font-size: 1.55rem; font-weight: 700;
    color: var(--txt); letter-spacing: -0.3px; margin-bottom: 9px;
}}
.welcome-sub {{
    font-size: 0.87rem; color: var(--txt2); line-height: 1.72;
    max-width: 640px; margin-bottom: 26px;
}}

/* ─── Chat messages ─── */
.stChatMessage {{
    background: transparent !important; border: none !important;
    border-radius: 0 !important; box-shadow: none !important;
    padding: 4px 0 !important; margin-bottom: 4px !important;
}}
.stChatMessage[data-testid*="user"] [data-testid="stChatMessageContent"] {{
    background: {t['user_msg']} !important;
    border: 1px solid {t['user_border']} !important;
    border-radius: 14px 14px 4px 14px !important; padding: 12px 16px !important;
}}
.stChatMessage[data-testid*="assistant"] [data-testid="stChatMessageContent"] {{
    background: rgba(255,255,255,0.025) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px 14px 14px 14px !important; padding: 14px 18px !important;
}}
[data-testid="chatAvatarIcon-user"] {{
    background: {t['avatar_user']} !important; border-radius: 10px !important;
    box-shadow: 0 2px 14px var(--em-glow) !important;
}}
[data-testid="chatAvatarIcon-assistant"] {{
    background: {t['avatar_bot']} !important;
    border: 1px solid var(--border) !important; border-radius: 10px !important;
}}
.stChatMessage p, .stChatMessage li {{
    color: var(--txt) !important; font-size: 0.9rem !important;
    line-height: 1.72 !important; font-family: 'Outfit', sans-serif !important;
}}
.stChatMessage h2, .stChatMessage h3 {{
    font-family: 'Syne', sans-serif !important; font-weight: 700 !important;
    color: var(--txt) !important; margin-top: 16px !important; margin-bottom: 5px !important;
}}
.stChatMessage h2 {{
    font-size: 1.02rem !important;
    background: var(--grad); -webkit-background-clip: text;
    -webkit-text-fill-color: transparent; background-clip: text;
}}
.stChatMessage h3 {{ font-size: 0.93rem !important; }}
.stChatMessage strong {{
    background: var(--grad); -webkit-background-clip: text;
    -webkit-text-fill-color: transparent; background-clip: text; font-weight: 600 !important;
}}
.stChatMessage code {{
    background: var(--em-dim) !important; color: var(--em) !important;
    border-radius: 4px !important; padding: 1px 6px !important; font-size: 0.82em !important;
}}
.stChatMessage ul, .stChatMessage ol {{ padding-left: 18px !important; }}
.stChatMessage li {{ margin-bottom: 3px !important; }}

/* ─── Chat input ─── */
[data-testid="stChatInput"] {{ border-top: 1px solid var(--border) !important; padding-top: 14px !important; }}
[data-testid="stChatInput"] textarea {{
    background: rgba(255,255,255,0.04) !important; border: 1px solid var(--border) !important;
    border-radius: var(--r) !important; color: var(--txt) !important;
    font-family: 'Outfit', sans-serif !important; font-size: 0.9rem !important;
    caret-color: var(--em) !important; transition: border-color 0.2s, box-shadow 0.2s !important;
}}
[data-testid="stChatInput"] textarea:focus {{
    border-color: var(--border-h) !important; box-shadow: 0 0 0 3px var(--em-dim) !important;
}}
[data-testid="stChatInput"] textarea::placeholder {{ color: var(--txt3) !important; }}
[data-testid="stChatInput"] button {{
    background: var(--grad) !important; border-radius: var(--r-sm) !important;
    color: {t['send_fg']} !important; font-weight: 700 !important;
    transition: all 0.18s !important; border: none !important;
}}
[data-testid="stChatInput"] button:hover {{ filter: brightness(1.12) !important; box-shadow: 0 0 20px var(--em-glow) !important; }}

/* ─── Source chips ─── */
.src-row {{ display: flex; flex-wrap: wrap; gap: 6px; padding-top: 2px; }}
.src-chip {{
    display: inline-flex; align-items: center; gap: 5px;
    background: {t['chip_bg']}; border: 1px solid var(--border);
    border-radius: 20px; padding: 3px 10px;
    font-size: 0.71rem; color: var(--txt2); font-family: 'Outfit', sans-serif;
    transition: border-color 0.15s, color 0.15s;
}}
.src-chip:hover {{ border-color: var(--border-h); color: var(--em); }}
.src-dot {{ width: 5px; height: 5px; flex-shrink: 0; border-radius: 50%; background: var(--grad); }}

/* ─── Expander ─── */
.streamlit-expanderHeader {{
    background: rgba(255,255,255,0.025) !important; border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important; color: var(--txt3) !important;
    font-size: 0.75rem !important; font-family: 'Outfit', sans-serif !important;
}}
.streamlit-expanderHeader:hover {{ border-color: var(--border-h) !important; color: var(--em) !important; }}
.streamlit-expanderContent {{
    border: 1px solid var(--border) !important; border-top: none !important;
    border-radius: 0 0 var(--r-sm) var(--r-sm) !important;
    background: var(--bg2) !important; padding: 14px !important;
}}

.stSpinner > div {{ border-top-color: var(--em) !important; }}
.stAlert {{ background: rgba(255,255,255,0.03) !important; border: 1px solid var(--border) !important; border-radius: var(--r-sm) !important; color: var(--txt2) !important; }}

::-webkit-scrollbar {{ width: 5px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: rgba(255,255,255,0.07); border-radius: 3px; }}
::-webkit-scrollbar-thumb:hover {{ background: var(--em-dim); }}

.element-container {{ position: relative; z-index: 1; }}
</style>
""", unsafe_allow_html=True)


# ─── Session defaults ─────────────────────────────────────────────────────────

def ss(k, v):
    if k not in st.session_state:
        st.session_state[k] = v

ss("messages",       [])
ss("total_queries",  0)
ss("api_configured", False)
ss("groq_api_key",   "")
ss("theme",          "🌿 Forest")

# ─── RAG ──────────────────────────────────────────────────────────────────────

@st.cache_resource
def init_rag():
    return get_rag_instance()

rag = init_rag()

# ─── Get active theme ─────────────────────────────────────────────────────────

t = THEMES[st.session_state.theme]
inject_css(t)

# ─── SIDEBAR ─────────────────────────────────────────────────────────────────

with st.sidebar:

    st.markdown(f"""
    <div class="brand">
        <div class="brand-logo">🌾</div>
        <div>
            <div class="brand-name">AgroSage</div>
            <div class="brand-tag">Smart Agriculture Bot</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Theme picker ──────────────────────────────────────────────────────────
    st.markdown('<div class="sb-label">🎨 Theme</div>', unsafe_allow_html=True)
    theme_cols = st.columns(5)
    for col, (name, td) in zip(theme_cols, THEMES.items()):
        with col:
            icon = name.split()[0]
            is_active = (st.session_state.theme == name)
            # Inject per-button override for active state
            if is_active:
                st.markdown(f"""
                <style>
                div[data-testid="column"]:nth-child({list(THEMES.keys()).index(name)+1}) .stButton > button {{
                    background: {td['em_dim']} !important;
                    border-color: {td['em']} !important;
                    color: {td['em']} !important;
                    box-shadow: 0 0 10px {td['em_glow']} !important;
                }}
                </style>
                """, unsafe_allow_html=True)
            if st.button(icon, key=f"th_{name}", use_container_width=True, help=name):
                st.session_state.theme = name
                st.rerun()

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── API Key ───────────────────────────────────────────────────────────────
    st.markdown('<div class="sb-label">🔑 Groq API Key</div>', unsafe_allow_html=True)
    api_key = st.text_input("key", type="password", placeholder="gsk_…", label_visibility="collapsed")

    if api_key:
        try:
            Groq(api_key=api_key).models.list()
            st.session_state.api_configured = True
            st.session_state.groq_api_key   = api_key
            st.markdown('<span class="pill-ok"><span class="dot-pulse"></span>Connected</span>', unsafe_allow_html=True)
        except:
            st.session_state.api_configured = False
            st.markdown('<span class="pill-off">✕  Invalid key</span>', unsafe_allow_html=True)
    else:
        st.session_state.api_configured = False
        st.markdown(
            f'<span style="font-size:0.74rem;color:{t["txt3"]};">Free key → '
            f'<a href="https://console.groq.com" target="_blank" '
            f'style="color:{t["em"]};text-decoration:none;">console.groq.com</a></span>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='margin-top:16px'></div>", unsafe_allow_html=True)

    # ── Model ─────────────────────────────────────────────────────────────────
    st.markdown('<div class="sb-label">🤖 Model</div>', unsafe_allow_html=True)
    model_choice = st.selectbox(
        "m",
        ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "llama3-70b-8192", "mixtral-8x7b-32768"],
        format_func=lambda x: {
            "llama-3.3-70b-versatile": "⚡ LLaMA 3.3 70B  Versatile",
            "llama-3.1-8b-instant":    "🚀 LLaMA 3.1 8B   Instant",
            "llama3-70b-8192":         "🧠 LLaMA 3  70B   8K ctx",
            "mixtral-8x7b-32768":      "🔀 Mixtral  8×7B  32K ctx",
        }.get(x, x),
        label_visibility="collapsed",
    )

    st.markdown("<div style='margin-top:8px'></div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="sb-label">Docs (K)</div>', unsafe_allow_html=True)
        top_k = st.slider("docs", 1, 5, 3, label_visibility="collapsed")
    with c2:
        st.markdown('<div class="sb-label">Temp</div>', unsafe_allow_html=True)
        temp = st.slider("temp", 0.0, 1.0, 0.3, 0.1, label_visibility="collapsed")

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Quick questions ───────────────────────────────────────────────────────
    st.markdown('<div class="sb-label">💡 Quick Questions</div>', unsafe_allow_html=True)
    for q in rag.get_example_questions()[:9]:
        if st.button(q, key=f"q_{q}", use_container_width=True):
            st.session_state["pending_query"] = q

    st.markdown("<hr>", unsafe_allow_html=True)

    st.markdown("""
    <div class="scope-box">
        <b>Educational use only</b><br>
        No fertilizer doses · No pesticide protocols<br>No yield predictions or forecasts
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    if st.button("↺  Clear conversation", use_container_width=True):
        st.session_state.messages      = []
        st.session_state.total_queries = 0
        st.rerun()

    st.markdown(
        f'<div style="margin-top:16px;padding-top:12px;border-top:1px solid rgba(255,255,255,0.05);'
        f'font-size:0.65rem;color:{t["txt3"]};text-align:center;line-height:1.9;">'
        f'AgroSage v3.0 &nbsp;·&nbsp; Groq + LLaMA 3<br>'
        f'TF-IDF RAG &nbsp;·&nbsp; 17 knowledge docs</div>',
        unsafe_allow_html=True,
    )

# ─── MAIN ─────────────────────────────────────────────────────────────────────

MODEL_LABEL = {
    "llama-3.3-70b-versatile": "LLaMA 3.3 70B",
    "llama-3.1-8b-instant":    "LLaMA 3.1 8B",
    "llama3-70b-8192":         "LLaMA 3 70B",
    "mixtral-8x7b-32768":      "Mixtral 8×7B",
}
status_html = (
    '<span class="pill-ok"><span class="dot-pulse"></span>Live</span>'
    if st.session_state.api_configured else
    '<span class="pill-off">○  No API key</span>'
)

st.markdown(f"""
<div class="page-hdr">
    <div class="page-h1">Crop Process <span class="accent">Explainer</span></div>
    <div class="meta-row">
        <span class="meta-chip">🤖 {MODEL_LABEL.get(model_choice, model_choice)}</span>
        <span class="meta-chip">📚 17 knowledge docs</span>
        <span class="meta-chip">🎨 {st.session_state.theme}</span>
        <span class="meta-chip">💬 {st.session_state.total_queries} queries</span>
        {status_html}
    </div>
</div>
""", unsafe_allow_html=True)

# ── Welcome ────────────────────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-eyebrow">RAG-Powered · Smart Agriculture · Groq LLaMA 3</div>
    <div class="welcome-heading">What would you like to explore?</div>
    <div class="welcome-sub">
        Ask about crop lifecycles, sowing methods, irrigation cycles, harvesting techniques,
        grain storage, and more — explained clearly for farmers, students, and agri-tech teams.
    </div>
    """, unsafe_allow_html=True)

    TOPICS = [
        ("🌱", "Crop Growth",    "Explain the stages of crop growth from sowing to harvest"),
        ("💧", "Irrigation",     "What is the irrigation cycle and what methods are used?"),
        ("🚜", "Harvesting",     "Explain the harvesting process for cereal crops"),
        ("🏪", "Grain Storage",  "What are basic storage practices for harvested grain?"),
        ("🌾", "Rice Lifecycle", "Explain the complete lifecycle of a rice crop"),
        ("🌽", "Maize Stages",   "What are the vegetative and reproductive stages of maize?"),
        ("♻️", "Crop Rotation",  "How does crop rotation work and what are its benefits?"),
        ("🌸", "Pollination",    "Explain the flowering and pollination stage in crops"),
    ]
    cols = st.columns(4)
    for i, (icon, title, query) in enumerate(TOPICS):
        with cols[i % 4]:
            if st.button(f"{icon}  {title}", key=f"wc_{i}", use_container_width=True):
                st.session_state["pending_query"] = query
    st.markdown("<br>", unsafe_allow_html=True)

# ── Chat history ───────────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("sources"):
            with st.expander(f"📎 {len(msg['sources'])} sources retrieved", expanded=False):
                chips = "".join(
                    f'<span class="src-chip"><span class="src-dot"></span>{s["title"]}</span>'
                    for s in msg["sources"]
                )
                st.markdown(f'<div class="src-row">{chips}</div>', unsafe_allow_html=True)

# ── Input ──────────────────────────────────────────────────────────────────────
pending    = st.session_state.pop("pending_query", None)
user_input = st.chat_input(
    "Ask about crop lifecycle, irrigation, harvesting, storage …",
    disabled=not st.session_state.api_configured,
)
if not st.session_state.api_configured:
    st.markdown(
        f'<p style="font-size:0.78rem;color:{t["txt3"]};text-align:center;padding:6px 0;">'
        '⬅  Enter your free Groq API key in the sidebar to start</p>',
        unsafe_allow_html=True,
    )

query = user_input or pending

# ── Generate ───────────────────────────────────────────────────────────────────
if query and st.session_state.api_configured:
    st.session_state.messages.append({"role": "user", "content": query})
    st.session_state.total_queries += 1

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner(""):
            try:
                context, sources = rag.retrieve_context(query, top_k=top_k)
                if not context:
                    context = "No specific documents matched. Answering from general agricultural knowledge."
                prompt = rag.build_prompt(query, context)
                answer = call_groq_with_retry(
                    st.session_state.groq_api_key, model_choice, prompt, temp
                )
                st.markdown(answer)

                if sources:
                    with st.expander(f"📎 {len(sources)} sources retrieved", expanded=False):
                        chips = "".join(
                            f'<span class="src-chip"><span class="src-dot"></span>{s["title"]}</span>'
                            for s in sources
                        )
                        st.markdown(f'<div class="src-row">{chips}</div>', unsafe_allow_html=True)

                st.session_state.messages.append({
                    "role": "assistant", "content": answer, "sources": sources,
                })

            except Exception as e:
                txt = f"**Error:** {e}"
                st.error(txt)
                st.session_state.messages.append({"role": "assistant", "content": txt, "sources": []})

    st.rerun()

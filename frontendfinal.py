import os
import streamlit as st
from datetime import datetime
from langchain_core.messages import HumanMessage
from main import app

st.set_page_config(
    page_title="AgentFlow AI",
    page_icon="✈️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Sora:wght@600;700&display=swap');
:root{--bg:#070b1a;--panel:#0f1630;--line:#243056;--text:#e8ecff;--muted:#9aa6cc;--violet:#8b5cf6;--cyan:#22d3ee;--grad:linear-gradient(100deg,#7c3aed,#2563eb 55%,#0891b2)}
html,body,.stApp,button,input,textarea{font-family:'Manrope',sans-serif!important}
.stApp{background:radial-gradient(900px 500px at 85% -10%,#2a1a5e66,transparent),radial-gradient(700px 500px at 0 30%,#0b3b5c44,transparent),var(--bg);color:var(--text);color-scheme:dark}
.block-container{max-width:1120px;padding-top:3rem}
h1,h2,h3,.brand,.hero-title{font-family:'Sora',sans-serif!important;color:var(--text)!important}
html{scroll-behavior:smooth}
header[data-testid="stHeader"]{background:transparent}
#MainMenu,footer,[data-testid="stDeployButton"],[data-testid="stDecoration"]{display:none}
.stMarkdown p,.stMarkdown li,.stMarkdown td,.stMarkdown th{color:#d3daf5}
.stMarkdown a{color:var(--cyan)}
.stMarkdown code{background:#18214a;color:#a5f3fc}
.stMarkdown table{display:block;overflow-x:auto;border-collapse:collapse}
.stMarkdown th{background:#1b2450}
.stMarkdown td,.stMarkdown th{border:1px solid var(--line)!important;padding:.5rem .75rem}

section[data-testid="stSidebar"]{background:#0a1024;border-right:1px solid var(--line)}
section[data-testid="stSidebar"] :is(p,span,label){color:var(--muted)}
.brand{font-size:1.3rem;font-weight:700;display:flex;gap:.6rem;align-items:center}
.brand i{width:30px;height:30px;border-radius:9px;background:var(--grad);display:grid;place-items:center;font-style:normal;font-size:.95rem}
.side-title{color:var(--text);font-weight:700;margin:1.2rem 0 .4rem}
.nav a{display:block;padding:.55rem .8rem;border-radius:10px;color:var(--muted)!important;text-decoration:none;border:1px solid transparent;transition:.2s}
.nav a:hover{background:#18214a;border-color:var(--line);color:#fff!important;transform:translateX(3px)}
.side-row{padding:.28rem .2rem;font-size:.85rem;color:var(--muted)}

.hero{border:1px solid var(--line);border-radius:22px;padding:2.4rem;margin-bottom:1.2rem;background:linear-gradient(90deg,#0d1330 30%,#0d133099),url('https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=1400&q=80') center/cover}
.hero-title{font-size:clamp(1.9rem,4vw,2.9rem);line-height:1.15;max-width:620px}
.hero-sub{color:var(--muted);max-width:540px;margin:.6rem 0 1.8rem}
.route{display:flex;justify-content:space-between;position:relative;max-width:640px}
.route:before{content:"";position:absolute;left:5%;right:5%;top:19px;height:2px;background:linear-gradient(90deg,var(--violet),var(--cyan))}
.stop{position:relative;text-align:center;font-size:.8rem;color:var(--muted)}
.stop b{display:grid;place-items:center;width:40px;height:40px;margin:0 auto .4rem;border-radius:50%;background:#101838;border:2px solid var(--violet)}
.stop:last-child b{border-color:var(--cyan);box-shadow:0 0 18px #22d3ee66}

.dest{height:100px;border-radius:14px;overflow:hidden;position:relative;border:1px solid var(--line);margin-bottom:.8rem;transition:.25s}
.dest img{width:100%;height:100%;object-fit:cover;filter:brightness(.6);transition:.4s}
.dest span{position:absolute;left:12px;bottom:8px;color:#fff;font-weight:700}
.dest:hover{transform:translateY(-3px);border-color:var(--cyan)}
.dest:hover img{transform:scale(1.07);filter:brightness(.8)}

.input-label,.sec-head{font-family:'Sora',sans-serif;font-weight:600;color:var(--text);margin:1rem 0 .6rem}
.sec-head{font-size:1.2rem;margin-top:1.8rem}
.stButton button,.stDownloadButton button{background:var(--panel);color:var(--text);border:1px solid var(--line);border-radius:999px;transition:.2s}
.stButton button:hover,.stDownloadButton button:hover{border-color:var(--cyan);color:#fff;transform:translateY(-2px)}
.stButton button[kind="primary"],.stButton button[data-testid="stBaseButton-primary"]{background:var(--grad);border:0;border-radius:14px;padding:.8rem;font-weight:700;box-shadow:0 8px 28px #7c3aed55}
.stButton button p{color:inherit!important}
button:focus-visible,.nav a:focus-visible{outline:2px solid var(--cyan)!important}
.stTextArea [data-baseweb="textarea"],.stTextInput [data-baseweb="input"],.stTextInput [data-baseweb="base-input"]{background:var(--panel)!important;border-color:var(--line)!important;border-radius:12px}
.stTextArea textarea,.stTextInput input{background:transparent!important;color:var(--text)!important;caret-color:var(--cyan)}
.stTextArea textarea::placeholder{color:#6f7ba6}
.stTextArea [data-baseweb="textarea"]:focus-within{border-color:var(--violet)!important;box-shadow:0 0 0 3px #8b5cf633}

[data-testid="stExpander"] details{background:var(--panel);border:1px solid var(--line);border-radius:16px;transition:border-color .2s}
[data-testid="stExpander"] details:hover{border-color:var(--violet)}
[data-testid="stExpander"] summary,[data-testid="stExpander"] summary *{color:var(--text)!important;background:transparent}
[data-testid="stExpander"]:has(.flight_agent) details{border-top:3px solid var(--cyan)}
[data-testid="stExpander"]:has(.hotel_agent) details{border-top:3px solid var(--violet)}
[data-testid="stExpander"]:has(.itinerary_agent) h2,[data-testid="stExpander"]:has(.itinerary_agent) h3{border-left:3px solid var(--cyan);padding-left:.8rem;font-size:1.05rem}
[data-testid="stExpander"]:has(.itinerary_agent) ul{border-left:1px dashed var(--violet);margin-left:.3rem;padding-left:1rem}

.metric-row{display:flex;flex-wrap:wrap;gap:1rem;margin:1.4rem 0}
.metric-box{flex:1;min-width:130px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:1rem 1.2rem}
.metric-val{font:700 1.7rem 'Sora',sans-serif;color:var(--cyan)}
.metric-lbl{color:var(--muted);font-size:.85rem}
.st-key-final_card{background:linear-gradient(var(--panel),var(--panel)) padding-box,var(--grad) border-box;border:1px solid transparent;border-radius:20px;padding:1.6rem;animation:rise .5s ease}
.save-bar{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:.6rem 1rem;color:var(--muted);overflow-wrap:anywhere}
[data-testid="stAlert"] p{color:var(--text)}
@keyframes rise{from{opacity:0;transform:translateY(8px)}}
@media(max-width:640px){.hero{padding:1.4rem}.stop{font-size:.68rem}
[data-testid="stHorizontalBlock"]{flex-direction:row;flex-wrap:wrap}[data-testid="stColumn"]{min-width:calc(50% - 1rem)!important}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div class='brand'><i>✈</i>AgentFlow AI</div>", unsafe_allow_html=True)
    st.markdown("<div class='nav'><a href='#planner' target='_self'>🧭 Trip planner</a><a href='#agents' target='_self'>🤖 Agent results</a><a href='#plan' target='_self'>🗺️ Travel plan</a></div>", unsafe_allow_html=True)
    st.markdown("---")

    thread_id = st.text_input("👤 User ID", value="Rishu_user",
                              help="Your session ID — keeps travel history across queries")

    st.markdown("<div class='side-title'>Powered by</div>", unsafe_allow_html=True)
    for tech in ["🔗 LangGraph", "🧠 Groq · LLaMA 3.3 70B", "🐘 PostgreSQL", "🔍 Tavily Search", "✈️ AviationStack"]:
        st.markdown(f"<div class='side-row'>{tech}</div>", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div id="planner" class="hero">
<div class="hero-title">Your whole trip, planned by four AI agents</div>
<div class="hero-sub">Describe where you want to go. AgentFlow AI finds flights and hotels, builds the itinerary and writes your final plan.</div>
<div class="route"><div class="stop"><b>✈️</b>Flights</div><div class="stop"><b>🏨</b>Hotels</div><div class="stop"><b>🗓️</b>Itinerary</div><div class="stop"><b>🧠</b>Final plan</div></div>
</div>
""", unsafe_allow_html=True)

# ── Destination image strip ───────────────────────────────────────────────────
DESTINATIONS = [
    ("🇯🇵 Tokyo",     "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=300&q=70"),
    ("🇫🇷 Paris",     "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=300&q=70"),
    ("🇹🇭 Bangkok",   "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=300&q=70"),
    ("🇮🇹 Rome",      "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=300&q=70"),
    ("🇦🇪 Dubai",     "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=300&q=70"),
]

cols = st.columns(5)
for col, (name, img_url) in zip(cols, DESTINATIONS):
    with col:
        st.markdown(f"""
<div class="dest"><img src="{img_url}" alt="{name}"/><span>{name}</span></div>
        """, unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
st.markdown("<div class='input-label'>Where do you want to go?</div>", unsafe_allow_html=True)

QUICK = ["7-day Japan under ₹2L", "Paris trip for 5 days", "Dubai weekend trip", "Bali backpacking 10 days"]
qcols = st.columns(len(QUICK))
quick_fill = ""
for qc, label in zip(qcols, QUICK):
    with qc:
        if st.button(label, key=f"q_{label}"):
            quick_fill = label

user_query = st.text_area(
    "Describe your trip",
    value=quick_fill,
    placeholder="e.g. Plan a complete 7-day Japan trip including flights, hotels and sightseeing under ₹2 lakhs",
    height=100,
    label_visibility="collapsed",
)

generate = st.button("🚀  Generate My Travel Plan", use_container_width=True, type="primary")

# ── Agent pipeline ────────────────────────────────────────────────────────────
AGENT_META = {
    "flight_agent":    ("✈️", "Flight Agent"),
    "hotel_agent":     ("🏨", "Hotel Agent"),
    "itinerary_agent": ("🗓️", "Itinerary Agent"),
    "final_agent":     ("🧠", "Final Agent"),
}

if generate:
    if not user_query.strip():
        st.warning("Please describe your trip first.")
    else:
        config = {"configurable": {"thread_id": thread_id}}
        collected = {"flight_results": "", "hotel_results": "",
                     "itinerary": "", "final_response": "", "llm_calls": 0}

        st.markdown("---")
        st.markdown("<div id='agents' class='sec-head'>Agent results</div>",
                    unsafe_allow_html=True)

        for chunk in app.stream(
            {
                "messages": [HumanMessage(content=user_query)],
                "user_query": user_query,
                "flight_results": "",
                "hotel_results": "",
                "itinerary": "",
                "llm_calls": 0,
            },
            config=config,
            stream_mode="updates",
        ):
            for node_name, state_update in chunk.items():
                icon, label = AGENT_META.get(node_name, ("🔧", node_name))

                with st.status(f"{icon}  {label}", state="complete", expanded=True):
                    st.markdown(f"<span class='{node_name}'></span>", unsafe_allow_html=True)
                    if node_name == "flight_agent":
                        text = state_update.get("flight_results", "")
                        collected["flight_results"] = text
                        st.markdown(text or "_No flight data returned._")

                    elif node_name == "hotel_agent":
                        text = state_update.get("hotel_results", "")
                        collected["hotel_results"] = text
                        st.markdown(text or "_No hotel data returned._")

                    elif node_name == "itinerary_agent":
                        text = state_update.get("itinerary", "")
                        collected["itinerary"] = text
                        st.markdown(text or "_No itinerary generated._")

                    elif node_name == "final_agent":
                        msgs = state_update.get("messages", [])
                        text = msgs[-1].content if msgs else ""
                        collected["final_response"] = text
                        st.markdown(text or "_No final response._")

                    collected["llm_calls"] = state_update.get("llm_calls", collected["llm_calls"])

        # Metrics
        st.markdown(f"""
        <div class="metric-row">
            <div class="metric-box"><div class="metric-val">4</div><div class="metric-lbl">Agents Run</div></div>
            <div class="metric-box"><div class="metric-val">{collected['llm_calls']}</div><div class="metric-lbl">LLM Calls</div></div>
            <div class="metric-box"><div class="metric-val">✅</div><div class="metric-lbl">Status</div></div>
        </div>
        """, unsafe_allow_html=True)

        # Final plan card
        if collected["final_response"]:
            st.markdown("<div id='plan' class='sec-head'>Your travel plan</div>",
                        unsafe_allow_html=True)
            with st.container(key="final_card"):
                st.markdown(collected['final_response'])

        # Save
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"travel_plan_{timestamp}.md"
        save_dir = os.path.join(os.path.dirname(__file__), "travel_plans")
        os.makedirs(save_dir, exist_ok=True)

        file_content = f"""# Travel Plan
**Query:** {user_query}
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**User ID:** {thread_id}

---

## ✈️ Flight Information
{collected['flight_results'] or 'N/A'}

---

## 🏨 Hotel Information
{collected['hotel_results'] or 'N/A'}

---

## 🗓️ Itinerary
{collected['itinerary'] or 'N/A'}

---

## 🧠 Final Travel Plan
{collected['final_response'] or 'N/A'}

---
*LLM Calls: {collected['llm_calls']}*
"""
        with open(os.path.join(save_dir, filename), "w", encoding="utf-8") as f:
            f.write(file_content)

        dl_col, info_col = st.columns([1, 3])
        with dl_col:
            st.download_button("⬇️ Download Plan", data=file_content,
                               file_name=filename, mime="text/markdown",
                               use_container_width=True)
        with info_col:
            st.markdown(f"<div class='save-bar'>📁 Auto-saved → <code>travel_plans/{filename}</code></div>",
                        unsafe_allow_html=True)
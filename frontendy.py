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
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--ink:#111a3a;--muted:#5d678a;--line:#e1e5f2;--violet:#6d3df5;--cyan:#06b6d4;--navy:#0b1233}
html,body,.stApp,button,input,textarea,h1,h2,h3{font-family:'Plus Jakarta Sans',sans-serif!important}
.stApp{background:#f3f5fc;color:var(--ink);color-scheme:light}
.block-container{max-width:1240px;padding-top:2.5rem}
header[data-testid="stHeader"]{background:transparent;color:var(--ink)}
#MainMenu,footer,[data-testid="stDeployButton"],[data-testid="stDecoration"]{display:none}
.stApp h1,.stApp h2,.stApp h3,.stMarkdown p,.stMarkdown li,.stMarkdown td,.stMarkdown th{color:var(--ink)}
.stMarkdown table{display:block;overflow-x:auto}
.stMarkdown code{background:#eef0fb;color:#4c1d95}

section[data-testid="stSidebar"]{background:var(--navy)}
section[data-testid="stSidebar"] :is(p,span,label,div){color:#c7ceee}
section[data-testid="stSidebar"] input{color:#fff!important}
section[data-testid="stSidebar"] [data-baseweb="input"],section[data-testid="stSidebar"] [data-baseweb="base-input"]{background:#18214d!important;border-color:#2c376e!important}
.brand{font-size:1.35rem;font-weight:800;margin-bottom:1.5rem}
.tech{border-left:2px solid var(--violet);padding:.2rem .7rem;margin:.35rem 0;font-size:.85rem}

.top{background:linear-gradient(110deg,var(--navy) 40%,#3b1d8f 75%,#0e7490);border-radius:24px;padding:1.8rem 2rem;margin-bottom:1.2rem}
.top div{color:#fff!important;font-size:clamp(1.5rem,3vw,2.2rem);font-weight:800}
.top span{color:#c7d2fe}
.dest{text-align:center;margin-bottom:.8rem}
.dest img{width:76px;height:76px;border-radius:50%;object-fit:cover;border:3px solid #fff;box-shadow:0 0 0 2px var(--violet);transition:.25s}
.dest:hover img{transform:scale(1.08) rotate(3deg)}
.dest span{display:block;font-size:.82rem;font-weight:600;color:var(--muted)}

.st-key-composer,.st-key-workspace{background:#fff;border:1px solid var(--line);border-radius:22px;padding:1.4rem;box-shadow:0 14px 40px #1b23600f}
.stTextArea [data-baseweb="textarea"]{background:#f7f8fe!important;border-color:var(--line)!important;border-radius:14px}
.stTextArea textarea{background:transparent!important;color:var(--ink)!important;caret-color:var(--violet)}
.stTextArea textarea::placeholder{color:#8b93b3}
.stButton button,.stDownloadButton button{background:#fff;color:var(--ink);border:1px solid var(--line);border-radius:12px;transition:.2s}
.stButton button:hover,.stDownloadButton button:hover{border-color:var(--violet);color:var(--violet);transform:translateY(-2px)}
.stButton button[kind="primary"],.stButton button[data-testid="stBaseButton-primary"]{background:linear-gradient(100deg,var(--violet),#0891b2);color:#fff;border:0;padding:.8rem;font-weight:700}
.stButton button p{color:inherit!important}

.track{display:grid;grid-template-columns:repeat(4,1fr);gap:.6rem;margin-bottom:1rem}
.node{border:1px dashed #c6cce3;border-radius:16px;padding:.8rem;font-size:.82rem;font-weight:700;color:var(--ink)}
.node small{display:block;font-weight:500;color:var(--muted)}
.node.done{border:1px solid var(--cyan);background:#ecfeff}
.node.live{border:1px solid var(--violet);background:#f3efff;animation:pulse 1.4s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 5px #6d3df522}}
[data-baseweb="tab"] p{font-weight:700;color:var(--muted)}
[data-baseweb="tab"][aria-selected="true"] p{color:var(--violet)}
.st-key-out_flight_agent,.st-key-out_hotel_agent,.st-key-out_itinerary_agent,.st-key-out_final_agent{border:1px solid var(--line);border-top:4px solid var(--violet);border-radius:16px;padding:1.2rem}
.st-key-out_flight_agent{border-top-color:var(--cyan)}
.st-key-out_itinerary_agent li{border-left:2px solid #c4b5fd;padding-left:.8rem;list-style:none}
.metric-row{display:flex;gap:.6rem;flex-wrap:wrap;margin:1rem 0}
.metric-box{flex:1;background:var(--navy);border-radius:14px;padding:.8rem 1rem}
.metric-val{font-size:1.5rem;font-weight:800;color:#67e8f9}
.metric-lbl{font-size:.8rem;color:#c7ceee}
.save-bar{font-size:.85rem;color:var(--muted);overflow-wrap:anywhere;padding:.5rem}
@media(max-width:640px){.track{grid-template-columns:repeat(2,1fr)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div class='brand'>✈️ AgentFlow AI</div>", unsafe_allow_html=True)
    thread_id = st.text_input("👤 User ID", value="aarohi_user",
                              help="Your session ID — keeps travel history across queries")
    st.markdown("**Powered by**")
    for tech in ["🔗 LangGraph", "🧠 Groq · LLaMA 3.3 70B", "🐘 PostgreSQL", "🔍 Tavily Search", "✈️ AviationStack"]:
        st.markdown(f"<div class='tech'>{tech}</div>", unsafe_allow_html=True)

st.markdown("<div class='top'><div>Where to next?</div><span>Four AI agents plan your flights, stay and days.</span></div>", unsafe_allow_html=True)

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
        st.markdown(f"<div class='dest'><img src='{img_url}' alt='{name}'/><span>{name}</span></div>", unsafe_allow_html=True)

left, right = st.columns([2, 3], gap="large")

# ── Input ─────────────────────────────────────────────────────────────────────
with left, st.container(key="composer"):
    st.subheader("Your trip")
    QUICK = ["7-day Japan under ₹2L", "Paris trip for 5 days", "Dubai weekend trip", "Bali backpacking 10 days"]
    qcols = st.columns(2) + st.columns(2)
    quick_fill = ""
    for qc, label in zip(qcols, QUICK):
        with qc:
            if st.button(label, key=f"q_{label}", use_container_width=True):
                quick_fill = label

    user_query = st.text_area(
        "Describe your trip",
        value=quick_fill,
        placeholder="e.g. Plan a complete 7-day Japan trip including flights, hotels and sightseeing under ₹2 lakhs",
        height=160,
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

def show_tracker(done, running=False):
    html = ""
    for node, (icon, label) in AGENT_META.items():
        if node in done:
            cls, note = "done", "Done"
        elif running and len(done) == list(AGENT_META).index(node):
            cls, note = "live", "Working"
        else:
            cls, note = "", "Waiting"
        html += f"<div class='node {cls}'>{icon} {label}<small>{note}</small></div>"
    tracker.markdown(f"<div class='track'>{html}</div>", unsafe_allow_html=True)


with right, st.container(key="workspace"):
    tracker = st.empty()
    show_tracker([])
    tabs = st.tabs(["🗺️ Travel plan", "✈️ Flights", "🏨 Hotels", "🗓️ Itinerary"])
    slots = {}
    for tab, node in zip(tabs, ["final_agent", "flight_agent", "hotel_agent", "itinerary_agent"]):
        with tab:
            slots[node] = st.empty()
            slots[node].caption("Describe your trip and generate a plan to see results here.")

    if generate:
        if not user_query.strip():
            st.warning("Please describe your trip first.")
        else:
            config = {"configurable": {"thread_id": thread_id}}
            collected = {"flight_results": "", "hotel_results": "",
                         "itinerary": "", "final_response": "", "llm_calls": 0}

            done = []
            show_tracker(done, running=True)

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

                    slot = slots[node_name].container(key=f"out_{node_name}") if node_name in slots else st.container()
                    with slot:
                        st.subheader(f"{icon}  {label}")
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
                    done.append(node_name)
                    show_tracker(done, running=True)

            show_tracker(done)

            # Metrics
            st.markdown(f"""
            <div class="metric-row">
                <div class="metric-box"><div class="metric-val">4</div><div class="metric-lbl">Agents Run</div></div>
                <div class="metric-box"><div class="metric-val">{collected['llm_calls']}</div><div class="metric-lbl">LLM Calls</div></div>
                <div class="metric-box"><div class="metric-val">✅</div><div class="metric-lbl">Status</div></div>
            </div>
            """, unsafe_allow_html=True)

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

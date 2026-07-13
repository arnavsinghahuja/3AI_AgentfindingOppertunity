#111
# import streamlit as st
# import time

# # Import the orchestrator execution function you just fixed in main.py
# from main import run_analysis_pipeline

# # 1. Page Configuration setup
# st.set_page_config(
#     page_title="AI Agent Trends Hub",
#     page_icon="🚀",
#     layout="centered"
# )

# # 2. UI App Header Title & Context Description
# st.title("📊 Multi-Agent Trend Analysis Console")
# st.caption("Powered by CrewAI and Gemini 2.5 Flash")

# st.markdown("""
# This system boots up an autonomous team of three specialized sub-agents working sequentially inside an assembly pipeline:
# * **Agent 1 (YouTube Scout):** Pulls the global Top 10 viral video landscape.
# * **Agent 2 (India Journalist):** Aggregates world headlines impacting India via NewsAPI.
# * **Agent 3 (Delta Analyst):** Finds news headlines with no related trending YouTube coverage.
# """)

# st.write("---")

# # 3. Create an explicit execution trigger box
# st.subheader("🤖 Run Workforce Live Execution Loop")
# st.write("Click below to pass API credentials and initiate the agent hand-off sequence.")

# if st.button("🚀 Kickoff Agents Pipeline", type="primary"):
    
#     # Create a clean visual loading layout structure
#     with st.spinner("Initializing workforce modules... Running tools/ APIs via sequential data stream..."):
#         try:
#             start_time = time.time()
            
#             # This triggers the Crew.kickoff() you built in your main.py file!
#             crew_output = run_analysis_pipeline()
            
#             elapsed_time = round(time.time() - start_time, 2)
            
#             # Visual success feedback indicator
#             st.success(f"Pipeline executed successfully in {elapsed_time} seconds!")
            
#             st.write("---")
#             st.subheader("📋 Final Strategic Report Output")
            
#             # Print the clean markdown result onto the page nicely!
#             # CrewAI responses wrap up nicely directly inside a standard markdown viewer
#             st.markdown(str(crew_output))
            
#         except Exception as e:
#             st.error("An operational error broke the assembly loop execution.")
#             st.code(f"Error Diagnostic Log: {e}")

# # 4. Subtle branding footer tracking
# st.write("---")
# st.caption("⚡ Built using Python, Streamlit UI Frontend Layer, and LangChain Infrastructure.")


#222

# import streamlit as st
# import time

# # Import the orchestrator execution function from main.py
# from main import run_analysis_pipeline

# # ----------------------------------------------------------------------------
# # 1. Page configuration
# # ----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="Agent Console — Trend Analysis",
#     page_icon="◼",
#     layout="centered",
# )

# # ----------------------------------------------------------------------------
# # 2. Theme — pure black & white "system console" design
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <style>
#     @import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600&display=swap');

#     :root{
#         --bg:#000000;
#         --surface:#0c0c0c;
#         --surface-2:#131313;
#         --line:#2a2a2a;
#         --line-dim:#1a1a1a;
#         --ink:#ffffff;
#         --ink-muted:#9a9a9a;
#         --ink-dim:#5c5c5c;
#     }

#     html, body, [class*="css"]  { background-color: var(--bg) !important; }
#     .stApp { background-color: var(--bg); color: var(--ink); }
#     #MainMenu, footer, header { visibility: hidden; }
#     .block-container { padding-top: 3.2rem; max-width: 760px; }

#     /* ---------- status strip ---------- */
#     .sys-strip{
#         display:flex; align-items:center; gap:.6rem;
#         font-family:'JetBrains Mono', monospace;
#         font-size:.72rem; letter-spacing:.14em; text-transform:uppercase;
#         color: var(--ink-dim); margin-bottom:1.4rem;
#     }
#     .sys-dot{ width:6px; height:6px; background:var(--ink); border-radius:50%; display:inline-block; }

#     /* ---------- header ---------- */
#     .console-title{
#         font-family:'Archivo Black', sans-serif;
#         font-size: 2.6rem;
#         line-height: 1.02;
#         letter-spacing: -0.01em;
#         color: var(--ink);
#         margin: 0 0 .55rem 0;
#         text-transform:uppercase;
#     }
#     .console-sub{
#         font-family:'JetBrains Mono', monospace;
#         font-size:.82rem; color: var(--ink-muted);
#         margin-bottom: 1.6rem; letter-spacing:.02em;
#     }
#     .console-sub b{ color:var(--ink); font-weight:600; }

#     .console-desc{
#         font-family:'Inter', sans-serif;
#         font-size:.98rem; line-height:1.6;
#         color: var(--ink-muted);
#         border-top:1px solid var(--line);
#         border-bottom:1px solid var(--line);
#         padding: 1.1rem 0;
#         margin-bottom: 2.2rem;
#     }

#     /* ---------- pipeline stages ---------- */
#     .stage-row{
#         display:flex; gap: 1.1rem;
#         padding: 1.15rem 0;
#         border-top: 1px solid var(--line-dim);
#         position: relative;
#     }
#     .stage-row:last-child{ border-bottom: 1px solid var(--line-dim); }
#     .stage-num{
#         font-family:'JetBrains Mono', monospace;
#         font-size:.78rem; color: var(--ink-dim);
#         width: 2.4rem; flex-shrink:0; padding-top:.15rem;
#     }
#     .stage-body .stage-name{
#         font-family:'Inter', sans-serif; font-weight:600;
#         font-size:1rem; color: var(--ink); margin-bottom:.2rem;
#         letter-spacing:.01em;
#     }
#     .stage-body .stage-desc{
#         font-family:'Inter', sans-serif; font-size:.88rem;
#         color: var(--ink-muted); line-height:1.5;
#     }
#     .stage-tool{
#         font-family:'JetBrains Mono', monospace; font-size:.68rem;
#         color: var(--ink-dim); margin-top:.35rem; letter-spacing:.03em;
#     }

#     /* ---------- button ---------- */
#     .stButton > button{
#         width: 100%;
#         background: var(--ink) !important;
#         color: var(--bg) !important;
#         border: 1px solid var(--ink) !important;
#         border-radius: 2px !important;
#         font-family:'JetBrains Mono', monospace !important;
#         font-size:.82rem !important;
#         letter-spacing:.12em !important;
#         text-transform: uppercase;
#         padding: .85rem 1rem !important;
#         margin-top: .4rem;
#         transition: all .15s ease;
#     }
#     .stButton > button:hover{
#         background: var(--bg) !important;
#         color: var(--ink) !important;
#         border: 1px solid var(--ink) !important;
#     }
#     .stButton > button:active{ transform: scale(0.99); }

#     /* ---------- spinner text ---------- */
#     .stSpinner > div{
#         font-family:'JetBrains Mono', monospace !important;
#         color: var(--ink-muted) !important;
#         font-size:.82rem !important;
#     }

#     /* ---------- alerts ---------- */
#     div[data-testid="stAlertContainer"]{
#         background: var(--surface) !important;
#         border: 1px solid var(--line) !important;
#         border-radius: 2px !important;
#         color: var(--ink) !important;
#         font-family: 'JetBrains Mono', monospace;
#         font-size:.8rem;
#     }

#     /* ---------- output panel ---------- */
#     .report-meta{
#         font-family:'JetBrains Mono', monospace;
#         font-size:.72rem; color: var(--ink-dim);
#         letter-spacing:.08em; text-transform:uppercase;
#         border-top:1px solid var(--line);
#         padding-top: 1.6rem; margin-top: 2.2rem;
#         display:flex; justify-content:space-between;
#     }
#     .report-panel{
#         font-family:'Inter', sans-serif;
#         color: var(--ink);
#         background: var(--surface);
#         border: 1px solid var(--line);
#         border-radius: 2px;
#         padding: 1.6rem 1.7rem;
#         margin-top: 1rem;
#         line-height: 1.65;
#     }
#     .report-panel h1, .report-panel h2, .report-panel h3{
#         font-family:'Inter', sans-serif; color: var(--ink);
#     }
#     .report-panel a{ color: var(--ink); text-decoration: underline; }
#     .report-panel code{
#         background: var(--surface-2); color: var(--ink);
#         font-family:'JetBrains Mono', monospace; padding: .1rem .3rem; border-radius: 2px;
#     }

#     .footnote{
#         font-family:'JetBrains Mono', monospace; font-size:.7rem;
#         color: var(--ink-dim); text-align:center; margin-top: 2.6rem;
#         letter-spacing:.06em; text-transform:uppercase;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # 3. Header
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <div class="sys-strip"><span class="sys-dot"></span>SYSTEM &nbsp;·&nbsp; THREE AGENTS ONLINE</div>
#     <div class="console-title">Trend Analysis<br>Console</div>
#     <div class="console-sub">RUNTIME <b>CrewAI</b> &nbsp;/&nbsp; MODEL <b>Gemini 2.5 Flash</b></div>
#     <div class="console-desc">
#         Three sub-agents execute in a fixed sequence, each handing its output
#         to the next. The first two gather raw signal — video velocity and
#         India-relevant headlines. The third holds no tools; it only reasons,
#         cross-referencing what the first two surfaced to find what's watched
#         that isn't read, and what's read that isn't watched.
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # 4. Pipeline stages
# # ----------------------------------------------------------------------------
# stages = [
#     ("01", "YouTube Scout", "Pulls the global top 10 viral video landscape.", "fetch_top_trending_videos()"),
#     ("02", "India Journalist", "Aggregates world headlines that impact or feature India.", "fetch_trending_india_news()"),
#     ("03", "Cross-Media Strategist", "Finds overlap and divergence between what's watched and what's read.", "no tools — reasoning only"),
# ]

# stage_html = ""
# for num, name, desc, tool in stages:
#     stage_html += f"""
#     <div class="stage-row">
#         <div class="stage-num">{num}</div>
#         <div class="stage-body">
#             <div class="stage-name">{name}</div>
#             <div class="stage-desc">{desc}</div>
#             <div class="stage-tool">{tool}</div>
#         </div>
#     </div>
#     """
# st.markdown(stage_html, unsafe_allow_html=True)

# # ----------------------------------------------------------------------------
# # 5. Execution trigger
# # ----------------------------------------------------------------------------
# run_clicked = st.button("Run pipeline")

# if run_clicked:
#     with st.spinner("Handing off between agents..."):
#         try:
#             start_time = time.time()
#             crew_output = run_analysis_pipeline()
#             elapsed_time = round(time.time() - start_time, 2)

#             st.success("Pipeline complete — all three agents reported back.")

#             st.markdown(
#                 f"""
#                 <div class="report-meta">
#                     <span>Strategic brief</span>
#                     <span>{elapsed_time}s</span>
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )
#             st.markdown(f'<div class="report-panel">', unsafe_allow_html=True)
#             st.markdown(str(crew_output))
#             st.markdown("</div>", unsafe_allow_html=True)

#         except Exception as e:
#             st.error("The pipeline broke mid-handoff.")
#             st.code(f"{e}")

# st.markdown(
#     '<div class="footnote">Python · Streamlit · CrewAI</div>',
#     unsafe_allow_html=True,
# )





#333



# import streamlit as st
# import time

# # Import the orchestrator execution function from main.py
# from main import run_analysis_pipeline

# # ----------------------------------------------------------------------------
# # 1. Page configuration
# # ----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="Agent Console — Trend Analysis",
#     page_icon="file:///C:/Users/arnav/OneDrive/Pictures/Screenshots%201/Screenshot%202026-07-08%20144835.png",
#     layout="centered",
# )

# # ----------------------------------------------------------------------------
# # 2. Theme — pure black & white "system console" design
# # ----------------------------------------------------------------------------
# st.markdown(
#     """

#     <style>
#     @import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600&display=swap');

#     :root{
#         --bg:#000000;
#         --surface:#0c0c0c;
#         --surface-2:#131313;
#         --line:#2a2a2a;
#         --line-dim:#1a1a1a;
#         --ink:#ffffff;
#         --ink-muted:#9a9a9a;
#         --ink-dim:#5c5c5c;
#     }
     
#     html, body, [class*="css"]  { background-color: var(--bg) !important; }
#     .stApp { background-color: var(--bg); color: var(--ink); }
#     #MainMenu, footer, header { visibility: hidden; }
#     .block-container { padding-top: 3.2rem; max-width: 760px; }

#     .sys-strip{
#         display:flex; align-items:center; gap:.6rem;
#         font-family:'JetBrains Mono', monospace;
#         font-size:.72rem; letter-spacing:.14em; text-transform:uppercase;
#         color: var(--ink-dim); margin-bottom:1.4rem;
#     }
#     .sys-dot{ width:6px; height:6px; background:var(--ink); border-radius:50%; display:inline-block; }

#     .console-title{
#         font-family:'Archivo Black', sans-serif;
#         font-size: 2.6rem;
#         line-height: 1.02;
#         letter-spacing: -0.01em;
#         color: var(--ink);
#         margin: 0 0 .55rem 0;
#         text-transform:uppercase;
#     }
#     .stage-card{
#         display:flex; gap: 1.1rem;
#         background: var(--surface);
#         border: 1px solid var(--line);
#         border-radius: 14px;
#         padding: 1.15rem 1.3rem;
#         margin-bottom: .9rem;
#     }
#     .stage-num-badge{
#         width: 2.6rem; height: 2.6rem; flex-shrink:0;
#         border-radius: 10px;
#         display:flex; align-items:center; justify-content:center;
#         font-family:'JetBrains Mono', monospace;
#         font-weight:700; font-size:.85rem;
#     }
#     .stage-body .stage-name{
#         font-family:'Inter', sans-serif; font-weight:700;
#         font-size:1rem; margin-bottom:.2rem;
#         letter-spacing:.01em;
#     }
#     .stage-body .stage-desc{
#         font-family:'Inter', sans-serif; font-size:.88rem;
#         color: var(--ink-muted); line-height:1.5;
#     }
#     .stage-tool{
#         font-family:'JetBrains Mono', monospace; font-size:.68rem;
#         color: var(--ink-dim); margin-top:.35rem; letter-spacing:.03em;
#     }

#     .stButton > button{
#         width: 100%;
#         background: var(--ink) !important;
#         color: var(--bg) !important;
#         border: 1px solid var(--ink) !important;
#         border-radius: 2px !important;
#         font-family:'JetBrains Mono', monospace !important;
#         font-size:.82rem !important;
#         letter-spacing:.12em !important;
#         text-transform: uppercase;
#         padding: .85rem 1rem !important;
#         margin-top: .4rem;
#         transition: all .15s ease;
#     }
#     .stButton > button:hover{
#         background: var(--bg) !important;
#         color: var(--ink) !important;
#         border: 1px solid var(--ink) !important;
#     }
#     .stButton > button:active{ transform: scale(0.99); }

#     .stSpinner > div{
#         font-family:'JetBrains Mono', monospace !important;
#         color: var(--ink-muted) !important;
#         font-size:.82rem !important;
#     }

#     div[data-testid="stAlertContainer"]{
#         background: var(--surface) !important;
#         border: 1px solid var(--line) !important;
#         border-radius: 2px !important;
#         color: var(--ink) !important;
#         font-family: 'JetBrains Mono', monospace;
#         font-size:.8rem;
#     }

#     .report-meta{
#         font-family:'JetBrains Mono', monospace;
#         font-size:.72rem; color: var(--ink-dim);
#         letter-spacing:.08em; text-transform:uppercase;
#         border-top:1px solid var(--line);
#         padding-top: 1.6rem; margin-top: 2.2rem;
#         display:flex; justify-content:space-between;
#     }
#     .report-panel{
#         font-family:'Inter', sans-serif;
#         color: var(--ink);
#         background: var(--surface);
#         border: 1px solid var(--line);
#         border-radius: 2px;
#         padding: 1.6rem 1.7rem;
#         margin-top: 1rem;
#         line-height: 1.65;
#     }
#     .report-panel h1, .report-panel h2, .report-panel h3{
#         font-family:'Inter', sans-serif; color: var(--ink);
#     }
#     .report-panel a{ color: var(--ink); text-decoration: underline; }
#     .report-panel code{
#         background: var(--surface-2); color: var(--ink);
#         font-family:'JetBrains Mono', monospace; padding: .1rem .3rem; border-radius: 2px;
#     }

#     .footnote{
#         font-family:'JetBrains Mono', monospace; font-size:.7rem;
#         color: var(--ink-dim); text-align:center; margin-top: 2.6rem;
#         letter-spacing:.06em; text-transform:uppercase;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # 3. Header
# # ----------------------------------------------------------------------------

# st.markdown(
#     """
#     <div class="sys-strip"><span class="sys-dot"></span>SYSTEM &nbsp;·&nbsp; THREE AGENTS ONLINE</div>
#     <div class="console-title">Trend Analysis<br>Console</div>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # 4. Pipeline stages
# # ----------------------------------------------------------------------------
# # Each stage carries its own accent color + a dim version of it for the badge
# # background — this is the "vibrant accents on a black/white base" look.
# stages = [
#     ("01", "YouTube Scout", "Pulls the global top 10 viral video landscape.",
#      "fetch_top_trending_videos()", "#2dd4bf", "rgba(45,212,191,0.14)"),
#     ("02", "India Journalist", "Aggregates world headlines that impact or feature India.",
#      "fetch_trending_india_news()", "#f43f8e", "rgba(244,63,142,0.14)"),
#     ("03", "Cross-Media Strategist", "Finds overlap and divergence between what's watched and what's read.",
#      "no tools — reasoning only", "#f5a623", "rgba(245,166,35,0.14)"),
# ]

# stage_html = ""
# for num, name, desc, tool_name, accent, accent_bg in stages:
#     stage_html += f"""
#     <div class="stage-card">
#         <div class="stage-num-badge" style="background:{accent_bg}; color:{accent};">{num}</div>
#         <div class="stage-body">
#             <div class="stage-name" style="color:{accent};">{name}</div>
#             <div class="stage-desc">{desc}</div>
#             <div class="stage-tool">{tool_name}</div>
#         </div>
#     </div>
#     """
# st.markdown(stage_html, unsafe_allow_html=True)

# # ----------------------------------------------------------------------------
# # 5. Execution trigger
# # ----------------------------------------------------------------------------
# run_clicked = st.button("Let's find an opportunity")

# if run_clicked:
#     with st.spinner("Handing off between agents..."):
#         try:
#             start_time = time.time()
#             crew_output = run_analysis_pipeline()
#             elapsed_time = round(time.time() - start_time, 2)

#             st.success("Pipeline complete — all three agents reported back.")

#             st.markdown(
#                 f"""
#                 <div class="report-meta">
#                     <span>Strategic brief</span>
#                     <span>{elapsed_time}s</span>
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )
#             st.markdown('<div class="report-panel">', unsafe_allow_html=True)
#             st.markdown(str(crew_output))
#             st.markdown("</div>", unsafe_allow_html=True)

#         except Exception as e:
#             st.error("The pipeline broke mid-handoff.")
#             st.code(f"{e}")

# st.markdown(
#     '<div class="footnote">Python · Streamlit · CrewAI</div>',
#     unsafe_allow_html=True,
# )


#444
# import streamlit as st
# import time

# # Import the orchestrator execution function from main.py
# from main import run_analysis_pipeline

# # ----------------------------------------------------------------------------
# # 1. Page configuration
# # ----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="Agent Console — Trend Analysis",
#     page_icon="◼",
#     layout="centered",
# )

# # ----------------------------------------------------------------------------
# # 2. Theme — pure black & white "system console" design
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <style>
#     @import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600&display=swap');

#     :root{
#         --bg:#150a24;
#         --surface:#1c1030;
#         --surface-2:#241640;
#         --line:#3a2a54;
#         --line-dim:#2a1d40;
#         --ink:#ffffff;
#         --ink-muted:#b9aecb;
#         --ink-dim:#7a6d90;
#     }

#     html, body, [class*="css"]  { background-color: var(--bg) !important; }
#     .stApp {
#         background:
#             radial-gradient(circle at 12% 8%, rgba(168,85,247,0.28), transparent 55%),
#             radial-gradient(circle at 92% 88%, rgba(34,197,94,0.14), transparent 50%),
#             var(--bg);
#         color: var(--ink);
#     }
#     #MainMenu, footer, header { visibility: hidden; }
#     .block-container { padding-top: 3.2rem; max-width: 760px; }

#     .sys-strip{
#         display:flex; align-items:center; gap:.6rem;
#         font-family:'JetBrains Mono', monospace;
#         font-size:.72rem; letter-spacing:.14em; text-transform:uppercase;
#         color: var(--ink-dim); margin-bottom:1.4rem;
#     }
#     .sys-dot{ width:6px; height:6px; background:#a855f7; border-radius:50%; display:inline-block; box-shadow:0 0 6px rgba(168,85,247,0.8); }

#     .console-title{
#         font-family:'Archivo Black', sans-serif;
#         font-size: 2.6rem;
#         line-height: 1.02;
#         letter-spacing: -0.01em;
#         color: var(--ink);
#         margin: 0 0 .55rem 0;
#         text-transform:uppercase;
#     }
#     .stage-card{
#         display:flex; gap: 1.1rem;
#         background: var(--surface);
#         border: 1px solid var(--line);
#         border-radius: 14px;
#         padding: 1.15rem 1.3rem;
#         margin-bottom: .9rem;
#     }
#     .stage-num-badge{
#         width: 2.6rem; height: 2.6rem; flex-shrink:0;
#         border-radius: 10px;
#         display:flex; align-items:center; justify-content:center;
#         font-family:'JetBrains Mono', monospace;
#         font-weight:700; font-size:.85rem;
#     }
#     .stage-body .stage-name{
#         font-family:'Inter', sans-serif; font-weight:700;
#         font-size:1rem; margin-bottom:.2rem;
#         letter-spacing:.01em;
#     }
#     .stage-body .stage-desc{
#         font-family:'Inter', sans-serif; font-size:.88rem;
#         color: var(--ink-muted); line-height:1.5;
#     }
#     .stage-tool{
#         font-family:'JetBrains Mono', monospace; font-size:.68rem;
#         color: var(--ink-dim); margin-top:.35rem; letter-spacing:.03em;
#     }

#     .stButton > button{
#         width: 100%;
#         background: var(--ink) !important;
#         color: var(--bg) !important;
#         border: 1px solid var(--ink) !important;
#         border-radius: 2px !important;
#         font-family:'JetBrains Mono', monospace !important;
#         font-size:.82rem !important;
#         letter-spacing:.12em !important;
#         text-transform: uppercase;
#         padding: .85rem 1rem !important;
#         margin-top: .4rem;
#         transition: all .15s ease;
#     }
#     .stButton > button:hover{
#         background: var(--bg) !important;
#         color: var(--ink) !important;
#         border: 1px solid var(--ink) !important;
#     }
#     .stButton > button:active{ transform: scale(0.99); }

#     .stSpinner > div{
#         font-family:'JetBrains Mono', monospace !important;
#         color: var(--ink-muted) !important;
#         font-size:.82rem !important;
#     }

#     div[data-testid="stAlertContainer"]{
#         background: var(--surface) !important;
#         border: 1px solid var(--line) !important;
#         border-radius: 2px !important;
#         color: var(--ink) !important;
#         font-family: 'JetBrains Mono', monospace;
#         font-size:.8rem;
#     }

#     .report-meta{
#         font-family:'JetBrains Mono', monospace;
#         font-size:.72rem; color: var(--ink-dim);
#         letter-spacing:.08em; text-transform:uppercase;
#         border-top:1px solid var(--line);
#         padding-top: 1.6rem; margin-top: 2.2rem;
#         display:flex; justify-content:space-between;
#     }
#     .report-panel{
#         font-family:'Inter', sans-serif;
#         color: var(--ink);
#         background: var(--surface);
#         border: 1px solid var(--line);
#         border-radius: 2px;
#         padding: 1.6rem 1.7rem;
#         margin-top: 1rem;
#         line-height: 1.65;
#     }
#     .report-panel h1, .report-panel h2, .report-panel h3{
#         font-family:'Inter', sans-serif; color: var(--ink);
#     }
#     .report-panel a{ color: var(--ink); text-decoration: underline; }
#     .report-panel code{
#         background: var(--surface-2); color: var(--ink);
#         font-family:'JetBrains Mono', monospace; padding: .1rem .3rem; border-radius: 2px;
#     }

#     .footnote{
#         font-family:'JetBrains Mono', monospace; font-size:.7rem;
#         color: var(--ink-dim); text-align:center; margin-top: 2.6rem;
#         letter-spacing:.06em; text-transform:uppercase;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # 3. Header
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <div class="sys-strip"><span class="sys-dot"></span>SYSTEM &nbsp;·&nbsp; THREE AGENTS ONLINE</div>
#     <div class="console-title">Trend Analysis<br>Console</div>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # 4. Pipeline stages
# # ----------------------------------------------------------------------------
# # Each stage carries its own accent color + a dim version of it for the badge
# # background — this is the "vibrant accents on a black/white base" look.
# stages = [
#     ("01", "YouTube Scout","#22c55e", "rgba(34,197,94,0.16)"),
#     ("02", "Indian Journalist", "#eab308", "rgba(234,179,8,0.16)"),
#     ("03", "Cross-Media Strategist", "#EA0B0B", "rgba(234,11,11,0.18)"),
# ]

# stage_html = ""
# for num, name, accent, accent_bg in stages:
#     stage_html += f"""
#     <div class="stage-card">
#         <div class="stage-num-badge" style="background:{accent_bg}; color:{accent};">{num}</div>
#         <div class="stage-body">
#             <div class="stage-name" style="color:{accent};">{name}</div>
#         </div>
#     </div>
#     """
# st.markdown(stage_html, unsafe_allow_html=True)

# # ----------------------------------------------------------------------------
# # 5. Execution trigger
# # ----------------------------------------------------------------------------
# run_clicked = st.button("Let's find an opportunity")

# if run_clicked:
#     with st.spinner("Handing off between agents..."):
#         try:
#             start_time = time.time()
#             crew_output = run_analysis_pipeline()
#             elapsed_time = round(time.time() - start_time, 2)

#             st.success("Pipeline complete — all three agents reported back.")

#             st.markdown(
#                 f"""
#                 <div class="report-meta">
#                     <span>Strategic brief</span>
#                     <span>{elapsed_time}s</span>
#                 </div>
#                 """,
#                 unsafe_allow_html=True,
#             )
#             st.markdown('<div class="report-panel">', unsafe_allow_html=True)
#             st.markdown(str(crew_output))
#             st.markdown("</div>", unsafe_allow_html=True)

#         except Exception as e:
#             st.error("The pipeline broke mid-handoff.")
#             st.code(f"{e}")

# st.markdown(
#     '<div class="footnote">Python · Streamlit · CrewAI</div>',
#     unsafe_allow_html=True,
# )

#555

import streamlit as st
import time

# Import the orchestrator execution function from main.py
from main import run_analysis_pipeline
from chatbot import ask_about_report

# ----------------------------------------------------------------------------
# 1. Page configuration
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="Agent Console — Trend Analysis",
    page_icon="◼",
    layout="centered",
)

# ----------------------------------------------------------------------------
# 2. Theme — pure black & white "system console" design
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600&display=swap');

    :root{
        --bg:#150a24;
        --surface:#1c1030;
        --surface-2:#241640;
        --line:#3a2a54;
        --line-dim:#2a1d40;
        --ink:#ffffff;
        --ink-muted:#b9aecb;
        --ink-dim:#7a6d90;
    }

    html, body, [class*="css"]  { background-color: var(--bg) !important; }
    .stApp {
        background:
            radial-gradient(circle at 12% 8%, rgba(168,85,247,0.28), transparent 55%),
            radial-gradient(circle at 92% 88%, rgba(34,197,94,0.14), transparent 50%),
            var(--bg);
        color: var(--ink);
    }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 3.2rem; max-width: 760px; }

    .sys-strip{
        display:flex; align-items:center; gap:.6rem;
        font-family:'JetBrains Mono', monospace;
        font-size:.72rem; letter-spacing:.14em; text-transform:uppercase;
        color: var(--ink-dim); margin-bottom:1.4rem;
    }
    .sys-dot{ width:6px; height:6px; background:#a855f7; border-radius:50%; display:inline-block; box-shadow:0 0 6px rgba(168,85,247,0.8); }

    .console-title{
        font-family:'Archivo Black', sans-serif;
        font-size: 2.6rem;
        line-height: 1.02;
        letter-spacing: -0.01em;
        color: var(--ink);
        margin: 0 0 .55rem 0;
        text-transform:uppercase;
    }
    .stage-card{
        display:flex; gap: 1.1rem;
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 1.15rem 1.3rem;
        margin-bottom: .9rem;
    }
    .stage-num-badge{
        width: 2.6rem; height: 2.6rem; flex-shrink:0;
        border-radius: 10px;
        display:flex; align-items:center; justify-content:center;
        font-family:'JetBrains Mono', monospace;
        font-weight:700; font-size:.85rem;
    }
    .stage-body .stage-name{
        font-family:'Inter', sans-serif; font-weight:700;
        font-size:1rem; margin-bottom:.2rem;
        letter-spacing:.01em;
    }
    .stage-body .stage-desc{
        font-family:'Inter', sans-serif; font-size:.88rem;
        color: var(--ink-muted); line-height:1.5;
    }
    .stage-tool{
        font-family:'JetBrains Mono', monospace; font-size:.68rem;
        color: var(--ink-dim); margin-top:.35rem; letter-spacing:.03em;
    }

    .stButton > button{
        width: 100%;
        background: var(--ink) !important;
        color: var(--bg) !important;
        border: 1px solid var(--ink) !important;
        border-radius: 2px !important;
        font-family:'JetBrains Mono', monospace !important;
        font-size:.82rem !important;
        letter-spacing:.12em !important;
        text-transform: uppercase;
        padding: .85rem 1rem !important;
        margin-top: .4rem;
        transition: all .15s ease;
    }
    .stButton > button:hover{
        background: var(--bg) !important;
        color: var(--ink) !important;
        border: 1px solid var(--ink) !important;
    }
    .stButton > button:active{ transform: scale(0.99); }

    .stSpinner > div{
        font-family:'JetBrains Mono', monospace !important;
        color: var(--ink-muted) !important;
        font-size:.82rem !important;
    }

    div[data-testid="stAlertContainer"]{
        background: var(--surface) !important;
        border: 1px solid var(--line) !important;
        border-radius: 2px !important;
        color: var(--ink) !important;
        font-family: 'JetBrains Mono', monospace;
        font-size:.8rem;
    }

    .report-meta{
        font-family:'JetBrains Mono', monospace;
        font-size:.72rem; color: var(--ink-dim);
        letter-spacing:.08em; text-transform:uppercase;
        border-top:1px solid var(--line);
        padding-top: 1.6rem; margin-top: 2.2rem;
        display:flex; justify-content:space-between;
    }
    .report-panel{
        font-family:'Inter', sans-serif;
        color: var(--ink);
        background: var(--surface);
        border: 1px solid var(--line);
        border-radius: 2px;
        padding: 1.6rem 1.7rem;
        margin-top: 1rem;
        line-height: 1.65;
    }
    .report-panel h1, .report-panel h2, .report-panel h3{
        font-family:'Inter', sans-serif; color: var(--ink);
    }
    .report-panel a{ color: var(--ink); text-decoration: underline; }
    .report-panel code{
        background: var(--surface-2); color: var(--ink);
        font-family:'JetBrains Mono', monospace; padding: .1rem .3rem; border-radius: 2px;
    }

    div[data-testid="stChatMessage"]{
        background: var(--surface) !important;
        border: 1px solid var(--line) !important;
        border-radius: 12px !important;
    }

    .footnote{
        font-family:'JetBrains Mono', monospace; font-size:.7rem;
        color: var(--ink-dim); text-align:center; margin-top: 2.6rem;
        letter-spacing:.06em; text-transform:uppercase;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 3. Header
# ----------------------------------------------------------------------------
st.markdown(
    """
    <div class="sys-strip"><span class="sys-dot"></span>SYSTEM &nbsp;·&nbsp; THREE AGENTS ONLINE</div>
    <div class="console-title">Trend Analysis<br>Console</div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 4. Pipeline stages
# ----------------------------------------------------------------------------
# Each stage carries its own accent color + a dim version of it for the badge
# background — this is the "vibrant accents on a black/white base" look.
stages = [
    ("01", "YouTube Scout", "#22c55e", "rgba(34,197,94,0.16)"),
    ("02", "India Journalist", "#eab308", "rgba(234,179,8,0.16)"),
    ("03", "Cross-Media Strategist", "#D81818", "rgba(234,11,11,0.18)"),
]

stage_html = ""
for num, name, accent, accent_bg in stages:
    stage_html += f"""
    <div class="stage-card">
        <div class="stage-num-badge" style="background:{accent_bg}; color:{accent};">{num}</div>
        <div class="stage-body">
            <div class="stage-name" style="color:{accent};">{name}</div>
        </div>
    </div>
    """
st.markdown(stage_html, unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# 5. Execution trigger
# ----------------------------------------------------------------------------
if "report" not in st.session_state:
    st.session_state.report = None
if "elapsed_time" not in st.session_state:
    st.session_state.elapsed_time = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

run_clicked = st.button("Let's find an opportunity")

if run_clicked:
    with st.spinner("Handing off between agents..."):
        try:
            start_time = time.time()
            crew_output = run_analysis_pipeline()
            st.session_state.elapsed_time = round(time.time() - start_time, 2)
            st.session_state.report = str(crew_output)
            st.session_state.chat_history = []  # fresh report → fresh chat
        except Exception as e:
            st.error("The pipeline broke mid-handoff.")
            st.code(f"{e}")

# ----------------------------------------------------------------------------
# 6. Report + chat (persisted across reruns via session_state)
# ----------------------------------------------------------------------------
if st.session_state.report:
    st.success("Pipeline complete — all three agents reported back.")

    st.markdown(
        f"""
        <div class="report-meta">
            <span>Strategic brief</span>
            <span>{st.session_state.elapsed_time}s</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="report-panel">', unsafe_allow_html=True)
    st.markdown(st.session_state.report)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("#### Ask about this report")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_question = st.chat_input("e.g. Which uncovered story is the biggest opportunity?")
    if user_question:
        st.session_state.chat_history.append({"role": "user", "content": user_question})
        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = ask_about_report(user_question, st.session_state.report)
            st.markdown(answer)
        st.session_state.chat_history.append({"role": "assistant", "content": answer})

st.markdown(
    '<div class="footnote">Python · Streamlit · CrewAI</div>',
    unsafe_allow_html=True,
)
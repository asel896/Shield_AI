PAGE_CSS = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap" rel="stylesheet">

<style>
/* ─── Temel ─── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    --bg:         #060910;
    --surface:    #0b0f1a;
    --card:       #0f1525;
    --border:     #1c2540;
    --border-glow:#2a3a6e;
    --txt:        #e2e8f8;
    --txt-dim:    #5a6890;
    --txt-mid:    #8a9bc0;
    --accent:     #3d7fff;
    --accent-soft:#1a3a7a;
    --red:        #ff4757;
    --red-soft:   #3a0f18;
    --amber:      #ffa502;
    --amber-soft: #2e1f00;
    --green:      #2ed573;
    --green-soft: #0a2218;
    --purple:     #a78bfa;
    --font-head:  'Syne', sans-serif;
    --font-mono:  'JetBrains Mono', monospace;
}

/* ─── Streamlit Reset ─── */
.stApp { background: var(--bg) !important; color: var(--txt) !important; font-family: var(--font-head) !important; }
.main .block-container { padding: 2rem 2.5rem 4rem !important; max-width: 1400px !important; }
section[data-testid="stSidebar"] { background: var(--surface) !important; border-right: 1px solid var(--border) !important; }
section[data-testid="stSidebar"] .block-container { padding: 1.5rem 1.2rem !important; }
.stTextArea textarea, .stTextInput input {
    background: var(--card) !important;
    color: var(--txt) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    font-family: var(--font-mono) !important;
    font-size: 0.83rem !important;
    transition: border-color .2s;
}
.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(61,127,255,.15) !important;
}
label { color: var(--txt-mid) !important; font-size: 0.78rem !important; font-weight: 600 !important; letter-spacing: .05em !important; text-transform: uppercase !important; }
.stButton > button {
    background: var(--accent) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: var(--font-head) !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    letter-spacing: .04em !important;
    padding: 0.65rem 1.4rem !important;
    width: 100% !important;
    transition: all .2s !important;
}
.stButton > button:hover { background: #5590ff !important; transform: translateY(-1px) !important; box-shadow: 0 8px 24px rgba(61,127,255,.35) !important; }
.stButton > button:active { transform: translateY(0) !important; }
div[data-testid="stProgress"] > div { background: var(--accent) !important; border-radius: 999px !important; }
div[data-testid="stProgress"] > div > div { background: linear-gradient(90deg, var(--accent), var(--purple)) !important; border-radius: 999px !important; }
.stTabs [data-baseweb="tab-list"] { background: transparent !important; border-bottom: 1px solid var(--border) !important; gap: 0 !important; }
.stTabs [data-baseweb="tab"] { background: transparent !important; color: var(--txt-dim) !important; font-family: var(--font-head) !important; font-weight: 600 !important; font-size: 0.82rem !important; letter-spacing: .08em !important; text-transform: uppercase !important; border: none !important; padding: .7rem 1.4rem !important; border-bottom: 2px solid transparent !important; margin-bottom: -1px !important; transition: all .2s !important; }
.stTabs [aria-selected="true"] { color: var(--accent) !important; border-bottom-color: var(--accent) !important; }
.stCheckbox label { text-transform: none !important; font-size: 0.82rem !important; letter-spacing: 0 !important; }
.stRadio label { text-transform: none !important; font-size: 0.85rem !important; letter-spacing: 0 !important; }
.stMetric { background: var(--card) !important; border: 1px solid var(--border) !important; border-radius: 12px !important; padding: 1rem !important; }
.stMetric label { font-size: 0.72rem !important; }
[data-testid="stMetricValue"] { font-family: var(--font-head) !important; font-size: 1.6rem !important; font-weight: 800 !important; }
div[data-testid="stSidebarUserContent"] * { color: var(--txt) !important; }
.stExpander { background: var(--card) !important; border: 1px solid var(--border) !important; border-radius: 10px !important; }
.stExpander summary { font-family: var(--font-head) !important; font-weight: 600 !important; }

/* ─── Hero ─── */
.hero {
    position: relative;
    padding: 2.5rem 2.8rem;
    margin-bottom: 2rem;
    border-radius: 20px;
    background: linear-gradient(135deg, #080d1e 0%, #0a1230 50%, #060910 100%);
    border: 1px solid var(--border-glow);
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 260px; height: 260px;
    background: radial-gradient(circle, rgba(61,127,255,.18) 0%, transparent 70%);
    pointer-events: none;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 20%;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(167,139,250,.1) 0%, transparent 70%);
    pointer-events: none;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: .45rem;
    background: rgba(61,127,255,.12);
    border: 1px solid rgba(61,127,255,.3);
    color: var(--accent);
    font-size: .7rem;
    font-weight: 700;
    letter-spacing: .12em;
    text-transform: uppercase;
    padding: .28rem .8rem;
    border-radius: 999px;
    margin-bottom: 1rem;
}
.hero-badge::before { content: '●'; font-size: .5rem; animation: blink 1.4s infinite; }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.3} }
.hero h1 { font-family: var(--font-head); font-size: 2.6rem; font-weight: 800; color: #fff; line-height: 1.1; letter-spacing: -.03em; margin-bottom: .5rem; }
.hero h1 span { color: var(--accent); }
.hero p { color: var(--txt-dim); font-size: .85rem; font-weight: 400; font-family: var(--font-mono); letter-spacing: .03em; }
.hero-pills { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1.2rem; }
.pill { background: rgba(255,255,255,.04); border: 1px solid var(--border); color: var(--txt-mid); font-size: .7rem; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; padding: .25rem .7rem; border-radius: 6px; }

/* ─── Section Label ─── */
.section-label { font-size: .68rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--txt-dim); margin-bottom: .8rem; display: flex; align-items: center; gap: .5rem; }
.section-label::after { content: ''; flex: 1; height: 1px; background: var(--border); }

/* ─── Risk Panel ─── */
.risk-panel { background: var(--card); border: 1px solid var(--border); border-radius: 16px; padding: 1.5rem; position: sticky; top: 1.5rem; }
.risk-pct { font-family: var(--font-head); font-size: 2rem; font-weight: 800; line-height: 1; }
.risk-label { font-size: .65rem; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: var(--txt-dim); margin-top: .15rem; }

/* ─── Meta Rows ─── */
.meta-row { display: flex; justify-content: space-between; align-items: center; padding: .55rem 0; border-bottom: 1px solid var(--border); font-size: .8rem; }
.meta-row:last-child { border-bottom: none; }
.meta-key { color: var(--txt-dim); font-family: var(--font-mono); font-size: .72rem; }
.meta-val { font-weight: 700; font-family: var(--font-mono); }

/* ─── Bulgu Kartları ─── */
.bulgu-card { background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 1.1rem 1.3rem; margin: .65rem 0; position: relative; overflow: hidden; transition: border-color .2s, transform .15s; }
.bulgu-card:hover { transform: translateX(3px); }
.bulgu-card::before { content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 3px; border-radius: 3px 0 0 3px; }
.bc-critical::before { background: var(--red); }
.bc-high::before     { background: var(--amber); }
.bc-medium::before   { background: #ffdd59; }
.bc-low::before      { background: var(--green); }
.bc-critical { border-color: rgba(255,71,87,.2); }
.bc-high     { border-color: rgba(255,165,2,.2); }
.bc-medium   { border-color: rgba(255,221,89,.15); }
.bc-low      { border-color: rgba(46,213,115,.15); }
.bulgu-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: .6rem; }
.bulgu-title { font-weight: 700; font-size: .88rem; color: var(--txt); }
.bulgu-badge { font-size: .62rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; padding: .2rem .6rem; border-radius: 6px; white-space: nowrap; }
.badge-critical { background: rgba(255,71,87,.15); color: var(--red); }
.badge-high     { background: rgba(255,165,2,.15); color: var(--amber); }
.badge-medium   { background: rgba(255,221,89,.1); color: #ffdd59; }
.badge-low      { background: rgba(46,213,115,.1); color: var(--green); }
.bulgu-desc { font-size: .8rem; color: var(--txt-mid); line-height: 1.6; margin-bottom: .5rem; }
.bulgu-evidence { background: rgba(0,0,0,.3); border: 1px solid var(--border); border-radius: 7px; padding: .35rem .7rem; font-family: var(--font-mono); font-size: .72rem; color: var(--txt-dim); margin-bottom: .5rem; overflow-x: auto; white-space: nowrap; }
.bulgu-tip { font-size: .76rem; color: var(--accent); font-weight: 600; }
.bulgu-score { position: absolute; right: 1.3rem; top: 1.1rem; font-family: var(--font-mono); font-size: .7rem; color: var(--txt-dim); }

/* ─── LLM Panel ─── */
.llm-panel { background: linear-gradient(135deg, #080f20 0%, #0b1228 100%); border: 1px solid rgba(61,127,255,.25); border-radius: 14px; padding: 1.3rem 1.5rem; margin-bottom: 1.2rem; position: relative; overflow: hidden; }
.llm-panel::before { content: ''; position: absolute; top: -30px; right: -30px; width: 120px; height: 120px; background: radial-gradient(circle, rgba(61,127,255,.12) 0%, transparent 70%); }
.llm-label { font-size: .68rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: var(--accent); margin-bottom: .6rem; }
.llm-text { font-size: .84rem; color: var(--txt-mid); line-height: 1.75; }

/* ─── URL Result ─── */
.url-result { display: flex; align-items: center; gap: .7rem; background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: .7rem 1rem; margin: .4rem 0; font-family: var(--font-mono); font-size: .76rem; }
.url-result .url-status-safe   { color: var(--green); font-weight: 700; white-space: nowrap; }
.url-result .url-status-danger { color: var(--red);   font-weight: 700; white-space: nowrap; }
.url-result .url-text { color: var(--txt-dim); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

/* ─── URL Checker Box ─── */
.url-checker-box {
    background: linear-gradient(135deg, #080f20 0%, #0d1530 100%);
    border: 1px solid var(--border-glow);
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.url-checker-box::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 160px; height: 160px;
    background: radial-gradient(circle, rgba(61,127,255,.1) 0%, transparent 70%);
    pointer-events: none;
}
.url-checker-title {
    font-size: .72rem;
    font-weight: 700;
    letter-spacing: .12em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: .5rem;
}
.url-result-inline {
    margin-top: .8rem;
    padding: .75rem 1rem;
    border-radius: 10px;
    font-family: var(--font-mono);
    font-size: .78rem;
    border: 1px solid;
}
.url-result-safe   { background: var(--green-soft); border-color: rgba(46,213,115,.25); color: var(--green); }
.url-result-danger { background: var(--red-soft); border-color: rgba(255,71,87,.25); color: var(--red); }
.url-result-info   { background: rgba(61,127,255,.08); border-color: rgba(61,127,255,.2); color: var(--txt-mid); }

/* ─── Geçmiş ─── */
.hist-item { display: grid; grid-template-columns: 130px 70px 60px 1fr; gap: .8rem; align-items: center; padding: .75rem .5rem; border-bottom: 1px solid var(--border); font-size: .78rem; transition: background .15s; }
.hist-item:hover { background: rgba(255,255,255,.02); border-radius: 8px; }
.hist-date { color: var(--txt-dim); font-family: var(--font-mono); font-size: .7rem; }
.hist-mod  { color: var(--txt-mid); }
.hist-risk { font-weight: 700; font-family: var(--font-head); }
.hist-text { color: var(--txt-dim); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-family: var(--font-mono); font-size: .7rem; }

/* ─── İstatistik ─── */
.stat-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 1rem 1.1rem; text-align: center; }
.stat-num { font-family: var(--font-head); font-size: 1.8rem; font-weight: 800; color: var(--txt); }
.stat-lbl { font-size: .68rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: var(--txt-dim); margin-top: .2rem; }

/* ─── Sidebar Branding ─── */
.sidebar-brand { display: flex; align-items: center; gap: .7rem; padding: .8rem 0 1.4rem; border-bottom: 1px solid var(--border); margin-bottom: 1.2rem; }
.sidebar-brand-icon { width: 36px; height: 36px; background: linear-gradient(135deg, var(--accent), var(--purple)); border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.1rem; }
.sidebar-brand-name { font-family: var(--font-head); font-weight: 800; font-size: 1rem; color: var(--txt); }
.sidebar-brand-ver  { font-family: var(--font-mono); font-size: .65rem; color: var(--txt-dim); }

/* ─── Radio ─── */
.stRadio > div { gap: .5rem !important; }
.stRadio > div > label { background: var(--card) !important; border: 1px solid var(--border) !important; border-radius: 8px !important; padding: .5rem .9rem !important; cursor: pointer !important; transition: all .15s !important; text-transform: none !important; font-size: .83rem !important; letter-spacing: 0 !important; }
.stRadio > div > label:has(input:checked) { border-color: var(--accent) !important; background: rgba(61,127,255,.1) !important; color: var(--accent) !important; }

/* ─── Misc ─── */
hr { border: none !important; border-top: 1px solid var(--border) !important; margin: 1.2rem 0 !important; }
.stSpinner > div { border-top-color: var(--accent) !important; }
details summary::-webkit-details-marker { color: var(--txt-dim) !important; }
</style>
"""
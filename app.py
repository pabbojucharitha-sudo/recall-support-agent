
import streamlit as st
import memory
import agent

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Recall | Support Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOMER DATA
# =========================================================

CUSTOMERS = {
    "priya": {
        "name": "Priya Nair",
        "initials": "PN",
        "company": "Finlytics",
        "role": "Chief Technology Officer",
        "plan": "Pro",
        "location": "AWS ap-south-1",
        "database": "PostgreSQL 14",
        "mood": "Frustrated",
        "ticket": "#4833",
        "description": "API 504 timeouts during peak hours",
        "color": "#E9DDFB",
        "accent": "#9675C9",
        "email": "priya@finlytics.example"
    },
    "krishna": {
        "name": "Krishna Varma",
        "initials": "KV",
        "company": "ShipFast",
        "role": "Operations Lead",
        "plan": "Starter",
        "location": "Not recorded",
        "database": "Not recorded",
        "mood": "Neutral",
        "ticket": "#5044",
        "description": "Webhook signature mismatch",
        "color": "#DCEFE3",
        "accent": "#6C9A7B",
        "email": "krishna@shipfast.example"
    },
    "ananya": {
        "name": "Ananya Rao",
        "initials": "AR",
        "company": "Bluepeak",
        "role": "Finance Manager",
        "plan": "Enterprise",
        "location": "Not recorded",
        "database": "Not recorded",
        "mood": "Polite",
        "ticket": "#5120",
        "description": "Duplicate GST invoice charge",
        "color": "#FBE2E8",
        "accent": "#C77F93",
        "email": "ananya@bluepeak.example"
    }
}

# =========================================================
# PREMIUM UI THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #F8F7FC;
    --surface: #FFFFFF;
    --ink: #302B40;
    --muted: #918BA0;
    --purple: #8870B5;
    --purple-dark: #69528F;
    --lavender: #F0EAF9;
    --sage: #E7F1E9;
    --pink: #F9E9ED;
    --cream: #FFF3E2;
    --line: #EEEAF3;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 0%, #F0EAFB 0%, transparent 34%),
        radial-gradient(ellipse at 95% 12%, #EAF3EC 0%, transparent 28%),
        var(--bg);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F0EAF9 0%, #F7F3FC 55%, #F0F4F0 100%);
    border-right: 1px solid #E9E1F1;
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] * {
    color: #443B57;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    font-size: 13px;
}

[data-testid="stSidebar"] .stButton button {
    background: rgba(255,255,255,0.7);
    border: 1px solid #E4D9F0;
}

/* TYPOGRAPHY */

h1, h2, h3, h4 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--ink);
    letter-spacing: -0.5px;
}

p {
    color: #655F70;
}

.main-title {
    font-family: 'Manrope', sans-serif;
    font-size: 35px;
    font-weight: 800;
    letter-spacing: -1.4px;
    color: #40364F;
    line-height: 1.2;
}

.subtitle {
    font-size: 14px;
    color: #8E879C;
    margin-top: 7px;
    margin-bottom: 25px;
}

.eyebrow {
    text-transform: uppercase;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    color: #927DB3;
    margin-bottom: 9px;
}

.section-title {
    font-family: 'Manrope', sans-serif;
    font-size: 19px;
    font-weight: 800;
    color: #443B55;
    letter-spacing: -0.5px;
    margin-bottom: 4px;
}

.section-subtitle {
    font-size: 12px;
    color: #9891A3;
    margin-bottom: 17px;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    padding: 29px 32px;
    border-radius: 23px;
    margin: 5px 0 23px 0;
    background: linear-gradient(112deg, #E9DFF7 0%, #F2EAF8 48%, #E6F0E8 100%);
    border: 1px solid rgba(255,255,255,0.85);
    box-shadow: 0 10px 35px rgba(94,75,125,0.07);
}

.hero:after {
    content: "✦";
    position: absolute;
    right: 65px;
    top: -42px;
    font-size: 190px;
    color: rgba(255,255,255,0.42);
    transform: rotate(15deg);
}

.hero-tag {
    display: inline-block;
    padding: 6px 11px;
    border-radius: 20px;
    background: rgba(255,255,255,0.65);
    color: #76618F;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.2px;
    margin-bottom: 12px;
}

.hero-title {
    font-family: 'Manrope', sans-serif;
    font-size: 29px;
    font-weight: 800;
    color: #493D5D;
    letter-spacing: -1px;
    position: relative;
    z-index: 1;
}

.hero-description {
    color: #766D83;
    font-size: 13px;
    max-width: 550px;
    line-height: 1.7;
    margin-top: 7px;
    position: relative;
    z-index: 1;
}

/* METRIC CARDS */

.metric-card {
    background: rgba(255,255,255,0.88);
    border: 1px solid #ECE7F2;
    border-radius: 18px;
    padding: 18px 19px;
    min-height: 115px;
    box-shadow: 0 5px 18px rgba(67,51,91,0.035);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 25px rgba(67,51,91,0.08);
}

.metric-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.metric-label {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #9690A1;
}

.metric-icon {
    width: 30px;
    height: 30px;
    border-radius: 10px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 15px;
}

.metric-value {
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    color: #40364F;
    margin-top: 8px;
    line-height: 1.1;
}

.metric-note {
    color: #A19AAA;
    font-size: 11px;
    margin-top: 5px;
}

/* GENERAL CARDS */

.panel {
    background: rgba(255,255,255,0.92);
    border: 1px solid #ECE8F1;
    border-radius: 19px;
    padding: 21px;
    margin-bottom: 15px;
    box-shadow: 0 5px 22px rgba(64,48,89,0.035);
}

.profile-panel {
    background: linear-gradient(145deg, #FFFFFF, #F9F6FD);
    border: 1px solid #ECE5F4;
    border-radius: 21px;
    padding: 23px;
    box-shadow: 0 8px 25px rgba(67,51,91,0.045);
}

.avatar {
    width: 58px;
    height: 58px;
    border-radius: 18px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: 'Manrope', sans-serif;
    font-size: 19px;
    font-weight: 800;
    color: #55466C;
}

.customer-name {
    font-family: 'Manrope', sans-serif;
    font-size: 20px;
    font-weight: 800;
    color: #40364F;
}

.customer-company {
    color: #9891A2;
    font-size: 12px;
    margin-top: 3px;
}

.detail-row {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    padding: 11px 0;
    border-bottom: 1px solid #F0ECF3;
    font-size: 12px;
}

.detail-label {
    color: #9690A1;
}

.detail-value {
    color: #51485F;
    font-weight: 700;
    text-align: right;
}

.info-box {
    padding: 16px;
    border-radius: 15px;
    margin-bottom: 12px;
}

.info-purple { background: #F1EAF9; }
.info-sage { background: #EAF3EC; }
.info-pink { background: #FBECEF; }
.info-cream { background: #FFF4E5; }

.info-heading {
    font-size: 12px;
    font-weight: 800;
    color: #554A66;
    margin-bottom: 6px;
}

.info-content {
    font-size: 12px;
    color: #766F80;
    line-height: 1.65;
}

/* BADGES */

.pill {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 30px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: .3px;
}

.pill-purple { background: #EFE8F8; color: #8065A8; }
.pill-sage { background: #E7F2E9; color: #63876E; }
.pill-pink { background: #F9E9ED; color: #B36E82; }
.pill-cream { background: #FFF1DC; color: #A17C4B; }

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    border-radius: 11px;
    min-height: 41px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 700;
    border: 1px solid #E3D9EE;
    background: #F1EBF8;
    color: #65527F;
    transition: all .2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border-color: #BBA9D5;
    background: #E7DDF3;
    color: #4E3E69;
    transform: translateY(-1px);
}

.stButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primary"] {
    background: linear-gradient(110deg, #9078B7, #A38CBF);
    border: none;
    color: white;
}

.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button[kind="primary"]:hover {
    background: linear-gradient(110deg, #8068A9, #957DB5);
    color: white;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
[data-baseweb="select"] > div {
    border-radius: 11px !important;
    border-color: #E8E2EF !important;
    background: #FFFEFF !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #A995C8 !important;
    box-shadow: 0 0 0 2px rgba(169,149,200,0.13) !important;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 9px;
    border-bottom: 1px solid #ECE7F1;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 10px 10px 0 0;
    color: #898294;
    font-size: 13px;
    font-weight: 700;
    padding: 11px 17px;
}

.stTabs [aria-selected="true"] {
    color: #725C96 !important;
    border-bottom: 3px solid #A38BC3 !important;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #ECE7F1;
    border-radius: 17px;
    padding: 14px 16px;
    box-shadow: 0 3px 12px rgba(64,48,89,0.025);
}

[data-testid="stChatInput"] {
    border-radius: 15px;
}

[data-testid="stChatInput"] textarea {
    font-family: 'DM Sans', sans-serif;
}

/* EXPANDERS */

.streamlit-expanderHeader {
    font-weight: 700;
    color: #5B506B;
    border-radius: 12px;
}

[data-testid="stExpander"] {
    border: 1px solid #ECE7F1;
    border-radius: 13px;
    background: #FFFFFF;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 13px;
}

/* DIVIDER + FOOTER */

hr {
    border-color: #EEEAF2 !important;
}

.footer {
    text-align: center;
    padding: 30px 0 8px;
    color: #AAA3B4;
    font-size: 11px;
    letter-spacing: .3px;
}

/* HIDE STREAMLIT BRANDING */

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SESSION STATE
# =========================================================

if "selected_customer" not in st.session_state:
    st.session_state.selected_customer = "priya"

if "memory_enabled" not in st.session_state:
    st.session_state.memory_enabled = True

if "briefing_results" not in st.session_state:
    st.session_state.briefing_results = {}

if "chat_notice" not in st.session_state:
    st.session_state.chat_notice = ""

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 8px 4px 22px;">
        <div style="font-family:Manrope;font-size:30px;
                    font-weight:800;color:#55466F;">
            ✦ Recall<span style="color:#A38BC3;">.</span>
        </div>
        <div style="font-size:10px;letter-spacing:1.5px;
                    font-weight:800;color:#9285A5;margin-top:3px;">
            SUPPORT INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("#### WORKSPACE")

    selected = st.selectbox(
        "Customer workspace",
        options=list(CUSTOMERS.keys()),
        format_func=lambda key: CUSTOMERS[key]["name"],
        index=list(CUSTOMERS.keys()).index(
            st.session_state.selected_customer
        )
    )

    if selected != st.session_state.selected_customer:
        st.session_state.selected_customer = selected
        st.rerun()

    customer_id = st.session_state.selected_customer
    customer = CUSTOMERS[customer_id]

    st.markdown(f"""
    <div style="background:rgba(255,255,255,.65);
                border:1px solid #E6DDEF;border-radius:15px;
                padding:14px;margin:12px 0 19px;">
        <div style="display:flex;align-items:center;gap:10px;">
            <div class="avatar" style="width:43px;height:43px;
                border-radius:13px;background:{customer['color']};
                font-size:14px;">
                {customer['initials']}
            </div>
            <div>
                <div style="font-weight:800;font-size:13px;
                            color:#4D425E;">
                    {customer['name']}
                </div>
                <div style="font-size:11px;color:#94899F;">
                    {customer['company']}
                </div>
            </div>
        </div>
        <div style="margin-top:12px;">
            <span class="pill pill-purple">{customer['plan']} PLAN</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### MEMORY SETTINGS")

    st.session_state.memory_enabled = st.toggle(
        "Use customer history",
        value=st.session_state.memory_enabled,
        help="Include stored customer memories and the shared playbook in new AI responses."
    )

    if st.session_state.memory_enabled:
        st.markdown(
            '<span class="pill pill-sage">● MEMORY ACTIVE</span>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<span class="pill pill-cream">● MEMORY PAUSED</span>',
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown("#### QUICK ACTIONS")

    if st.button("✦  Generate customer briefing",
                 use_container_width=True):
        with st.spinner("Preparing your briefing..."):
            st.session_state.briefing_results[customer_id] = (
                agent.briefing(customer_id)
            )

    if st.button("↻  Clear conversation",
                 use_container_width=True):
        memory.clear_customer_conversations(customer_id)
        st.session_state.chat_notice = (
            f"Conversation cleared for {customer['name']}."
        )
        st.session_state.briefing_results.pop(customer_id, None)
        st.rerun()

    st.divider()

    st.markdown("""
    <div style="padding:8px 3px;color:#94899F;font-size:10px;
                line-height:1.9;">
        POWERED BY<br>
        <b style="color:#79649B;">GEMINI AI</b>
        &nbsp; · &nbsp;
        <b style="color:#668B73;">SQLITE MEMORY</b>
        <br><br>
        <span style="font-size:10px;">A little more context.
        A lot better support.</span>
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# LOAD CUSTOMER DATA
# =========================================================

memories = memory.get_memories(customer_id)
messages = memory.get_recent_messages(customer_id, limit=100)
resolutions = memory.get_resolutions(customer_id)

# =========================================================
# MAIN HERO
# =========================================================

st.markdown("""
<div class="eyebrow">YOUR CUSTOMER SUCCESS COMMAND CENTRE</div>
<div class="main-title">Good to have you here. ✨</div>
<div class="subtitle">
    A smarter support experience starts with remembering what matters.
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="hero">
    <div class="hero-tag">✦ RECALL INTELLIGENCE</div>
    <div class="hero-title">Every customer has a story.</div>
    <div class="hero-description">
        Recall remembers the details, understands the context,
        and helps your team deliver support that feels personal —
        without making customers repeat themselves.
    </div>
</div>
""", unsafe_allow_html=True)

# =========================================================
# METRIC CARDS
# =========================================================

def metric_card(label, value, note, icon, color):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-top">
            <div class="metric-label">{label}</div>
            <div class="metric-icon" style="background:{color};">
                {icon}
            </div>
        </div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    metric_card("CUSTOMER", customer["initials"],
                customer["name"], "♙", "#F0EAF9")

with c2:
    metric_card("SAVED MEMORIES", len(memories),
                "Customer history entries", "✦", "#EAF3EC")

with c3:
    metric_card("CONFIRMED FIXES", len(resolutions),
                "Successful resolutions", "✓", "#FFF1E0")

with c4:
    metric_card("MESSAGES", len(messages),
                "Saved conversation messages", "☰", "#F9E9ED")

st.write("")

# =========================================================
# MAIN NAVIGATION
# =========================================================

chat_tab, profile_tab, memory_tab = st.tabs([
    "✧  Support Studio",
    "♙  Customer 360",
    "◈  Memory Centre"
])

# =========================================================
# TAB 1: SUPPORT STUDIO
# =========================================================

with chat_tab:

    left, right = st.columns([1.8, 1], gap="large")

    with left:

        st.markdown("""
        <div class="section-title">Support Studio</div>
        <div class="section-subtitle">
            Continue the conversation with full customer context.
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="panel" style="padding:15px 18px;">
            <div style="display:flex;align-items:center;gap:12px;">
                <div class="avatar" style="background:{customer['color']};
                     width:45px;height:45px;border-radius:14px;">
                    {customer['initials']}
                </div>
                <div style="flex:1;">
                    <div class="customer-name" style="font-size:15px;">
                        {customer['name']}
                    </div>
                    <div class="customer-company">
                        {customer['company']} · {customer['role']}
                    </div>
                </div>
                <span class="pill pill-sage">● ACTIVE</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.session_state.chat_notice:
            st.success(st.session_state.chat_notice)
            st.session_state.chat_notice = ""

        if not messages:
            st.markdown("""
            <div class="panel" style="text-align:center;padding:35px 20px;">
                <div style="font-size:35px;">✦</div>
                <div style="font-family:Manrope;font-weight:800;
                            font-size:17px;color:#514563;margin-top:9px;">
                    Your conversation starts here
                </div>
                <div style="font-size:12px;color:#9891A2;margin-top:7px;">
                    Ask Recall anything about this customer's issue.
                    Their saved history can provide the context.
                </div>
            </div>
            """, unsafe_allow_html=True)

        for item in messages:
            role = item["role"]

            if role not in ("user", "assistant"):
                continue

            with st.chat_message(
                role,
                avatar="👤" if role == "user" else "✦"
            ):
                st.markdown(item["message"])

        prompt = st.chat_input(
            f"Message {customer['name']}..."
        )

        if prompt:
            with st.spinner("Recall is thinking..."):
                try:
                    reply, customer_context, playbook, warnings = (
                        agent.respond(
                            customer_id,
                            prompt,
                            use_memory=st.session_state.memory_enabled
                        )
                    )

                    if warnings:
                        for warning in warnings:
                            st.error(warning)
                    else:
                        st.rerun()

                except Exception as error:
                    st.error(f"Something went wrong: {error}")

    with right:

        st.markdown("""
        <div class="section-title">Customer context</div>
        <div class="section-subtitle">
            Important details Recall already knows.
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="panel">
            <div class="eyebrow">CURRENT SUPPORT TICKET</div>
            <div style="font-family:Manrope;font-size:23px;
                        font-weight:800;color:#493F59;">
                {customer['ticket']}
            </div>
            <div style="font-size:13px;font-weight:700;
                        color:#5C526B;margin-top:8px;">
                {customer['description']}
            </div>
            <div style="margin-top:13px;">
                <span class="pill pill-purple">OPEN ISSUE</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        mood_class = (
            "info-pink" if customer["mood"] == "Frustrated"
            else "info-sage"
        )

        st.markdown(f"""
        <div class="info-box {mood_class}">
            <div class="info-heading">CUSTOMER SENTIMENT</div>
            <div style="font-family:Manrope;font-size:18px;
                        font-weight:800;color:#51465F;">
                {customer['mood']}
            </div>
            <div class="info-content">
                Keep this customer's experience in mind while responding.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box info-purple">
            <div class="info-heading">MEMORY SNAPSHOT</div>
            <div class="info-content">
                <b>{len(memories)}</b> stored memory entries<br>
                <b>{len(resolutions)}</b> confirmed customer fixes<br>
                <b>{len(messages)}</b> conversation messages
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-box info-cream">
            <div class="info-heading">WHY RECALL?</div>
            <div class="info-content">
                No repeated questions. No forgotten fixes.
                Just support that understands the customer.
            </div>
        </div>
        """, unsafe_allow_html=True)

# =========================================================
# TAB 2: CUSTOMER 360
# =========================================================

with profile_tab:

    st.markdown("""
    <div class="section-title">Customer 360</div>
    <div class="section-subtitle">
        One place for the customer's profile, environment and history.
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1.1, 1], gap="large")

    with left:

        st.markdown(f"""
        <div class="profile-panel">
            <div style="display:flex;align-items:center;gap:15px;">
                <div class="avatar" style="background:{customer['color']};
                    width:65px;height:65px;font-size:20px;">
                    {customer['initials']}
                </div>
                <div>
                    <div class="customer-name">{customer['name']}</div>
                    <div class="customer-company">{customer['company']}</div>
                    <div style="margin-top:8px;">
                        <span class="pill pill-purple">{customer['plan']} PLAN</span>
                    </div>
                </div>
            </div>
            <div style="margin-top:21px;">
                <div class="detail-row">
                    <span class="detail-label">Designation</span>
                    <span class="detail-value">{customer['role']}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Company</span>
                    <span class="detail-value">{customer['company']}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Cloud environment</span>
                    <span class="detail-value">{customer['location']}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Database</span>
                    <span class="detail-value">{customer['database']}</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Latest ticket</span>
                    <span class="detail-value">{customer['ticket']}</span>
                </div>
                <div class="detail-row" style="border-bottom:none;">
                    <span class="detail-label">Sentiment</span>
                    <span class="detail-value">{customer['mood']}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class="section-title">Support overview</div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box info-pink">
            <div class="info-heading">LATEST KNOWN ISSUE</div>
            <div class="info-content" style="font-size:14px;
                font-weight:700;color:#594A5C;">
                {customer['description']}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box info-sage">
            <div class="info-heading">CUSTOMER HISTORY</div>
            <div class="info-content">
                Recall currently has <b>{len(memories)}</b> saved
                memories for this customer.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-box info-purple">
            <div class="info-heading">THE RECALL ADVANTAGE</div>
            <div class="info-content">
                Customer preferences, previous issues, failed attempts
                and confirmed fixes stay available for future support.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("### Stored customer history")

    if memories:
        for item in reversed(memories):
            category = item["category"].replace("_", " ").title()

            with st.expander(f"✦  {category}"):
                st.write(item["content"])
                st.caption(item["created_at"])
    else:
        st.info("No customer memories have been saved yet.")

# =========================================================
# TAB 3: MEMORY CENTRE
# =========================================================

with memory_tab:

    st.markdown("""
    <div class="section-title">Memory & Knowledge Centre</div>
    <div class="section-subtitle">
        The knowledge that makes every future interaction smarter.
    </div>
    """, unsafe_allow_html=True)

    m1, m2 = st.columns(2)

    with m1:
        metric_card(
            "CUSTOMER MEMORIES",
            len(memories),
            "Personal customer history",
            "✦",
            "#F0EAF9"
        )

    with m2:
        metric_card(
            "CONFIRMED RESOLUTIONS",
            len(resolutions),
            "Verified customer fixes",
            "✓",
            "#EAF3EC"
        )

    st.write("")

    st.markdown("### Customer memory")

    if memories:
        for item in reversed(memories):
            st.markdown(f"""
            <div class="panel">
                <div class="eyebrow">
                    {item['category'].replace('_', ' ').upper()}
                </div>
                <div style="font-size:13px;line-height:1.7;
                            color:#5F576B;">
                    {item['content']}
                </div>
                <div style="font-size:10px;color:#A39BAE;
                            margin-top:10px;">
                    SAVED · {item['created_at']}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No stored customer memories.")

    st.divider()

    st.markdown("### Confirmed resolutions")

    if resolutions:
        for item in resolutions:
            st.markdown(f"""
            <div class="info-box info-sage">
                <div class="info-heading">✓ CONFIRMED FIX</div>
                <div style="font-weight:800;font-size:13px;
                            color:#4D6654;margin-bottom:8px;">
                    {item['issue']}
                </div>
                <div class="info-content">
                    {item['solution']}
                </div>
                <div style="font-size:10px;color:#8B9E8F;
                            margin-top:9px;">
                    {item['created_at']}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No confirmed resolutions for this customer yet.")

    st.divider()

    st.markdown("### Shared support playbook")

    shared = memory.get_shared_resolutions()

    if shared:
        for item in shared:
            st.markdown(f"""
            <div class="info-box info-cream">
                <div class="info-heading">SHARED KNOWLEDGE</div>
                <div style="font-weight:800;font-size:13px;
                            color:#79613F;margin-bottom:7px;">
                    {item['issue']}
                </div>
                <div class="info-content">
                    {item['solution']}
                </div>
                <div style="font-size:10px;color:#A58C68;
                            margin-top:9px;">
                    STORED FROM · {item['customer_id'].upper()}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Confirmed solutions will appear here.")

# =========================================================
# CUSTOMER BRIEFING
# =========================================================

if customer_id in st.session_state.briefing_results:

    st.divider()

    st.markdown("""
    <div class="section-title">✦ Customer briefing</div>
    <div class="section-subtitle">
        AI-generated summary of the customer's support history.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        st.session_state.briefing_results[customer_id]
    )

# =========================================================
# CLOSE THE LOOP
# =========================================================

st.divider()

st.markdown("""
<div class="section-title">Close the loop ✧</div>
<div class="section-subtitle">
    Save a confirmed solution so Recall can use it in future support.
</div>
""", unsafe_allow_html=True)

with st.form("resolution_form"):

    issue = st.text_input(
        "Issue",
        placeholder="Example: Webhook signature mismatch"
    )

    fix = st.text_area(
        "Confirmed solution",
        placeholder="Describe the solution that successfully fixed the issue."
    )

    submitted = st.form_submit_button(
        "✓  Save confirmed resolution",
        use_container_width=True
    )

    if submitted:

        if not issue.strip() or not fix.strip():
            st.warning("Please enter both the issue and its confirmed solution.")

        else:
            try:
                agent.mark_resolved(customer_id, issue, fix)

                st.success(
                    f"Resolution saved for {customer['name']}!"
                )

                st.rerun()

            except Exception as error:
                st.error(f"Could not save resolution: {error}")

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    ✦ RECALL &nbsp; · &nbsp;
    EVERY CUSTOMER REMEMBERED, EVERY INTERACTION MEANINGFUL.
    <br>
    <span style="font-size:10px;">
        Built with Gemini AI and SQLite Memory
    </span>
</div>
""", unsafe_allow_html=True)

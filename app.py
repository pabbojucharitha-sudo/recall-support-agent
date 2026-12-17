import streamlit as st
from agent import respond, mark_resolved, briefing

st.set_page_config(page_title="Recall Support Agent", page_icon="🧠", layout="wide")
st.title("🧠 Recall: a support agent that never makes you repeat yourself")

# ---------- Sidebar ----------
st.sidebar.header("Controls")
cust = st.sidebar.selectbox("Customer", ["priya", "rahul", "ananya", "new_customer", "vikram_new"])
mem = st.sidebar.toggle("Hindsight memory ON", value=True)
st.sidebar.caption("Turn memory OFF to see the generic, forgetful agent.")

if st.sidebar.button("📋 Generate agent briefing"):
    with st.spinner("Reflecting on customer history..."):
        st.sidebar.info(briefing(cust))

st.sidebar.divider()
st.sidebar.subheader("Close the loop")
issue = st.sidebar.text_input("Issue", placeholder="e.g. 504 timeouts at peak")
fix = st.sidebar.text_input("Fix that worked", placeholder="e.g. PgBouncer pooling")
if st.sidebar.button("✅ Mark resolved"):
    if issue and fix:
        mark_resolved(cust, issue, fix)
        st.sidebar.success("Saved to customer memory and shared playbook.")
    else:
        st.sidebar.warning("Fill in both fields.")

# ---------- Chat ----------
if "chat" not in st.session_state:
    st.session_state.chat = {}
chat = st.session_state.chat.setdefault((cust, mem), [])

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"Chat with {cust}  |  Memory: {'ON 🟢' if mem else 'OFF 🔴'}")
    for role, text in chat:
        st.chat_message(role).write(text)

    msg = st.chat_input("Type the customer's message...")
    if msg:
        chat.append(("user", msg))
        st.chat_message("user").write(msg)
        with st.spinner("Thinking..."):
            reply, cm, pb = respond(cust, msg, use_memory=mem)
        chat.append(("assistant", reply))
        st.chat_message("assistant").write(reply)
        st.session_state.last = (cm, pb)

with col2:
    st.subheader("🧠 What the agent remembered")
    cm, pb = st.session_state.get("last", ([], []))
    st.caption("Customer memory")
    if cm:
        for t in cm:
            st.write("• " + t)
    else:
        st.write("_nothing recalled yet_")
    st.caption("Shared playbook")
    if pb:
        for t in pb:
            st.write("• " + t)
    else:
        st.write("_nothing recalled yet_")

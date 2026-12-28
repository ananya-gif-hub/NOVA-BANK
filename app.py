"""NOVA BANK browser portfolio demo. No real bank connections."""
import streamlit as st
from demo_bank import Bank

st.set_page_config(page_title="NOVA BANK | Portfolio demo", page_icon="✦", layout="wide")
if "bank" not in st.session_state:
    st.session_state.bank = Bank()
    st.session_state.generation = 0
b = st.session_state.bank
g = st.session_state.generation

def money(n):
    if b.hide:
        return "₹ •••••"
    return f"{'−' if n < 0 else ''}₹{abs(n)/100:,.2f}"

def action(fn, *args, message="Demo operation completed."):
    try:
        fn(*args)
    except ValueError as e:
        st.error(str(e))
    else:
        st.session_state.notice = message
        st.rerun()

def toggle_value(mapping, key):
    mapping[key] = not mapping[key]

def amount(label, value=1000.0, key=None, minimum=0.01, maximum=1_000_000.0):
    return st.number_input(label, min_value=minimum, max_value=maximum, value=float(value),
                           step=100.0, format="%.2f", key=f"{g}-{key or label}")

def history(rows):
    if not rows:
        st.info("No matching demo transactions.")
        return
    st.dataframe([{"Date": t["date"], "Description": t["description"],
                   "Category": t["category"], "Amount": money(t["amount"]),
                   "Method": t["method"]} for t in rows], hide_index=True, use_container_width=True)

with st.sidebar:
    st.title("✦ NOVA BANK")
    st.caption("Interactive university project")
    page = st.radio("Workspace", ["Dashboard", "My Cards", "Payments", "AutoPay",
                    "Transactions", "Savings Goals", "Insights", "Settings"])
    st.divider()
    st.caption("Fictional customer: Alex Morgan")
    if st.button("Reset demo session", key=f"reset-{g}"):
        st.session_state.bank = Bank()
        st.session_state.generation += 1
        st.session_state.notice = "Demo restored to its starting values."
        st.rerun()

st.title(page)
st.info("SIMULATION ONLY · No real bank, money movement, authentication, or financial services. Do not enter real banking or personal information.")
if msg := st.session_state.pop("notice", None):
    st.success(msg)

if page == "Dashboard":
    st.subheader("Welcome, Alex")
    a,c,d = st.columns(3)
    a.metric("Available balance", money(b.balance))
    c.metric("Credit card bill", money(b.credit_due))
    d.metric("Total goal savings", money(sum(x["saved"] for x in b.goals.values())))
    left,right = st.columns(2)
    with left:
        st.subheader("Your virtual cards")
        for kind, card in b.cards.items():
            with st.container(border=True):
                st.markdown(f"**NOVA {kind} · •••• {card['last4']}**")
                st.caption("Fictional card · Frozen" if card["frozen"] else "Fictional card · Active")
                st.write("Daily limit", money(card["limit"]))
    with right:
        st.subheader("Upcoming recurring bills")
        for m in b.mandates.values():
            if m["active"]:
                st.write(f"{m['name']} · Day {m['day']} · {money(m['amount'])}")
    st.subheader("Recent activity")
    history(b.transactions[:6])

elif page == "My Cards":
    kind = st.radio("Virtual card", ["Debit", "Credit"], horizontal=True)
    card = b.cards[kind]
    left,right = st.columns(2)
    with left:
        with st.container(border=True):
            st.markdown(f"### NOVA {kind}")
            st.markdown(f"#### •••• •••• •••• {card['last4']}")
            st.caption("ALEX MORGAN · FICTIONAL")
            st.write("Frozen" if card["frozen"] else "Active")
            st.write("Current daily limit:", money(card["limit"]))
        with st.form(f"limit-{g}-{kind}"):
            new = amount("Daily limit (₹)", card["limit"]/100, f"limit-{kind}", 500.0, 200000.0)
            if st.form_submit_button("Save demo limit"):
                action(b.set_limit, kind, new)
        if kind == "Credit":
            st.metric("Outstanding credit bill", money(b.credit_due))
            st.caption("Credit limit: " + money(b.credit_max))
            with st.form(f"credit-{g}"):
                value = amount("Bill payment amount (₹)", 100.0, "credit")
                if st.form_submit_button("Pay simulated bill"):
                    action(b.pay_credit, value)
    with right:
        st.subheader("Card controls")
        st.caption("Settings are simulated; no card network or card purchase engine is connected.")
        for key,label in [("frozen","Freeze card"),("online","Online payments"),("contactless","Contactless"),("international","International usage")]:
            st.write(f"{label}: **{'On' if card[key] else 'Off'}**")
            if st.button(f"{'Turn off' if card[key] else 'Turn on'} {label}", key=f"{kind}-{key}"):
                action(toggle_value, card, key, message="Card preference updated.")

elif page == "Payments":
    st.metric("Available balance", money(b.balance))
    mode = st.radio("Operation", ["Transfer","Deposit","Withdraw"], horizontal=True)
    with st.form(f"payment-{g}-{mode}"):
        recipient = st.selectbox("Fictional beneficiary", ["Jordan Smith (demo)","Taylor Reed (demo)"]) if mode == "Transfer" else None
        value = amount("Amount (₹)", key=f"payment-{mode}")
        if st.form_submit_button(f"Simulate {mode.lower()}", type="primary"):
            action(b.move, mode, value, recipient, message=f"Simulated {mode.lower()} recorded. No real money moved.")

elif page == "AutoPay":
    active = [m for m in b.mandates.values() if m["active"]]
    c,d = st.columns(2)
    c.metric("Active mandates", len(active))
    d.metric("Monthly demo commitment", money(sum(m["amount"] for m in active)))
    st.caption("Pay now records a manual simulated payment; no automatic scheduling or external payments occur.")
    for key,m in list(b.mandates.items()):
        with st.container(border=True):
            st.write(f"**{m['name']}** · {money(m['amount'])} · Day {m['day']}")
            st.caption(f"{'Active' if m['active'] else 'Paused'} · Last paid: {m['last_paid'] or 'Not yet'}")
            a,c,d = st.columns(3)
            if a.button("Pause" if m["active"] else "Activate", key=f"pause-{key}"):
                action(toggle_value, m, "active")
            if c.button("Pay now", key=f"pay-{key}", disabled=not m["active"]):
                action(b.pay_mandate, key)
            if d.button("Remove", key=f"remove-{key}"):
                action(b.mandates.pop, key, message="Demo mandate removed.")
    with st.form(f"new-mandate-{g}"):
        st.subheader("Add demo mandate")
        name = st.selectbox("Fictional bill", ["Music subscription","Internet bill","Water bill","Fitness subscription"])
        value = amount("Monthly amount (₹)", 499.0, "mandate")
        day = st.number_input("Payment day", min_value=1, max_value=28, value=15, step=1)
        if st.form_submit_button("Create mandate"):
            action(b.add_mandate, name, value, day)

elif page == "Transactions":
    a,c = st.columns(2)
    query = a.text_input("Search demo transactions", placeholder="Try Shopping or Deposit", key=f"search-{g}")
    categories = ["All"] + sorted({t["category"] for t in b.transactions})
    category = c.selectbox("Category", categories, key=f"category-{g}")
    history(b.search(query,category))

elif page == "Savings Goals":
    st.metric("Available balance", money(b.balance))
    for name,goal in b.goals.items():
        with st.container(border=True):
            st.subheader(name)
            if not b.hide:
                st.progress(goal["saved"]/goal["target"], text=f"{money(goal['saved'])} of {money(goal['target'])}")
            else:
                st.caption("Progress hidden")
            with st.form(f"goal-{g}-{name}"):
                value = amount("Contribution (₹)", 500.0, name)
                if st.form_submit_button("Fund demo goal"):
                    action(b.fund_goal, name, value)

elif page == "Insights":
    st.subheader("Illustrative six-month spending trend")
    st.caption("Sample values, not calculated historical data.")
    if b.hide:
        st.info("Charts hidden while amount privacy is enabled.")
    else:
        st.bar_chart({"Month":["Jun","Jul","Aug","Sep","Oct","Nov"], "Sample spending (₹)":[21000,17500,28600,24300,34400,26300]}, x="Month", y="Sample spending (₹)")
        st.subheader("Current demo transaction outflows")
        st.caption("Includes transfers, goal funding and bill payments; this is not a real spending report.")
        totals = b.outflows()
        if totals:
            st.bar_chart({"Category":list(totals), "Outflows (₹)":[n/100 for n in totals.values()]}, x="Category", y="Outflows (₹)")

elif page == "Settings":
    st.subheader("Fictional account profile")
    st.write("Alex Morgan · Demo Savings · •••• 4021")
    st.caption("No login or personal data is requested in the web version.")
    if st.button("Show money amounts" if b.hide else "Hide money amounts"):
        b.hide = not b.hide
        st.rerun()
    st.caption("Amount masking is a display preference, not a security feature.")
    if st.button("Disable sample notifications" if b.notifications else "Enable sample notifications"):
        b.notifications = not b.notifications
        st.rerun()
    if b.notifications:
        st.info("Sample notification: your fictional statement is ready.")
    st.caption("Reset the session using the sidebar to restore the initial demo data.")

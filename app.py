"""NOVA BANK browser portfolio demo. No real bank connections."""
import streamlit as st
from demo_bank import Bank
from html import escape

st.set_page_config(page_title="NOVA BANK | Portfolio demo", page_icon="✦", layout="wide")

# Static styles only; no custom JavaScript or external resources.
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {background: linear-gradient(145deg,#f4f6ff 0%,#f7f9fc 52%,#eef9f7 100%);}
[data-testid="stHeader"] {background: transparent;}
[data-testid="stSidebar"] {background: linear-gradient(165deg,#10182d 0%,#222850 69%,#323369 100%);}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label {
    color: #eef1ff !important;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:#c0c9e8 !important;}
[data-testid="stSidebar"] [role="radiogroup"] {gap:.24rem;}
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding:.48rem .72rem; border-radius:10px; transition:background .15s;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover,
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background:#414583; box-shadow:inset 3px 0 #a9a1ff;
}
[data-testid="stSidebar"] button {background:#303c67;color:white;border-color:#8290ba;}
[data-testid="stSidebar"] button:hover {background:#454d8c;color:white;}
[data-testid="stSidebarCollapseButton"] svg {color:#e4e9ff;}
[data-testid="stMainBlockContainer"] {padding-top:2.8rem;max-width:1300px;}
[data-testid="stMainBlockContainer"] h1 {color:#16213d;letter-spacing:-.045em;}
[data-testid="stMainBlockContainer"] h2,[data-testid="stMainBlockContainer"] h3 {color:#253252;letter-spacing:-.025em;}
[data-testid="stMetric"] {background:linear-gradient(120deg,#fff,#f0eeff);border:1px solid #e3e0fb;padding:1.1rem;border-radius:16px;}
[data-testid="stMetricValue"] {color:#302e82;}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius:16px;background:#fff;box-shadow:0 8px 24px #24365a0b;}
[data-testid="stForm"] {border-color:#e1e4f3;border-radius:14px;background:#fff;}
[data-testid="stBaseButton-primary"] {background:#655cf5;border-color:#655cf5;border-radius:10px;color:white;}
[data-testid="stBaseButton-primary"]:hover {background:#5046df;border-color:#5046df;color:white;}
[data-testid="stBaseButton-secondary"] {border-radius:10px;}
[data-testid="stAlert"] {border-radius:12px;}
.nova-brand {font-size:1.25rem;font-weight:800;letter-spacing:.10em;color:#fff;margin:0 0 .3rem;}
.nova-brand strong {color:#bfb6ff;}
.nova-stat {position:relative;overflow:hidden;min-height:132px;padding:1.12rem 1.2rem;border-radius:18px;color:#fff!important;box-shadow:0 9px 24px #172a5421;margin-bottom:.4rem;}
.nova-stat:after {content:"";position:absolute;width:150px;height:150px;right:-64px;bottom:-81px;border:24px solid #ffffff15;border-radius:50%;pointer-events:none;}
.nova-stat-balance {background:linear-gradient(125deg,#352b9a,#6251df);}
.nova-stat-credit {background:linear-gradient(125deg,#233a71,#4262a4);}
.nova-stat-savings {background:linear-gradient(125deg,#095d58,#16816e);}
.nova-stat-label {font-size:.86rem;font-weight:600;letter-spacing:.015em;color:#f4f3ff;}
.nova-stat-value {font-size:clamp(1.25rem,2.5vw,2rem);font-weight:760;margin:.6rem 0 .4rem;letter-spacing:-.04em;overflow-wrap:anywhere;font-variant-numeric:tabular-nums;}
.nova-stat-note {font-size:.78rem;color:#f0f2ff;}
.nova-card {position:relative;overflow:hidden;border-radius:19px;padding:1.25rem 1.35rem;color:#fff;min-height:168px;box-shadow:0 10px 26px #262c6b29;margin:.35rem 0 .7rem;}
.nova-card:before,.nova-card:after {content:"";position:absolute;border:1px solid #ffffff40;border-radius:50%;width:235px;height:235px;right:-75px;top:-90px;pointer-events:none;}
.nova-card:after {width:185px;height:185px;right:-50px;top:-65px;}
.nova-debit {background:linear-gradient(135deg,#33258a,#6853df 65%,#8c6cde);}
.nova-credit {background:linear-gradient(135deg,#10273d,#185762 65%,#188373);}
.nova-card-top,.nova-card-bottom {display:flex;justify-content:space-between;align-items:center;gap:8px;position:relative;z-index:1;flex-wrap:wrap;}
.nova-card-top {font-size:.8rem;font-weight:700;letter-spacing:.06em;}
.nova-card-number {font-size:clamp(1rem,2.2vw,1.5rem);font-weight:650;letter-spacing:.11em;margin:1.25rem 0 1rem;position:relative;z-index:1;}
.nova-card-bottom {font-size:.75rem;color:#f3f4ff;letter-spacing:.035em;}
.nova-card-chip {display:inline-block;width:26px;height:19px;border-radius:5px;background:linear-gradient(135deg,#fff0b8,#cba252);border:1px solid #fff3c3;}
.nova-state {display:inline-block;padding:.25rem .55rem;background:#ffffff26;border:1px solid #ffffff70;border-radius:20px;font-size:.72rem;font-weight:650;}
.nova-bill {display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #e4e8f4;padding:.9rem 1rem;border-radius:12px;margin-bottom:.55rem;}
.nova-bill-icon {display:grid;place-items:center;flex-shrink:0;width:38px;height:38px;border-radius:11px;font-weight:800;color:#4432a0;background:#eae6ff;}
.nova-bill-name {font-weight:650;color:#202d4b;font-size:.92rem;}
.nova-bill-date {color:#586781;font-size:.77rem;}
.nova-bill-amount {margin-left:auto;font-weight:700;color:#253252;text-align:right;flex-shrink:0;}
@media(max-width:640px){[data-testid="stMainBlockContainer"]{padding:2.4rem 1rem 1rem;}.nova-stat{min-height:112px;}.nova-bill{flex-wrap:wrap;}.nova-card{min-height:145px;}}
</style>
""", unsafe_allow_html=True)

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


def stat_tile(label, value, note, variant):
    st.markdown(
        f'<div class="nova-stat nova-stat-{variant}"><div class="nova-stat-label">{escape(label)}</div>'
        f'<div class="nova-stat-value">{escape(value)}</div><div class="nova-stat-note">{escape(note)}</div></div>',
        unsafe_allow_html=True,
    )

def virtual_card(kind, card):
    variant = "debit" if kind == "Debit" else "credit"
    status = "Frozen" if card["frozen"] else "Active"
    st.markdown(
        f'<div class="nova-card nova-{variant}"><div class="nova-card-top"><span>✦ NOVA BANK · {escape(kind.upper())}</span>'
        f'<span class="nova-card-chip" aria-hidden="true"></span><span class="nova-state">{status}</span></div>'
        f'<div class="nova-card-number">•••• •••• •••• {escape(card["last4"])}</div>'
        '<div class="nova-card-bottom"><span>ALEX MORGAN</span><span>FICTIONAL CARD</span></div></div>',
        unsafe_allow_html=True,
    )

def bill_tile(m):
    name = escape(m["name"])
    st.markdown(
        f'<div class="nova-bill"><div class="nova-bill-icon">{name[:1].upper()}</div>'
        f'<div><div class="nova-bill-name">{name}</div><div class="nova-bill-date">Due on day {m["day"]}</div></div>'
        f'<div class="nova-bill-amount">{escape(money(m["amount"]))}</div></div>', unsafe_allow_html=True,
    )

with st.sidebar:
    st.markdown('<div class="nova-brand"><strong>✦</strong> NOVA BANK</div>', unsafe_allow_html=True)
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
    with a:
        stat_tile("Available balance", money(b.balance), "Demo savings account", "balance")
    with c:
        stat_tile("Credit card bill", money(b.credit_due), "Outstanding demo balance", "credit")
    with d:
        stat_tile("Total goal savings", money(sum(x["saved"] for x in b.goals.values())), "Across your saving goals", "savings")
    left,right = st.columns(2)
    with left:
        st.subheader("Your virtual cards")
        for kind, card in b.cards.items():
            with st.container(border=True):
                virtual_card(kind, card)
                st.write("Daily limit", money(card["limit"]))
    with right:
        st.subheader("Upcoming recurring bills")
        for m in b.mandates.values():
            if m["active"]:
                bill_tile(m)
    st.subheader("Recent activity")
    history(b.transactions[:6])

elif page == "My Cards":
    kind = st.radio("Virtual card", ["Debit", "Credit"], horizontal=True)
    card = b.cards[kind]
    left,right = st.columns(2)
    with left:
        with st.container(border=True):
            virtual_card(kind, card)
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
        st.bar_chart({"Month":["06 Jun","07 Jul","08 Aug","09 Sep","10 Oct","11 Nov"], "Sample spending (₹)":[21000,17500,28600,24300,34400,26300]}, x="Month", y="Sample spending (₹)", color="#655CF5")
        st.subheader("Current demo transaction outflows")
        st.caption("Includes transfers, goal funding and bill payments; this is not a real spending report.")
        totals = b.outflows()
        if totals:
            st.bar_chart({"Category":list(totals), "Outflows (₹)":[n/100 for n in totals.values()]}, x="Category", y="Outflows (₹)", color="#16816E")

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

import streamlit as st
import json
import os
from datetime import datetime

# ─────────────────────────────────────────────
#  DATA PERSISTENCE  (replaces File Handling)
# ─────────────────────────────────────────────
CURRENCIES_FILE = "currencies.json"
HISTORY_FILE    = "history.json"

DEFAULT_CURRENCIES = [
    {"code": "USD", "rate": 1.0},
    {"code": "PKR", "rate": 280.0},
    {"code": "EUR", "rate": 0.92},
    {"code": "AED", "rate": 3.67},
    {"code": "GBP", "rate": 0.79},
    {"code": "SAR", "rate": 3.75},
]

def load_currencies():
    if os.path.exists(CURRENCIES_FILE):
        with open(CURRENCIES_FILE, "r") as f:
            return json.load(f)
    save_currencies(DEFAULT_CURRENCIES)
    return DEFAULT_CURRENCIES

def save_currencies(data):
    with open(CURRENCIES_FILE, "w") as f:
        json.dump(data, f, indent=2)

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(data):
    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ─────────────────────────────────────────────
#  SESSION STATE INIT
# ─────────────────────────────────────────────
if "currencies" not in st.session_state:
    st.session_state.currencies = load_currencies()
if "history" not in st.session_state:
    st.session_state.history = load_history()
if "role" not in st.session_state:
    st.session_state.role = None   # None | "admin" | "customer"

# ─────────────────────────────────────────────
#  CUSTOM CSS — DARK PROFESSIONAL THEME
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Root palette ── */
:root {
    --bg-dark:    #0d1117;
    --bg-card:    #161b22;
    --bg-hover:   #1f2937;
    --accent:     #00d4aa;
    --accent2:    #3b82f6;
    --danger:     #ef4444;
    --text-main:  #e6edf3;
    --text-muted: #8b949e;
    --border:     #30363d;
}

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: var(--bg-dark) !important;
    color: var(--text-main) !important;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * { color: var(--text-main) !important; }

/* ── Main content background ── */
.main .block-container {
    background: var(--bg-dark);
    padding-top: 2rem;
}

/* ── Cards ── */
.ex-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color .2s;
}
.ex-card:hover { border-color: var(--accent); }

/* ── Stat boxes ── */
.stat-box {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem 1rem;
    text-align: center;
    border-top: 3px solid var(--accent);
}
.stat-number { font-size: 2.2rem; font-weight: 700; color: var(--accent); }
.stat-label  { font-size: .8rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: .05em; }

/* ── Page title ── */
.page-title {
    font-size: 1.8rem; font-weight: 700;
    background: linear-gradient(90deg, var(--accent), var(--accent2));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: .3rem;
}
.page-sub { color: var(--text-muted); font-size: .9rem; margin-bottom: 1.5rem; }

/* ── Table ── */
.ex-table { width:100%; border-collapse:collapse; }
.ex-table th {
    background: var(--bg-hover); color: var(--accent);
    padding: .7rem 1rem; text-align:left; font-size:.8rem;
    text-transform:uppercase; letter-spacing:.05em;
    border-bottom: 1px solid var(--border);
}
.ex-table td {
    padding: .7rem 1rem; border-bottom: 1px solid var(--border);
    color: var(--text-main); font-size:.9rem;
}
.ex-table tr:hover td { background: var(--bg-hover); }

/* ── Badge ── */
.badge {
    display:inline-block; padding:.2rem .6rem; border-radius:20px;
    font-size:.75rem; font-weight:600;
}
.badge-green { background:#064e3b; color:#34d399; }
.badge-blue  { background:#1e3a5f; color:#60a5fa; }
.badge-gold  { background:#451a03; color:#f59e0b; }

/* ── Role pill ── */
.role-pill {
    display:inline-block; padding:.3rem .9rem; border-radius:20px;
    font-size:.8rem; font-weight:600; margin-bottom:1rem;
}
.role-admin    { background:#1e3a5f; color:#60a5fa; }
.role-customer { background:#064e3b; color:#34d399; }

/* ── Result box ── */
.result-box {
    background: linear-gradient(135deg, #0d2137, #0d3726);
    border: 1px solid var(--accent);
    border-radius: 12px; padding:1.5rem; text-align:center; margin-top:1rem;
}
.result-amount { font-size:2rem; font-weight:700; color:var(--accent); }
.result-label  { color:var(--text-muted); font-size:.85rem; }

/* ── Streamlit widget overrides ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    background: var(--bg-card) !important;
    color: var(--text-main) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
}
.stButton > button {
    background: var(--accent) !important;
    color: #000 !important; font-weight: 600 !important;
    border: none !important; border-radius: 8px !important;
    padding: .5rem 1.5rem !important;
    transition: opacity .2s !important;
}
.stButton > button:hover { opacity:.85 !important; }
div[data-testid="stMetric"] {
    background: var(--bg-card); border: 1px solid var(--border);
    border-radius: 10px; padding: 1rem;
}
hr { border-color: var(--border) !important; }

/* ── Login card ── */
.login-wrap {
    max-width:420px; margin:4rem auto; background:var(--bg-card);
    border:1px solid var(--border); border-radius:16px; padding:2.5rem;
    text-align:center;
}
.login-logo { font-size:3rem; margin-bottom:.5rem; }
.login-title { font-size:1.5rem; font-weight:700; color:var(--text-main); }
.login-sub   { color:var(--text-muted); font-size:.9rem; margin-bottom:1.5rem; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────
def get_rate(code):
    for c in st.session_state.currencies:
        if c["code"] == code:
            return c["rate"]
    return None

def convert(amount, from_code, to_code):
    src = get_rate(from_code)
    tgt = get_rate(to_code)
    if src and tgt:
        return round(amount * (tgt / src), 4)
    return None

def flag_emoji(code):
    flags = {
        "USD":"🇺🇸","PKR":"🇵🇰","EUR":"🇪🇺","AED":"🇦🇪",
        "GBP":"🇬🇧","SAR":"🇸🇦","JPY":"🇯🇵","CNY":"🇨🇳",
        "INR":"🇮🇳","CAD":"🇨🇦","AUD":"🇦🇺","CHF":"🇨🇭",
    }
    return flags.get(code, "💱")

# ─────────────────────────────────────────────
#  LOGIN / ROLE SELECTION SCREEN
# ─────────────────────────────────────────────
def show_login():
    st.markdown("""
    <div class='login-wrap'>
        <div class='login-logo'>💱</div>
        <div class='login-title'>Multi Currency Exchange System</div>
        <div class='login-sub'>NED University — CT-260 OOP Project<br>Mangesh Kumar · M.Saad Shafique · Hussain Ahmed</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("#### Select Your Role to Continue")
        if st.button("🔐  Login as Admin", use_container_width=True):
            st.session_state.role = "admin"
            st.rerun()
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("👤  Login as Customer", use_container_width=True):
            st.session_state.role = "customer"
            st.rerun()

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("## 💱 CurrencyX")
        st.markdown("---")

        role = st.session_state.role
        pill_class = "role-admin" if role == "admin" else "role-customer"
        label = "🔐 Admin" if role == "admin" else "👤 Customer"
        st.markdown(f"<span class='role-pill {pill_class}'>{label}</span>", unsafe_allow_html=True)

        if role == "admin":
            pages = ["📊 Dashboard", "💰 Exchange Rates", "➕ Add Currency",
                     "✏️ Update Rate", "📜 Transaction History"]
        else:
            pages = ["📊 Dashboard", "💰 Exchange Rates", "🔄 Convert Currency", "📜 My Transactions"]

        page = st.radio("Navigation", pages, label_visibility="collapsed")

        st.markdown("---")
        st.markdown(f"**Currencies in system:** `{len(st.session_state.currencies)}`")
        st.markdown(f"**Total transactions:** `{len(st.session_state.history)}`")
        st.markdown("---")
        if st.button("🚪 Logout"):
            st.session_state.role = None
            st.rerun()

    return page

# ─────────────────────────────────────────────
#  PAGE: DASHBOARD
# ─────────────────────────────────────────────
def page_dashboard():
    st.markdown("<div class='page-title'>📊 Live Dashboard</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-sub'>Real-time overview of the exchange system</div>", unsafe_allow_html=True)

    currencies = st.session_state.currencies
    history    = st.session_state.history
    total_vol  = sum(t.get("amount", 0) for t in history)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""<div class='stat-box'>
            <div class='stat-number'>{len(currencies)}</div>
            <div class='stat-label'>Currencies Available</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""<div class='stat-box'>
            <div class='stat-number'>{len(history)}</div>
            <div class='stat-label'>Total Transactions</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""<div class='stat-box'>
            <div class='stat-number'>${total_vol:,.0f}</div>
            <div class='stat-label'>Volume Converted (USD)</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 💱 Currency Rates vs USD")
        rows = "".join([
            f"<tr><td>{flag_emoji(c['code'])} {c['code']}</td>"
            f"<td><span class='badge badge-green'>{c['rate']}</span></td></tr>"
            for c in currencies
        ])
        st.markdown(f"""<div class='ex-card'>
            <table class='ex-table'><thead><tr><th>Currency</th><th>Rate (1 USD =)</th></tr></thead>
            <tbody>{rows}</tbody></table></div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("#### 📜 Recent Transactions")
        recent = history[-5:][::-1]
        if recent:
            rows2 = "".join([
                f"<tr><td>{t['from']}</td><td>→</td><td>{t['to']}</td>"
                f"<td><span class='badge badge-blue'>{t['amount']}</span></td>"
                f"<td><span class='badge badge-gold'>{t['converted']}</span></td></tr>"
                for t in recent
            ])
            st.markdown(f"""<div class='ex-card'>
                <table class='ex-table'><thead>
                <tr><th>From</th><th></th><th>To</th><th>Amount</th><th>Result</th></tr>
                </thead><tbody>{rows2}</tbody></table></div>""", unsafe_allow_html=True)
        else:
            st.markdown("<div class='ex-card' style='color:#8b949e'>No transactions yet.</div>",
                        unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PAGE: EXCHANGE RATES (view)
# ─────────────────────────────────────────────
def page_exchange_rates(is_admin=False):
    st.markdown("<div class='page-title'>💰 Exchange Rates</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-sub'>All currencies relative to USD (base = 1.0)</div>", unsafe_allow_html=True)

    currencies = st.session_state.currencies

    rows = ""
    for i, c in enumerate(currencies):
        usd_equiv = round(1 / c["rate"], 6) if c["rate"] != 0 else "N/A"
        rows += f"""<tr>
            <td>{i+1}</td>
            <td>{flag_emoji(c['code'])} <strong>{c['code']}</strong></td>
            <td>{c['rate']}</td>
            <td>{usd_equiv}</td>
        </tr>"""

    st.markdown(f"""<div class='ex-card'>
        <table class='ex-table'><thead>
        <tr><th>#</th><th>Currency</th><th>1 USD =</th><th>1 Unit = USD</th></tr>
        </thead><tbody>{rows}</tbody></table></div>""", unsafe_allow_html=True)

    if is_admin:
        st.markdown("---")
        st.markdown("#### 🗑️ Delete a Currency")
        codes = [c["code"] for c in currencies if c["code"] != "USD"]
        if codes:
            del_code = st.selectbox("Select currency to delete", codes, key="del_cur")
            if st.button("Delete Currency", key="btn_del"):
                st.session_state.currencies = [
                    c for c in st.session_state.currencies if c["code"] != del_code
                ]
                save_currencies(st.session_state.currencies)
                st.success(f"✅ {del_code} deleted successfully.")
                st.rerun()
        else:
            st.info("No deletable currencies (USD is base).")

# ─────────────────────────────────────────────
#  PAGE: ADD CURRENCY (Admin)
# ─────────────────────────────────────────────
def page_add_currency():
    st.markdown("<div class='page-title'>➕ Add New Currency</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-sub'>Add a new currency with its exchange rate relative to USD</div>",
                unsafe_allow_html=True)

    with st.container():
        st.markdown("<div class='ex-card'>", unsafe_allow_html=True)
        code = st.text_input("Currency Code (e.g., AUD, JPY, CNY)", max_chars=5,
                             placeholder="Enter 3-letter code").strip().upper()
        rate = st.number_input("Exchange Rate (How many units = 1 USD)",
                               min_value=0.000001, value=1.0, step=0.01, format="%.6f")

        if st.button("➕ Add Currency"):
            if not code:
                st.error("❌ Please enter a currency code.")
            elif len(code) < 2 or len(code) > 5:
                st.error("❌ Code must be 2–5 characters (e.g., USD, EUR).")
            elif any(c["code"] == code for c in st.session_state.currencies):
                st.warning(f"⚠️ {code} already exists. Use 'Update Rate' to change its value.")
            else:
                st.session_state.currencies.append({"code": code, "rate": round(rate, 6)})
                save_currencies(st.session_state.currencies)
                st.success(f"✅ {code} added successfully at rate {rate}!")
                st.balloons()

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("#### 💡 Common Currency Codes")
    st.markdown("""
    | Code | Currency | Approx Rate (USD) |
    |------|----------|-------------------|
    | JPY  | Japanese Yen | 149.5 |
    | CNY  | Chinese Yuan | 7.24 |
    | INR  | Indian Rupee | 83.1 |
    | CAD  | Canadian Dollar | 1.36 |
    | AUD  | Australian Dollar | 1.53 |
    | CHF  | Swiss Franc | 0.90 |
    | TRY  | Turkish Lira | 32.5 |
    """)

# ─────────────────────────────────────────────
#  PAGE: UPDATE RATE (Admin)
# ─────────────────────────────────────────────
def page_update_rate():
    st.markdown("<div class='page-title'>✏️ Update Exchange Rate</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-sub'>Modify the exchange rate for any existing currency</div>",
                unsafe_allow_html=True)

    currencies = st.session_state.currencies
    codes = [c["code"] for c in currencies]

    with st.container():
        st.markdown("<div class='ex-card'>", unsafe_allow_html=True)
        selected = st.selectbox("Select Currency to Update", codes)
        current_rate = get_rate(selected)
        st.info(f"📌 Current rate for **{selected}**: `{current_rate}` units per 1 USD")
        new_rate = st.number_input("New Exchange Rate", min_value=0.000001,
                                   value=float(current_rate), step=0.01, format="%.6f")

        if st.button("✏️ Update Rate"):
            for c in st.session_state.currencies:
                if c["code"] == selected:
                    c["rate"] = round(new_rate, 6)
            save_currencies(st.session_state.currencies)
            st.success(f"✅ {selected} rate updated to {new_rate} successfully!")
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PAGE: CONVERT CURRENCY (Customer)
# ─────────────────────────────────────────────
def page_convert():
    st.markdown("<div class='page-title'>🔄 Convert Currency</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-sub'>Instantly convert between any supported currencies</div>",
                unsafe_allow_html=True)

    currencies = st.session_state.currencies
    codes = [c["code"] for c in currencies]

    col1, col2 = st.columns(2)
    with col1:
        from_code = st.selectbox("From Currency", codes, index=0)
    with col2:
        to_code = st.selectbox("To Currency", codes,
                               index=1 if len(codes) > 1 else 0)

    amount = st.number_input("Amount to Convert", min_value=0.0, value=100.0,
                             step=1.0, format="%.2f")

    if st.button("🔄 Convert Now"):
        if amount <= 0:
            st.error("❌ Amount must be greater than 0.")
        elif from_code == to_code:
            st.warning("⚠️ Source and target currencies are the same.")
        else:
            result = convert(amount, from_code, to_code)
            if result is not None:
                st.markdown(f"""<div class='result-box'>
                    <div class='result-label'>{flag_emoji(from_code)} {amount} {from_code} equals</div>
                    <div class='result-amount'>{result:,} {to_code} {flag_emoji(to_code)}</div>
                    <div class='result-label' style='margin-top:.5rem'>
                        Rate: 1 {from_code} = {round(get_rate(to_code)/get_rate(from_code), 6)} {to_code}
                    </div>
                </div>""", unsafe_allow_html=True)

                # Save transaction
                txn = {
                    "from": from_code,
                    "to": to_code,
                    "amount": amount,
                    "converted": result,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                st.session_state.history.append(txn)
                save_history(st.session_state.history)
            else:
                st.error("❌ Conversion failed. Invalid currency codes.")

    # Quick reference table
    if codes:
        st.markdown("<br>#### 📊 Quick Reference — All rates vs selected source", unsafe_allow_html=True)
        rows = ""
        src_rate = get_rate(from_code)
        for c in currencies:
            if c["code"] != from_code:
                conv = round(1 * (c["rate"] / src_rate), 4)
                rows += f"<tr><td>{flag_emoji(c['code'])} {c['code']}</td><td>{conv}</td></tr>"
        st.markdown(f"""<div class='ex-card'>
            <table class='ex-table'><thead>
            <tr><th>Currency</th><th>1 {from_code} =</th></tr>
            </thead><tbody>{rows}</tbody></table></div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PAGE: TRANSACTION HISTORY
# ─────────────────────────────────────────────
def page_history(is_admin=False):
    st.markdown("<div class='page-title'>📜 Transaction History</div>", unsafe_allow_html=True)
    label = "All system transactions" if is_admin else "Your conversion history this session"
    st.markdown(f"<div class='page-sub'>{label}</div>", unsafe_allow_html=True)

    history = st.session_state.history

    if not history:
        st.markdown("<div class='ex-card' style='color:#8b949e;text-align:center'>No transactions recorded yet.</div>",
                    unsafe_allow_html=True)
        return

    st.markdown(f"**Total Transactions:** `{len(history)}`")

    rows = ""
    for i, t in enumerate(reversed(history), 1):
        rows += f"""<tr>
            <td>{i}</td>
            <td>{flag_emoji(t['from'])} {t['from']}</td>
            <td>→</td>
            <td>{flag_emoji(t['to'])} {t['to']}</td>
            <td><span class='badge badge-blue'>{t['amount']:,}</span></td>
            <td><span class='badge badge-gold'>{t['converted']:,}</span></td>
            <td style='color:#8b949e;font-size:.8rem'>{t.get('timestamp','—')}</td>
        </tr>"""

    st.markdown(f"""<div class='ex-card'>
        <table class='ex-table'><thead>
        <tr><th>#</th><th>From</th><th></th><th>To</th>
            <th>Amount</th><th>Result</th><th>Time</th></tr>
        </thead><tbody>{rows}</tbody></table></div>""", unsafe_allow_html=True)

    if is_admin:
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Export History to history.txt"):
                with open("history.txt", "w") as f:
                    f.write("--- SYSTEM TRANSACTION HISTORY ---\n")
                    for t in history:
                        f.write(f"{t['amount']} {t['from']} -> {t['converted']} {t['to']} | {t.get('timestamp','')}\n")
                st.success("✅ History saved to history.txt")
        with col2:
            if st.button("🗑️ Clear All History"):
                st.session_state.history = []
                save_history([])
                st.success("✅ History cleared.")
                st.rerun()

# ─────────────────────────────────────────────
#  MAIN ROUTER
# ─────────────────────────────────────────────
def main():
    if st.session_state.role is None:
        show_login()
        return

    page = render_sidebar()
    role = st.session_state.role

    if role == "admin":
        if   "Dashboard"    in page: page_dashboard()
        elif "Exchange Rates" in page: page_exchange_rates(is_admin=True)
        elif "Add Currency"  in page: page_add_currency()
        elif "Update Rate"   in page: page_update_rate()
        elif "History"       in page: page_history(is_admin=True)
    else:  # customer
        if   "Dashboard"    in page: page_dashboard()
        elif "Exchange Rates" in page: page_exchange_rates(is_admin=False)
        elif "Convert"       in page: page_convert()
        elif "Transactions"  in page: page_history(is_admin=False)

if __name__ == "__main__":
    st.set_page_config(
        page_title="Multi Currency Exchange System",
        page_icon="💱",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    main()

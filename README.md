# NOVA BANK

NOVA BANK is a Python Tkinter desktop GUI built for an SRM 3rd-semester APP project. It simulates digital banking with virtual debit and credit card controls, AutoPay, transfers, searchable transaction history, savings goals, and spending charts.

## Two versions of NOVA BANK

NOVA BANK is available in two versions of the same educational banking simulation:

| Version | Technology | How to access |
| --- | --- | --- |
| **PC desktop application** | Python + Tkinter | Run `Banking_Management_GUI.py` on a computer with Python and Tkinter. This is the original semester project. |
| **Web browser application** | Python + Streamlit | Open the hosted interactive demo in a browser without installing Python. This is the adapted portfolio version, with separate web interface and simulation code. |

Both versions share the core banking simulation concept and features, but have different interfaces and implementation code. The original desktop source remains unchanged. The browser adaptation was prepared with AI-assisted development for public demonstration.

## Live web demo

Deployment pending. The link will be added after the public app has been verified.

**Simulation only.** No real financial services, payment processors, bank accounts, card networks, or money movement. Use fictional information only.

## Features and working

| Section | What it demonstrates |
| --- | --- |
| Dashboard | Sample balance, credit bill, goal savings, cards and recent activity |
| My Cards | Virtual debit/credit card preferences, spending limits and simulated credit bill payments |
| Payments | Transfer to fixed fictional beneficiaries, simulated deposits and withdrawals |
| AutoPay | Create, pause, activate, remove and manually pay fictional recurring bills |
| Transactions | Search and filter the in-memory transaction ledger |
| Savings Goals | Move available demo funds into predefined goals and track completion |
| Insights | Illustrative six-month chart and live breakdown of current demo transaction outflows |
| Settings | Fictional account profile, amount masking and sample notification preference |

The web app uses Streamlit session state to hold an independent Bank object for each session. The Python model stores money as integer paise and validates amounts, available balance, credit dues and remaining goal capacity before changing balances. Successful operations append ledger entries; the interface then rerenders from the updated state. The reset button restores the starting dataset. No database, financial credentials or external API is used. Data is not intentionally persisted.

## Deployment changes

- Preserved the original `Banking_Management_GUI.py` unchanged.
- Added `app.py` as a browser-friendly Streamlit adaptation, keeping the original navy/purple visual identity and eight workspaces.
- Added `demo_bank.py` for independently testable simulated rules, exact money arithmetic and transaction filtering.
- Replaced the desktop demo login and editable account identifiers with direct demo access and fixed fictional beneficiaries. No real authentication is claimed.
- Added dependency and theme configuration, session reset, safety labels and automated logic tests.
- Styled the browser dashboard with a navy navigation panel, purple, blue and teal balance tiles, gradient fictional cards, and coordinating charts using CSS and Streamlit. The original desktop design and simulation rules are unchanged.

Limitations: Card controls are simulated preferences, not enforced by an actual purchase engine. AutoPay never executes automatically; payments occur only on manual demo actions. The monthly trend is illustrative, while the transaction chart comes from the session ledger and includes transfers and goal contributions. Amount masking is a presentation preference, not security or privacy protection. Browser refresh or session expiration can reset data. Do not use this application for financial decisions or actual banking.

## Technologies and deployment tools

| Tool | Role |
| --- | --- |
| Python | Banking simulation and validation |
| Tkinter / ttk | Original desktop interface |
| Streamlit | Browser interface and session state |
| GitHub | Repository and version control |
| Streamlit Community Cloud | Public demo hosting (planned) |
| pip / requirements.txt | Web dependencies |
| unittest | Automated model tests |

## Run the web demo locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Run the tests:

```bash
python -m unittest test_demo_bank
```

## Run the original desktop project

Use Python with Tkinter installed and a graphical desktop environment:

```bash
python Banking_Management_GUI.py
```

The original GUI login is `demo` / `demo123` for the fictional session. The original source is retained; the desktop GUI has not been independently rerun as part of the web adaptation.

## Deploy

In Streamlit Community Cloud, deploy this repository from branch `main` with main file `app.py`. No secrets, environment variables or database setup are needed.

#!/usr/bin/env python3
"""
Deterministic static site builder for Smart Calculators Hub (0 AED, Zero-CDN, SEO-ready).
Generates index.html, 8 standalone SEO calculator pages, styles.css, sitemap.xml, and robots.txt.
"""
import os
import json

OUT = "/home/antigravity/ventures/smart-calculators/docs"
BASE_URL = "https://aligah94.github.io/smart-calculators"

TOOLS = [
    {
        "slug": "airbnb-roi-calculator",
        "title": "Airbnb & Short-Term Rental ROI Calculator (2027)",
        "short": "Airbnb & STR ROI",
        "cat": "Real Estate",
        "accent": "#0f766e",
        "desc": "Calculate Airbnb annual revenue, RevPAR, cleaning turnover costs, net operating profit, and Cash-on-Cash ROI instantly.",
        "gumroad_url": "https://hagali.gumroad.com/l/airbnb-str-profit-calculator-2027",
        "gumroad_name": "Airbnb & STR Profit Calculator (5-Tab Excel & Sheets)",
        "gumroad_price": "$19",
        "inputs": [
            ("adr", "Average Daily Rate ($)", 210, 10),
            ("occ", "Occupancy Rate (%)", 72, 1),
            ("fixed", "Monthly Fixed Costs (Rent/Mortgage + Utilities $)", 2775, 50),
            ("clean", "Cleaning Cost per Stay ($)", 110, 5),
            ("stay", "Avg Stay Length (Nights)", 3.2, 0.2),
            ("capex", "Startup Furnishing & Setup Cost ($)", 11400, 250),
        ],
        "js": """
        const nights = 365 * (v.occ / 100);
        const gross = nights * v.adr;
        const turnovers = v.stay > 0 ? nights / v.stay : 0;
        const hostFee = gross * 0.03;
        const cleaning = turnovers * v.clean;
        const annualFixed = v.fixed * 12;
        const net = gross - hostFee - cleaning - annualFixed;
        const revpar = gross / 365;
        const coc = v.capex > 0 ? (net / v.capex) * 100 : 0;
        const payback = net > 0 ? (v.capex / (net / 12)) : 0;
        return [
          ["Annual Gross Revenue", fmt$(gross), "good"],
          ["Annual Net Profit", fmt$(net), net >= 0 ? "good" : "bad"],
          ["RevPAR (Per Night)", fmt$(revpar), "neutral"],
          ["Cash-on-Cash ROI", coc.toFixed(1) + "%", coc >= 15 ? "good" : "neutral"],
          ["Est. Turnovers / Year", Math.round(turnovers) + " stays", "neutral"],
          ["Payback Period", net > 0 ? payback.toFixed(1) + " months" : "N/A", "neutral"]
        ];
        """,
    },
    {
        "slug": "saas-runway-calculator",
        "title": "SaaS Startup MRR, Burn Rate & Runway Calculator",
        "short": "SaaS Runway & Burn",
        "cat": "Startups",
        "accent": "#0284c7",
        "desc": "Model SaaS net burn, cash runway in months, ARR, LTV:CAC ratio, and CAC payback period in real time.",
        "gumroad_url": "https://hagali.gumroad.com/l/saas-startup-mrr-runway-model-2027",
        "gumroad_name": "SaaS Startup MRR & 36-Mo Runway Model (Excel & Sheets)",
        "gumroad_price": "$24",
        "inputs": [
            ("cash", "Cash in Bank ($)", 350000, 10000),
            ("mrr", "Current Monthly Recurring Revenue ($)", 18000, 1000),
            ("burn", "Monthly Gross Operating Burn ($)", 42000, 1000),
            ("arpu", "Average Revenue Per User ($/mo)", 99, 5),
            ("churn", "Monthly Logo Churn (%)", 3.5, 0.5),
            ("cac", "Customer Acquisition Cost (CAC $)", 450, 25),
        ],
        "js": """
        const netBurn = v.burn - v.mrr;
        const runway = netBurn > 0 ? v.cash / netBurn : 999;
        const arr = v.mrr * 12;
        const ltv = v.churn > 0 ? (v.arpu * 0.8) / (v.churn / 100) : 0;
        const ltvCac = v.cac > 0 ? ltv / v.cac : 0;
        const payback = v.arpu > 0 ? v.cac / (v.arpu * 0.8) : 0;
        return [
          ["Monthly Net Burn", netBurn > 0 ? fmt$(netBurn) : "Cashflow Positive!", netBurn <= 0 ? "good" : "bad"],
          ["Cash Runway", netBurn > 0 ? runway.toFixed(1) + " months" : "Infinite", runway >= 12 ? "good" : "bad"],
          ["Annualized ARR", fmt$(arr), "good"],
          ["Estimated LTV (80% GM)", fmt$(ltv), "neutral"],
          ["LTV : CAC Ratio", ltvCac.toFixed(2) + "x", ltvCac >= 3 ? "good" : "bad"],
          ["CAC Payback", payback.toFixed(1) + " months", payback <= 12 ? "good" : "neutral"]
        ];
        """,
    },
    {
        "slug": "freelancer-tax-calculator",
        "title": "Freelancer Quarterly Tax Reserve & Safe Owner Pay Calculator",
        "short": "Freelancer Tax Reserve",
        "cat": "Freelance",
        "accent": "#059669",
        "desc": "Calculate exact freelancer net profit, quarterly tax reserve, emergency buffer, and safe take-home owner pay.",
        "gumroad_url": "https://hagali.gumroad.com/l/freelancer-cashflow-tax-kit-2027",
        "gumroad_name": "Freelancer Cashflow, Invoice & Tax Reserve Kit (6-Tab Excel)",
        "gumroad_price": "$19",
        "inputs": [
            ("rev", "Annual Paid Revenue ($)", 85000, 2500),
            ("exp", "Deductible Business Expenses ($)", 12000, 500),
            ("tax", "Effective Tax Reserve Rate (%)", 28, 1),
            ("emerg", "Emergency Cash Buffer (%)", 10, 1),
        ],
        "js": """
        const taxable = Math.max(0, v.rev - v.exp);
        const taxAmt = taxable * (v.tax / 100);
        const quarterly = taxAmt / 4;
        const emergAmt = taxable * (v.emerg / 100);
        const takeHome = taxable - taxAmt - emergAmt;
        return [
          ["Taxable Net Profit", fmt$(taxable), "good"],
          ["Annual Tax Reserve", fmt$(taxAmt), "bad"],
          ["Quarterly Estimated Tax", fmt$(quarterly), "neutral"],
          ["Emergency Buffer", fmt$(emergAmt), "neutral"],
          ["Safe Annual Take-Home", fmt$(takeHome), "good"],
          ["Safe Monthly Owner Pay", fmt$(takeHome / 12), "good"]
        ];
        """,
    },
    {
        "slug": "rental-property-roi-calculator",
        "title": "Rental Property Cash Flow, Cap Rate & ROI Calculator",
        "short": "Rental Property ROI",
        "cat": "Real Estate",
        "accent": "#d97706",
        "desc": "Analyze any buy-and-hold rental property: monthly cash flow, NOI, Cap Rate, and Cash-on-Cash return.",
        "gumroad_url": "https://hagali.gumroad.com/l/rental-property-roi-analyzer-2027",
        "gumroad_name": "Rental Property ROI & 10-Yr Equity Analyzer (Excel & Sheets)",
        "gumroad_price": "$19",
        "inputs": [
            ("price", "Purchase Price ($)", 320000, 5000),
            ("down", "Down Payment + Closing Costs ($)", 74000, 2000),
            ("rent", "Monthly Gross Rent ($)", 2800, 100),
            ("mortgage", "Monthly Mortgage P&I ($)", 1520, 50),
            ("opex", "Monthly Tax, Insurance, Maint & Vacancy ($)", 680, 25),
        ],
        "js": """
        const noi = (v.rent - v.opex) * 12;
        const monthlyCF = v.rent - v.opex - v.mortgage;
        const annualCF = monthlyCF * 12;
        const capRate = v.price > 0 ? (noi / v.price) * 100 : 0;
        const coc = v.down > 0 ? (annualCF / v.down) * 100 : 0;
        return [
          ["Monthly Cash Flow", fmt$(monthlyCF), monthlyCF >= 0 ? "good" : "bad"],
          ["Annual Cash Flow", fmt$(annualCF), annualCF >= 0 ? "good" : "bad"],
          ["Annual NOI", fmt$(noi), "neutral"],
          ["Cap Rate", capRate.toFixed(2) + "%", capRate >= 6 ? "good" : "neutral"],
          ["Cash-on-Cash ROI", coc.toFixed(2) + "%", coc >= 8 ? "good" : "neutral"],
          ["1% Rule Ratio", (v.price > 0 ? (v.rent / v.price) * 100 : 0).toFixed(2) + "%", "neutral"]
        ];
        """,
    },
    {
        "slug": "ecommerce-roas-calculator",
        "title": "E-Commerce Profit Margin & Break-Even ROAS Calculator",
        "short": "E-Commerce ROAS",
        "cat": "E-Commerce",
        "accent": "#10b981",
        "desc": "Calculate exact Shopify/DTC contribution margin, break-even ROAS, break-even CPA, and monthly ad profit.",
        "gumroad_url": "https://hagali.gumroad.com/l/ecommerce-profit-roas-tracker-2027",
        "gumroad_name": "E-Commerce Profit, SKU Margin & ROAS Tracker (Excel & Sheets)",
        "gumroad_price": "$19",
        "inputs": [
            ("aov", "Average Order Value (AOV $)", 68, 2),
            ("cogs", "Product COGS + Shipping ($)", 22, 1),
            ("fee", "Payment Processing Fee (%)", 2.9, 0.1),
            ("adspend", "Monthly Ad Spend ($)", 5000, 250),
            ("roas", "Current Ad ROAS (x)", 2.8, 0.1),
        ],
        "js": """
        const feeAmt = v.aov * (v.fee / 100) + 0.30;
        const margin = v.aov - v.cogs - feeAmt;
        const marginPct = v.aov > 0 ? (margin / v.aov) * 100 : 0;
        const beRoas = margin > 0 ? v.aov / margin : 0;
        const rev = v.adspend * v.roas;
        const orders = v.aov > 0 ? rev / v.aov : 0;
        const netProfit = (orders * margin) - v.adspend;
        return [
          ["Contribution Margin / Order", fmt$(margin) + " (" + marginPct.toFixed(1) + "%)", margin > 0 ? "good" : "bad"],
          ["Break-Even ROAS", beRoas.toFixed(2) + "x", "neutral"],
          ["Break-Even CPA (Max Ad Cost)", fmt$(margin), "neutral"],
          ["Monthly Ad Revenue", fmt$(rev), "good"],
          ["Est. Monthly Orders", Math.round(orders).toLocaleString(), "neutral"],
          ["Monthly Net Profit After Ads", fmt$(netProfit), netProfit >= 0 ? "good" : "bad"]
        ];
        """,
    },
    {
        "slug": "debt-payoff-calculator",
        "title": "Debt Payoff & Extra Payment Savings Calculator",
        "short": "Debt Payoff Speed",
        "cat": "Personal Finance",
        "accent": "#7c3aed",
        "desc": "See how fast extra monthly payments wipe out credit card or loan debt and how much interest you save.",
        "gumroad_url": "https://hagali.gumroad.com/l/net-worth-debt-snowball-os-2027",
        "gumroad_name": "Net Worth & Debt Snowball vs Avalanche OS (Excel & Sheets)",
        "gumroad_price": "$14",
        "inputs": [
            ("bal", "Total Debt Balance ($)", 18500, 500),
            ("apr", "Average Interest Rate (APR %)", 19.5, 0.5),
            ("pmt", "Current Monthly Payment ($)", 550, 25),
            ("extra", "Extra Monthly Payment ($)", 250, 25),
        ],
        "js": """
        function sim(bal, apr, pmt) {
          let r = (apr / 100) / 12, m = 0, totInt = 0, b = bal;
          if (pmt <= b * r) return { m: 999, totInt: 0 };
          while (b > 0.01 && m < 600) {
            let intr = b * r;
            totInt += intr;
            b = b + intr - pmt;
            m++;
          }
          return { m, totInt };
        }
        const base = sim(v.bal, v.apr, v.pmt);
        const fast = sim(v.bal, v.apr, v.pmt + v.extra);
        const saved = Math.max(0, base.totInt - fast.totInt);
        const monthsSaved = Math.max(0, base.m - fast.m);
        return [
          ["New Payoff Timeline", fast.m < 600 ? fast.m + " months" : "Increase payment", "good"],
          ["Months Saved", monthsSaved + " months faster", "good"],
          ["Interest Saved", fmt$(saved), "good"],
          ["Total Interest (Accelerated)", fmt$(fast.totInt), "neutral"],
          ["Old Payoff Timeline", base.m < 600 ? base.m + " months" : "Never", "bad"],
          ["Total Monthly Commitment", fmt$(v.pmt + v.extra), "neutral"]
        ];
        """,
    },
    {
        "slug": "dividend-income-calculator",
        "title": "Dividend Income & DRIP Compounding Calculator",
        "short": "Dividend Snowball",
        "cat": "Investing",
        "accent": "#1d4ed8",
        "desc": "Project your passive monthly dividend income and 10-year DRIP portfolio value with annual dividend growth.",
        "gumroad_url": "https://hagali.gumroad.com/l/dividend-stock-portfolio-tracker-2027",
        "gumroad_name": "Dividend & Stock Portfolio Income Tracker (5-Tab Excel)",
        "gumroad_price": "$19",
        "inputs": [
            ("start", "Starting Portfolio ($)", 50000, 2500),
            ("monthly", "Monthly Contribution ($)", 1000, 100),
            ("yld", "Starting Dividend Yield (%)", 3.8, 0.2),
            ("growth", "Annual Price + Div Growth (%)", 6.5, 0.5),
            ("years", "Compounding Horizon (Years)", 10, 1),
        ],
        "js": """
        let val = v.start, yld = v.yld / 100, gr = v.growth / 100;
        let totContrib = v.start;
        for (let y = 0; y < v.years; y++) {
          let div = val * yld;
          val = (val + div + v.monthly * 12) * (1 + gr * 0.5);
          totContrib += v.monthly * 12;
        }
        const annDiv = val * yld;
        const yoc = totContrib > 0 ? (annDiv / totContrib) * 100 : 0;
        return [
          ["Projected Portfolio Value", fmt$(val), "good"],
          ["Annual Passive Dividends", fmt$(annDiv), "good"],
          ["Monthly Passive Income", fmt$(annDiv / 12), "good"],
          ["Total Capital Contributed", fmt$(totContrib), "neutral"],
          ["Effective Yield on Cost", yoc.toFixed(2) + "%", "good"],
          ["Total Growth / Reinvested", fmt$(val - totContrib), "neutral"]
        ];
        """,
    },
    {
        "slug": "home-remodel-budget-calculator",
        "title": "Home Renovation Budget & 15% Contingency Estimator",
        "short": "Home Remodel Budget",
        "cat": "Home & Lifestyle",
        "accent": "#b45309",
        "desc": "Estimate your total kitchen, bath, or whole-home remodel budget including a 15% contingency reserve and cost per sq ft.",
        "gumroad_url": "https://hagali.gumroad.com/l/home-renovation-remodel-budget-tracker-2027",
        "gumroad_name": "Home Renovation & Remodel Budget Tracker (5-Tab Excel)",
        "gumroad_price": "$16",
        "inputs": [
            ("labor", "Contractor & Labor Estimates ($)", 24000, 1000),
            ("mat", "Materials, Cabinets & Finishes ($)", 18000, 1000),
            ("permits", "Permits, Design & Dumpster ($)", 3500, 250),
            ("cont", "Contingency Buffer (%)", 15, 1),
            ("sqft", "Remodeled Area (Sq Ft)", 650, 50),
        ],
        "js": """
        const base = v.labor + v.mat + v.permits;
        const reserve = base * (v.cont / 100);
        const total = base + reserve;
        const psf = v.sqft > 0 ? total / v.sqft : 0;
        return [
          ["Base Remodel Estimate", fmt$(base), "neutral"],
          ["Contingency Reserve (" + v.cont + "%)", fmt$(reserve), "bad"],
          ["Total Funded Budget Needed", fmt$(total), "good"],
          ["Cost per Sq Ft", fmt$(psf) + " / sq ft", "neutral"],
          ["Labor Share of Base", (base > 0 ? (v.labor / base) * 100 : 0).toFixed(1) + "%", "neutral"],
          ["Materials Share of Base", (base > 0 ? (v.mat / base) * 100 : 0).toFixed(1) + "%", "neutral"]
        ];
        """,
    },
]

CSS = """
:root { --bg: #0f172a; --card: #1e293b; --border: #334155; --text: #f8fafc; --muted: #94a3b8; --accent: #10b981; }
* { box-sizing: border-box; }
body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); line-height: 1.55; }
.wrap { max-width: 980px; margin: 0 auto; padding: 28px 20px 64px; }
header { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding-bottom: 18px; border-bottom: 1px solid var(--border); margin-bottom: 28px; flex-wrap: wrap; }
.brand { font-weight: 800; font-size: 20px; color: #fff; text-decoration: none; letter-spacing: -0.3px; }
.brand span { color: var(--accent); }
.nav a { color: #cbd5e1; text-decoration: none; font-size: 14px; margin-left: 16px; }
.nav a:hover { color: #fff; }
.hero h1 { font-size: 32px; margin: 0 0 10px; line-height: 1.2; }
.hero p { color: var(--muted); margin: 0 0 24px; font-size: 16px; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 18px; }
.card { background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 20px; text-decoration: none; color: inherit; display: flex; flex-direction: column; justify-content: space-between; transition: transform .15s, border-color .15s; }
.card:hover { transform: translateY(-2px); border-color: var(--accent); }
.tag { display: inline-block; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: .6px; padding: 4px 8px; border-radius: 6px; background: rgba(16,185,129,.15); color: #34d399; margin-bottom: 10px; width: fit-content; }
.card h2 { font-size: 18px; margin: 0 0 8px; color: #fff; }
.card p { font-size: 14px; color: var(--muted); margin: 0 0 14px; }
.card .open { font-size: 13px; font-weight: 700; color: #38bdf8; }
.calc-layout { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
@media (max-width: 760px) { .calc-layout { grid-template-columns: 1fr; } }
.panel { background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 22px; }
.field { margin-bottom: 14px; }
.field label { display: block; font-size: 13px; font-weight: 600; color: #cbd5e1; margin-bottom: 6px; }
.field input { width: 100%; padding: 10px 12px; border-radius: 8px; border: 1px solid #475569; background: #0f172a; color: #fff; font-size: 15px; }
.field input:focus { outline: none; border-color: var(--accent); }
.kpi-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.kpi { background: #0f172a; border: 1px solid var(--border); border-radius: 10px; padding: 14px; }
.kpi .lbl { font-size: 12px; color: var(--muted); margin-bottom: 4px; }
.kpi .val { font-size: 22px; font-weight: 800; color: #fff; }
.kpi .val.good { color: #34d399; }
.kpi .val.bad { color: #fb7185; }
.cta { margin-top: 22px; background: linear-gradient(135deg, #064e3b, #0f172a); border: 1px solid #10b981; border-radius: 14px; padding: 20px; display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; }
.cta h3 { margin: 0 0 4px; font-size: 17px; color: #fff; }
.cta p { margin: 0; font-size: 13px; color: #cbd5e1; }
.btn { display: inline-block; background: #10b981; color: #052e16; font-weight: 800; padding: 12px 18px; border-radius: 10px; text-decoration: none; font-size: 14px; white-space: nowrap; }
.btn:hover { background: #34d399; }
footer { margin-top: 44px; padding-top: 18px; border-top: 1px solid var(--border); font-size: 13px; color: var(--muted); display: flex; justify-content: space-between; flex-wrap: wrap; gap: 10px; }
footer a { color: #38bdf8; text-decoration: none; }
"""


def build():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "styles.css"), "w") as f:
        f.write(CSS.strip() + "\n")

    # Build each standalone SEO calculator page
    for t in TOOLS:
        inputs_html = []
        for key, label, default, step in t["inputs"]:
            inputs_html.append(
                f'<div class="field"><label for="{key}">{label}</label>'
                f'<input id="{key}" type="number" step="{step}" value="{default}"></div>'
            )
        keys_json = json.dumps([k for k, _, _, _ in t["inputs"]])
        ld_json = json.dumps({
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "name": t["title"],
            "description": t["desc"],
            "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        })
        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']} | Smart Calculators Hub</title>
  <meta name="description" content="{t['desc']}">
  <link rel="canonical" href="{BASE_URL}/{t['slug']}.html">
  <link rel="stylesheet" href="styles.css">
  <script type="application/ld+json">{ld_json}</script>
</head>
<body>
  <div class="wrap">
    <header>
      <a class="brand" href="./">Smart<span>Calculators</span></a>
      <nav class="nav"><a href="./">All 8 Free Calculators</a><a href="https://hagali.gumroad.com" target="_blank" rel="noopener">Excel Templates</a></nav>
    </header>
    <div class="hero">
      <span class="tag">{t['cat']} &bull; Free Instant Tool</span>
      <h1>{t['title']}</h1>
      <p>{t['desc']}</p>
    </div>
    <div class="calc-layout">
      <div class="panel">
        {''.join(inputs_html)}
      </div>
      <div class="panel">
        <div id="results" class="kpi-grid"></div>
        <div class="cta">
          <div>
            <h3>Want the Full Automated Spreadsheet?</h3>
            <p>Download <strong>{t['gumroad_name']}</strong> — works in Excel &amp; Google Sheets, zero macros, instant .xlsx.</p>
          </div>
          <a class="btn" href="{t['gumroad_url']}" target="_blank" rel="noopener">Get Full Kit ({t['gumroad_price']}) &rarr;</a>
        </div>
      </div>
    </div>
    <footer>
      <span>100% browser-based &bull; Zero sign-up &bull; No data leaves your device.</span>
      <a href="./">&larr; Back to All Calculators</a>
    </footer>
  </div>
  <script>
    const KEYS = {keys_json};
    const fmt$ = (n) => (n < 0 ? '-$' : '$') + Math.abs(n).toLocaleString('en-US', {{maximumFractionDigits: 0}});
    function compute(v) {{
      {t['js']}
    }}
    function render() {{
      const v = {{}};
      KEYS.forEach(k => {{ v[k] = parseFloat(document.getElementById(k).value) || 0; }});
      const rows = compute(v);
      document.getElementById('results').innerHTML = rows.map(([lbl, val, cls]) =>
        `<div class="kpi"><div class="lbl">${{lbl}}</div><div class="val ${{cls}}">${{val}}</div></div>`
      ).join('');
    }}
    KEYS.forEach(k => document.getElementById(k).addEventListener('input', render));
    render();
  </script>
</body>
</html>
"""
        with open(os.path.join(OUT, f"{t['slug']}.html"), "w") as f:
            f.write(page)

    # Build index.html hub
    cards = []
    for t in TOOLS:
        cards.append(
            f'<a class="card" href="{t["slug"]}.html">'
            f'<div><span class="tag">{t["cat"]}</span><h2>{t["short"]}</h2><p>{t["desc"]}</p></div>'
            f'<span class="open">Open Calculator &rarr;</span></a>'
        )
    idx = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Smart Calculators Hub — Free Finance, Real Estate &amp; SaaS Calculators (2027)</title>
  <meta name="description" content="Free instant browser calculators for Airbnb ROI, SaaS runway, freelancer tax reserves, rental cash flow, e-commerce ROAS, debt payoff, dividends, and home remodels.">
  <link rel="canonical" href="{BASE_URL}/">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <div class="wrap">
    <header>
      <a class="brand" href="./">Smart<span>Calculators</span></a>
      <nav class="nav"><a href="https://hagali.gumroad.com" target="_blank" rel="noopener">Full Excel &amp; Sheets Kits &rarr;</a></nav>
    </header>
    <div class="hero">
      <h1>Free Instant Finance &amp; Business Calculators</h1>
      <p>Zero sign-up. Zero trackers. Instant answers in your browser — with optional full 5-tab Excel &amp; Google Sheets kits.</p>
    </div>
    <div class="grid">
      {''.join(cards)}
    </div>
    <footer>
      <span>&copy; 2027 Smart Calculators Hub &bull; 100% Static &bull; Zero External Trackers</span>
      <a href="https://hagali.gumroad.com" target="_blank" rel="noopener">Browse All Templates</a>
    </footer>
  </div>
</body>
</html>
"""
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(idx)

    # Build sitemap.xml & robots.txt for Google indexing
    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/{t['slug']}.html" for t in TOOLS]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{u}</loc></url>")
    sm.append("</urlset>")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    print(f"BUILT {len(TOOLS)} calculators + index.html + sitemap.xml in {OUT}")


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""
Editorial Fintech Static Site Generator — SmartCalculators (Mercury / Wise / Stripe inspired).
Generates index.html (with embedded live multi-tool workbench), 8 standalone SEO calculator pages,
styles.css, sitemap.xml, and robots.txt. Zero frameworks, zero clutter, 100% responsive.
"""
import os
import json

OUT = "/home/antigravity/ventures/smart-calculators/docs"
BASE_URL = "https://aligah94.github.io/smart-calculators"

TOOLS = [
    {
        "slug": "airbnb-roi-calculator",
        "title": "Airbnb & Short-Term Rental ROI Calculator",
        "short": "Airbnb & STR",
        "cat": "Real Estate",
        "eyebrow": "Short-Term Rental Underwriting",
        "desc": "Estimate annual booking revenue, turnover cleaning drag, RevPAR, and Cash-on-Cash return before signing a lease or purchase.",
        "gumroad_url": "https://hagali.gumroad.com/l/airbnb-str-profit-calculator-2027",
        "gumroad_name": "Airbnb & STR Profit Calculator (5-Tab Excel & Sheets)",
        "gumroad_price": "$19",
        "hero_label": "Estimated Annual Net Profit",
        "inputs": [
            ("adr", "Average Daily Rate", "$", "", 210, 50, 800, 5),
            ("occ", "Annual Occupancy", "", "%", 72, 20, 98, 1),
            ("fixed", "Monthly Fixed Costs (Rent, Utilities, Ins.)", "$", "", 2775, 500, 12000, 25),
            ("clean", "Cleaning Cost per Turnover", "$", "", 110, 0, 400, 5),
            ("stay", "Average Length of Stay", "", " nights", 3.2, 1, 14, 0.2),
            ("capex", "Startup Furnishing & Setup CapEx", "$", "", 11400, 1000, 60000, 250),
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
        return {
          hero: fmt$(net),
          heroSub: (net >= 0 ? 'Positive annual cash flow' : 'Operating deficit') + ' · ' + coc.toFixed(1) + '% Cash-on-Cash ROI',
          heroState: net >= 0 ? 'pos' : 'neg',
          segments: [
            { label: 'Net Profit', val: Math.max(0, net), color: '#0B4F3F' },
            { label: 'Fixed OpEx', val: annualFixed, color: '#2F3640' },
            { label: 'Cleaning & Host Fee', val: cleaning + hostFee, color: '#B49A6E' }
          ],
          rows: [
            ['Annual Gross Booking Revenue', fmt$(gross), ''],
            ['Host Platform Fee (3%)', '-' + fmt$(hostFee), 'muted'],
            ['Annual Cleaning Turnovers (' + Math.round(turnovers) + ' stays)', '-' + fmt$(cleaning), 'muted'],
            ['Annual Fixed Operating Costs', '-' + fmt$(annualFixed), 'muted'],
            ['RevPAR (Revenue / Available Night)', fmt$(revpar), ''],
            ['Estimated CapEx Payback', net > 0 ? payback.toFixed(1) + ' months' : 'N/A', '']
          ]
        };
        """,
    },
    {
        "slug": "saas-runway-calculator",
        "title": "SaaS Runway, Net Burn & LTV:CAC Calculator",
        "short": "SaaS Runway",
        "cat": "Startups",
        "eyebrow": "Startup Treasury & Unit Economics",
        "desc": "Model monthly net burn, remaining cash runway, annualized recurring revenue, and CAC payback period with clean unit economics.",
        "gumroad_url": "https://hagali.gumroad.com/l/saas-startup-mrr-runway-model-2027",
        "gumroad_name": "SaaS Startup MRR & 36-Mo Runway Model (Excel & Sheets)",
        "gumroad_price": "$24",
        "hero_label": "Implied Cash Runway",
        "inputs": [
            ("cash", "Cash Balance in Bank", "$", "", 350000, 10000, 3000000, 10000),
            ("mrr", "Monthly Recurring Revenue (MRR)", "$", "", 18000, 0, 250000, 1000),
            ("burn", "Monthly Gross Operating Burn", "$", "", 42000, 2000, 300000, 1000),
            ("arpu", "Average Revenue per Account", "$", "/mo", 99, 10, 1500, 5),
            ("churn", "Monthly Logo Churn", "", "%", 3.5, 0.5, 20, 0.5),
            ("cac", "Customer Acquisition Cost (CAC)", "$", "", 450, 25, 5000, 25),
        ],
        "js": """
        const netBurn = v.burn - v.mrr;
        const runway = netBurn > 0 ? v.cash / netBurn : 999;
        const arr = v.mrr * 12;
        const ltv = v.churn > 0 ? (v.arpu * 0.8) / (v.churn / 100) : 0;
        const ltvCac = v.cac > 0 ? ltv / v.cac : 0;
        const payback = v.arpu > 0 ? v.cac / (v.arpu * 0.8) : 0;
        return {
          hero: netBurn > 0 ? runway.toFixed(1) + ' mos' : 'Default Alive',
          heroSub: netBurn > 0 ? ('Net burn ' + fmt$(netBurn) + '/mo · LTV:CAC ' + ltvCac.toFixed(1) + 'x') : ('Cashflow positive +' + fmt$(-netBurn) + '/mo'),
          heroState: (netBurn <= 0 || runway >= 12) ? 'pos' : 'neg',
          segments: [
            { label: 'MRR Covered', val: Math.min(v.mrr, v.burn), color: '#0B4F3F' },
            { label: 'Net Monthly Burn', val: Math.max(0, netBurn), color: '#9E3A2F' }
          ],
          rows: [
            ['Annualized Run Rate (ARR)', fmt$(arr), ''],
            ['Monthly Net Burn', netBurn > 0 ? '-' + fmt$(netBurn) : '+' + fmt$(-netBurn), netBurn <= 0 ? 'pos' : 'neg'],
            ['Estimated Customer LTV (80% GM)', fmt$(ltv), ''],
            ['LTV : CAC Ratio (Benchmark >= 3.0x)', ltvCac.toFixed(2) + 'x', ltvCac >= 3 ? 'pos' : 'neg'],
            ['CAC Payback Period', payback.toFixed(1) + ' months', ''],
            ['Burn Multiple (Net Burn / MRR)', v.mrr > 0 ? (Math.max(0, netBurn) / v.mrr).toFixed(2) + 'x' : 'N/A', 'muted']
          ]
        };
        """,
    },
    {
        "slug": "freelancer-tax-calculator",
        "title": "Freelancer Quarterly Tax Reserve & Owner Pay Calculator",
        "short": "Freelancer Tax",
        "cat": "Freelance",
        "eyebrow": "Independent Cash Flow Allocation",
        "desc": "Split gross freelance revenue into deductible expenses, quarterly tax reserves, emergency buffers, and safe monthly owner pay.",
        "gumroad_url": "https://hagali.gumroad.com/l/freelancer-cashflow-tax-kit-2027",
        "gumroad_name": "Freelancer Cashflow, Invoice & Tax Reserve Kit (6-Tab Excel)",
        "gumroad_price": "$19",
        "hero_label": "Safe Monthly Owner Pay",
        "inputs": [
            ("rev", "Annual Collected Revenue", "$", "", 85000, 10000, 500000, 2500),
            ("exp", "Deductible Business Expenses", "$", "", 12000, 0, 150000, 500),
            ("tax", "Effective Tax Set-Aside Rate", "", "%", 28, 0, 50, 1),
            ("emerg", "Emergency Cash Reserve", "", "%", 10, 0, 30, 1),
        ],
        "js": """
        const taxable = Math.max(0, v.rev - v.exp);
        const taxAmt = taxable * (v.tax / 100);
        const quarterly = taxAmt / 4;
        const emergAmt = taxable * (v.emerg / 100);
        const takeHome = Math.max(0, taxable - taxAmt - emergAmt);
        return {
          hero: fmt$(takeHome / 12) + '/mo',
          heroSub: fmt$(takeHome) + ' safe annual take-home after ' + v.tax + '% tax & ' + v.emerg + '% reserve',
          heroState: 'pos',
          segments: [
            { label: 'Owner Take-Home', val: takeHome, color: '#0B4F3F' },
            { label: 'Tax Reserve', val: taxAmt, color: '#9E3A2F' },
            { label: 'Expenses & Buffer', val: v.exp + emergAmt, color: '#B49A6E' }
          ],
          rows: [
            ['Taxable Net Profit', fmt$(taxable), ''],
            ['Annual Tax Reserve (' + v.tax + '%)', '-' + fmt$(taxAmt), 'neg'],
            ['Quarterly Estimated Tax Payment', fmt$(quarterly) + ' / quarter', ''],
            ['Emergency Business Buffer (' + v.emerg + '%)', fmt$(emergAmt), 'muted'],
            ['Safe Annual Owner Pay', fmt$(takeHome), 'pos'],
            ['Effective Take-Home Share of Gross', v.rev > 0 ? ((takeHome / v.rev) * 100).toFixed(1) + '%' : '0%', 'muted']
          ]
        };
        """,
    },
    {
        "slug": "rental-property-roi-calculator",
        "title": "Rental Property Cash Flow, Cap Rate & ROI Calculator",
        "short": "Rental ROI",
        "cat": "Real Estate",
        "eyebrow": "Long-Term Buy & Hold Underwriting",
        "desc": "Stress-test residential rental deals with net operating income, Cap Rate, 1% rule screening, and Cash-on-Cash yield.",
        "gumroad_url": "https://hagali.gumroad.com/l/rental-property-roi-analyzer-2027",
        "gumroad_name": "Rental Property ROI & 10-Yr Equity Analyzer (Excel & Sheets)",
        "gumroad_price": "$19",
        "hero_label": "Monthly Net Cash Flow",
        "inputs": [
            ("price", "Purchase Price", "$", "", 320000, 50000, 2000000, 5000),
            ("down", "Total Cash Invested (Down + Closing)", "$", "", 74000, 10000, 500000, 2000),
            ("rent", "Monthly Gross Rent", "$", "", 2800, 500, 15000, 50),
            ("mortgage", "Monthly Mortgage (P&I)", "$", "", 1520, 0, 10000, 25),
            ("opex", "Monthly Tax, Ins., Maint & Vacancy", "$", "", 680, 100, 5000, 25),
        ],
        "js": """
        const noi = (v.rent - v.opex) * 12;
        const monthlyCF = v.rent - v.opex - v.mortgage;
        const annualCF = monthlyCF * 12;
        const capRate = v.price > 0 ? (noi / v.price) * 100 : 0;
        const coc = v.down > 0 ? (annualCF / v.down) * 100 : 0;
        const onePct = v.price > 0 ? (v.rent / v.price) * 100 : 0;
        return {
          hero: fmt$(monthlyCF) + '/mo',
          heroSub: fmt$(annualCF) + '/yr · ' + coc.toFixed(2) + '% Cash-on-Cash · ' + capRate.toFixed(2) + '% Cap Rate',
          heroState: monthlyCF >= 0 ? 'pos' : 'neg',
          segments: [
            { label: 'Net Cash Flow', val: Math.max(0, monthlyCF), color: '#0B4F3F' },
            { label: 'Debt Service (P&I)', val: v.mortgage, color: '#2F3640' },
            { label: 'Operating Expenses', val: v.opex, color: '#B49A6E' }
          ],
          rows: [
            ['Annual Net Operating Income (NOI)', fmt$(noi), ''],
            ['Annual Net Cash Flow', fmt$(annualCF), annualCF >= 0 ? 'pos' : 'neg'],
            ['Capitalization Rate (Cap Rate)', capRate.toFixed(2) + '%', capRate >= 6 ? 'pos' : ''],
            ['Cash-on-Cash Return', coc.toFixed(2) + '%', coc >= 8 ? 'pos' : ''],
            ['1% Rule Screen (Rent / Price)', onePct.toFixed(2) + '%', onePct >= 1 ? 'pos' : 'muted'],
            ['Operating Expense Ratio', v.rent > 0 ? ((v.opex / v.rent) * 100).toFixed(1) + '%' : '0%', 'muted']
          ]
        };
        """,
    },
    {
        "slug": "ecommerce-roas-calculator",
        "title": "E-Commerce Profit Margin & Break-Even ROAS Calculator",
        "short": "E-Com ROAS",
        "cat": "E-Commerce",
        "eyebrow": "DTC Unit Economics & Ad Scaling",
        "desc": "Calculate true contribution margin per order, break-even ROAS, maximum allowable CPA, and net monthly profit after ad spend.",
        "gumroad_url": "https://hagali.gumroad.com/l/ecommerce-profit-roas-tracker-2027",
        "gumroad_name": "E-Commerce Profit, SKU Margin & ROAS Tracker (Excel & Sheets)",
        "gumroad_price": "$19",
        "hero_label": "Monthly Net Profit After Ads",
        "inputs": [
            ("aov", "Average Order Value (AOV)", "$", "", 68, 10, 500, 1),
            ("cogs", "Landed COGS + Shipping", "$", "", 22, 1, 300, 1),
            ("fee", "Payment Processing Fee", "", "%", 2.9, 0.5, 8, 0.1),
            ("adspend", "Monthly Paid Ad Spend", "$", "", 5000, 250, 100000, 250),
            ("roas", "Current Blended ROAS", "", "x", 2.8, 0.5, 10, 0.1),
        ],
        "js": """
        const feeAmt = v.aov * (v.fee / 100) + 0.30;
        const margin = v.aov - v.cogs - feeAmt;
        const marginPct = v.aov > 0 ? (margin / v.aov) * 100 : 0;
        const beRoas = margin > 0 ? v.aov / margin : 0;
        const rev = v.adspend * v.roas;
        const orders = v.aov > 0 ? rev / v.aov : 0;
        const netProfit = (orders * margin) - v.adspend;
        return {
          hero: fmt$(netProfit) + '/mo',
          heroSub: 'Break-even ROAS: ' + beRoas.toFixed(2) + 'x · Contribution margin: ' + marginPct.toFixed(1) + '%',
          heroState: netProfit >= 0 ? 'pos' : 'neg',
          segments: [
            { label: 'Net Profit', val: Math.max(0, netProfit), color: '#0B4F3F' },
            { label: 'Ad Spend', val: v.adspend, color: '#2F3640' },
            { label: 'COGS & Fees', val: Math.max(0, orders * (v.cogs + feeAmt)), color: '#B49A6E' }
          ],
          rows: [
            ['Contribution Margin per Order', fmt$(margin) + ' (' + marginPct.toFixed(1) + '%)', margin > 0 ? 'pos' : 'neg'],
            ['Break-Even ROAS Threshold', beRoas.toFixed(2) + 'x', ''],
            ['Maximum Break-Even CPA', fmt$(margin), ''],
            ['Gross Monthly Ad-Driven Revenue', fmt$(rev), ''],
            ['Estimated Monthly Orders', Math.round(orders).toLocaleString(), 'muted'],
            ['Net Profit Margin on Revenue', rev > 0 ? ((netProfit / rev) * 100).toFixed(1) + '%' : '0%', netProfit >= 0 ? 'pos' : 'neg']
          ]
        };
        """,
    },
    {
        "slug": "debt-payoff-calculator",
        "title": "Debt Payoff & Extra Payment Interest Savings Calculator",
        "short": "Debt Payoff",
        "cat": "Personal Finance",
        "eyebrow": "Liability Amortization & Interest Drag",
        "desc": "Measure how extra monthly principal payments compress your debt-free timeline and eliminate compounding APR interest.",
        "gumroad_url": "https://hagali.gumroad.com/l/net-worth-debt-snowball-os-2027",
        "gumroad_name": "Net Worth & Debt Snowball vs Avalanche OS (Excel & Sheets)",
        "gumroad_price": "$14",
        "hero_label": "Total Interest Saved",
        "inputs": [
            ("bal", "Current Total Debt Balance", "$", "", 18500, 1000, 250000, 500),
            ("apr", "Weighted Average APR", "", "%", 19.5, 1, 36, 0.5),
            ("pmt", "Current Monthly Payment", "$", "", 550, 50, 5000, 25),
            ("extra", "Extra Monthly Principal Payment", "$", "", 250, 0, 3000, 25),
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
        return {
          hero: fmt$(saved),
          heroSub: (fast.m < 600 ? ('Debt-free in ' + fast.m + ' months (' + monthsSaved + ' months faster)') : 'Increase payment above monthly interest'),
          heroState: fast.m < 600 ? 'pos' : 'neg',
          segments: [
            { label: 'Principal Paid', val: v.bal, color: '#2F3640' },
            { label: 'Remaining Interest', val: fast.totInt, color: '#9E3A2F' },
            { label: 'Interest Avoided', val: saved, color: '#0B4F3F' }
          ],
          rows: [
            ['Accelerated Payoff Timeline', fast.m < 600 ? fast.m + ' months' : 'Never', 'pos'],
            ['Baseline Payoff Timeline', base.m < 600 ? base.m + ' months' : 'Never', 'muted'],
            ['Time Shaved Off Debt', monthsSaved + ' months', 'pos'],
            ['Total Interest Paid (Accelerated)', fmt$(fast.totInt), ''],
            ['Total Interest Paid (Baseline)', fmt$(base.totInt), 'muted'],
            ['New Monthly Payment', fmt$(v.pmt + v.extra) + '/mo', '']
          ]
        };
        """,
    },
    {
        "slug": "dividend-income-calculator",
        "title": "Dividend Snowball & DRIP Compounding Calculator",
        "short": "Dividends",
        "cat": "Investing",
        "eyebrow": "Compounding Passive Income Projection",
        "desc": "Forecast 10-year portfolio value, reinvested dividend compounding (DRIP), monthly passive income, and effective Yield on Cost.",
        "gumroad_url": "https://hagali.gumroad.com/l/dividend-stock-portfolio-tracker-2027",
        "gumroad_name": "Dividend & Stock Portfolio Income Tracker (5-Tab Excel)",
        "gumroad_price": "$19",
        "hero_label": "Projected Annual Dividends",
        "inputs": [
            ("start", "Starting Portfolio Value", "$", "", 50000, 1000, 1000000, 2500),
            ("monthly", "Monthly New Contribution", "$", "", 1000, 0, 15000, 100),
            ("yld", "Portfolio Dividend Yield", "", "%", 3.8, 0.5, 10, 0.1),
            ("growth", "Annual Price + Dividend Growth", "", "%", 6.5, 0, 15, 0.5),
            ("years", "Compounding Horizon", "", " yrs", 10, 1, 35, 1),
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
        return {
          hero: fmt$(annDiv) + '/yr',
          heroSub: fmt$(annDiv / 12) + '/mo passive income · ' + yoc.toFixed(2) + '% Yield on Cost',
          heroState: 'pos',
          segments: [
            { label: 'Total Contributions', val: totContrib, color: '#2F3640' },
            { label: 'Compounded Growth & DRIP', val: Math.max(0, val - totContrib), color: '#0B4F3F' }
          ],
          rows: [
            ['Projected Portfolio Value (Year ' + v.years + ')', fmt$(val), 'pos'],
            ['Monthly Passive Dividend Income', fmt$(annDiv / 12) + '/mo', 'pos'],
            ['Total Capital Contributed', fmt$(totContrib), ''],
            ['Compounded Growth & Reinvested Divs', fmt$(Math.max(0, val - totContrib)), 'pos'],
            ['Effective Yield on Cost (YoC)', yoc.toFixed(2) + '%', ''],
            ['Portfolio Growth Multiple', totContrib > 0 ? (val / totContrib).toFixed(2) + 'x' : '1.0x', 'muted']
          ]
        };
        """,
    },
    {
        "slug": "home-remodel-budget-calculator",
        "title": "Home Renovation Budget & 15% Contingency Estimator",
        "short": "Home Remodel",
        "cat": "Home & Planning",
        "eyebrow": "Construction Cost & Reserve Planning",
        "desc": "Calculate total remodel funding needs across labor, materials, permits, contingency reserve, and installed cost per square foot.",
        "gumroad_url": "https://hagali.gumroad.com/l/home-renovation-remodel-budget-tracker-2027",
        "gumroad_name": "Home Renovation & Remodel Budget Tracker (5-Tab Excel)",
        "gumroad_price": "$16",
        "hero_label": "Total Funded Budget Needed",
        "inputs": [
            ("labor", "Contractor & Trade Labor", "$", "", 24000, 1000, 250000, 1000),
            ("mat", "Materials, Cabinets & Finishes", "$", "", 18000, 1000, 200000, 1000),
            ("permits", "Permits, Design & Hauling", "$", "", 3500, 0, 30000, 250),
            ("cont", "Contingency Reserve Buffer", "", "%", 15, 0, 30, 1),
            ("sqft", "Remodeled Area", "", " sq ft", 650, 50, 5000, 25),
        ],
        "js": """
        const base = v.labor + v.mat + v.permits;
        const reserve = base * (v.cont / 100);
        const total = base + reserve;
        const psf = v.sqft > 0 ? total / v.sqft : 0;
        return {
          hero: fmt$(total),
          heroSub: fmt$(psf) + ' per sq ft · Includes ' + fmt$(reserve) + ' (' + v.cont + '% safety buffer)',
          heroState: 'pos',
          segments: [
            { label: 'Labor', val: v.labor, color: '#2F3640' },
            { label: 'Materials', val: v.mat, color: '#0B4F3F' },
            { label: 'Permits & Contingency', val: v.permits + reserve, color: '#B49A6E' }
          ],
          rows: [
            ['Base Construction Estimate', fmt$(base), ''],
            ['Contingency Reserve (' + v.cont + '%)', fmt$(reserve), 'neg'],
            ['Installed Cost per Sq Ft', fmt$(psf) + ' / sq ft', ''],
            ['Labor Share of Base', base > 0 ? ((v.labor / base) * 100).toFixed(1) + '%' : '0%', 'muted'],
            ['Materials Share of Base', base > 0 ? ((v.mat / base) * 100).toFixed(1) + '%' : '0%', 'muted'],
            ['Permits & Design Share', base > 0 ? ((v.permits / base) * 100).toFixed(1) + '%' : '0%', 'muted']
          ]
        };
        """,
    },
]

FONT_LINKS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">'
)

CSS = """
:root {
  --paper: #FAF9F6;
  --surface: #FFFFFF;
  --surface-subtle: #F3F1EC;
  --ink: #111315;
  --ink-secondary: #545B66;
  --ink-muted: #7C8490;
  --hairline: #E6E3DC;
  --hairline-strong: #D4CFC5;
  --accent: #0B4F3F;
  --accent-hover: #083D30;
  --accent-soft: #EBF3F0;
  --pos: #0B6B4F;
  --neg: #A63228;
  --radius-sm: 6px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --shadow-card: 0 1px 2px rgba(17, 19, 21, 0.04), 0 8px 24px rgba(17, 19, 21, 0.03);
}

*, *::before, *::after { box-sizing: border-box; }
html { -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: 15px;
  line-height: 1.55;
}

.container { max-width: 1080px; margin: 0 auto; padding: 0 24px; }

/* Header */
.site-header {
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(250, 249, 246, 0.88);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--hairline);
}
.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
  gap: 16px;
}
.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  color: var(--ink);
  font-weight: 600;
  font-size: 15px;
  letter-spacing: -0.02em;
}
.brand-mark {
  width: 26px;
  height: 26px;
  border-radius: 6px;
  background: var(--ink);
  color: var(--paper);
  display: grid;
  place-items: center;
  font-family: 'Instrument Serif', Georgia, serif;
  font-size: 17px;
  font-style: italic;
}
.nav-links { display: flex; align-items: center; gap: 22px; }
.nav-links a {
  text-decoration: none;
  color: var(--ink-secondary);
  font-size: 13.5px;
  font-weight: 500;
  transition: color 0.15s ease;
}
.nav-links a:hover { color: var(--ink); }
.nav-cta {
  padding: 7px 14px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--hairline-strong);
  background: var(--surface);
  color: var(--ink) !important;
  font-weight: 600 !important;
}
.nav-cta:hover { border-color: var(--ink); }

/* Editorial Hero */
.hero { padding: 48px 0 32px; max-width: 760px; }
.eyebrow {
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 12px;
}
.hero h1 {
  font-family: 'Instrument Serif', Georgia, serif;
  font-weight: 400;
  font-size: clamp(34px, 5vw, 52px);
  line-height: 1.08;
  letter-spacing: -0.02em;
  margin: 0 0 14px;
  color: var(--ink);
}
.hero p {
  margin: 0;
  font-size: 16px;
  color: var(--ink-secondary);
  max-width: 620px;
}

/* Tool Switcher Strip (Homepage Workbench) */
.switcher-wrap {
  margin: 12px 0 24px;
  border-bottom: 1px solid var(--hairline);
  overflow-x: auto;
  scrollbar-width: none;
}
.switcher-wrap::-webkit-scrollbar { display: none; }
.switcher {
  display: inline-flex;
  gap: 6px;
  padding-bottom: 10px;
}
.tab-btn {
  appearance: none;
  border: 1px solid transparent;
  background: transparent;
  color: var(--ink-secondary);
  font-family: inherit;
  font-size: 13.5px;
  font-weight: 500;
  padding: 7px 13px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.15s ease;
}
.tab-btn:hover { color: var(--ink); background: var(--surface-subtle); }
.tab-btn.active {
  background: var(--ink);
  color: var(--paper);
  font-weight: 600;
}

/* Main Calculator Workbench */
.workbench {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.08fr);
  gap: 24px;
  align-items: start;
  margin-bottom: 56px;
}
@media (max-width: 820px) {
  .workbench { grid-template-columns: 1fr; }
}
.panel {
  background: var(--surface);
  border: 1px solid var(--hairline);
  border-radius: var(--radius-lg);
  padding: 28px;
  box-shadow: var(--shadow-card);
}
.panel-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding-bottom: 16px;
  margin-bottom: 20px;
  border-bottom: 1px solid var(--hairline);
}
.panel-title {
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--ink-secondary);
}
.reset-btn {
  appearance: none;
  background: none;
  border: none;
  color: var(--ink-muted);
  font-family: inherit;
  font-size: 12.5px;
  font-weight: 500;
  cursor: pointer;
  padding: 0;
}
.reset-btn:hover { color: var(--ink); text-decoration: underline; }

/* Inputs with tactile range sliders */
.input-group { margin-bottom: 20px; }
.input-group:last-child { margin-bottom: 0; }
.input-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}
.input-row label {
  font-size: 13.5px;
  font-weight: 500;
  color: var(--ink);
}
.num-wrap {
  display: inline-flex;
  align-items: center;
  background: var(--paper);
  border: 1px solid var(--hairline-strong);
  border-radius: var(--radius-sm);
  padding: 4px 10px;
  min-width: 118px;
  transition: border-color 0.15s ease;
}
.num-wrap:focus-within { border-color: var(--accent); background: var(--surface); }
.num-affix {
  font-family: 'JetBrains Mono', monospace;
  font-size: 13px;
  color: var(--ink-muted);
  user-select: none;
}
.num-wrap input[type="number"] {
  width: 100%;
  border: none;
  background: transparent;
  font-family: 'JetBrains Mono', monospace;
  font-size: 14px;
  font-weight: 500;
  color: var(--ink);
  text-align: right;
  font-variant-numeric: tabular-nums;
  outline: none;
  -moz-appearance: textfield;
}
.num-wrap input[type="number"]::-webkit-outer-spin-button,
.num-wrap input[type="number"]::-webkit-inner-spin-button { -webkit-appearance: none; margin: 0; }

input[type="range"] {
  -webkit-appearance: none;
  appearance: none;
  width: 100%;
  height: 4px;
  background: var(--hairline);
  border-radius: 999px;
  outline: none;
  cursor: pointer;
}
input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  background: var(--ink);
  border: 2px solid var(--surface);
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25);
  transition: transform 0.12s ease;
}
input[type="range"]::-webkit-slider-thumb:hover { transform: scale(1.15); }

/* Hero Output (Mercury / Wise clarity) */
.hero-metric { padding-bottom: 22px; border-bottom: 1px solid var(--hairline); }
.hero-metric-lbl {
  font-size: 12.5px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-muted);
}
.hero-metric-val {
  font-family: 'JetBrains Mono', monospace;
  font-size: clamp(32px, 4.5vw, 44px);
  font-weight: 600;
  letter-spacing: -0.03em;
  font-variant-numeric: tabular-nums;
  margin: 6px 0 4px;
  line-height: 1.1;
}
.hero-metric-val.pos { color: var(--pos); }
.hero-metric-val.neg { color: var(--neg); }
.hero-metric-sub { font-size: 13.5px; color: var(--ink-secondary); }

/* Composition Bar */
.comp-wrap { padding: 18px 0; border-bottom: 1px solid var(--hairline); }
.comp-bar {
  display: flex;
  height: 10px;
  border-radius: 999px;
  overflow: hidden;
  background: var(--surface-subtle);
  gap: 2px;
}
.comp-seg { height: 100%; transition: width 0.25s ease; }
.comp-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-top: 10px;
  font-size: 12px;
  color: var(--ink-secondary);
}
.comp-item { display: inline-flex; align-items: center; gap: 6px; }
.comp-dot { width: 8px; height: 8px; border-radius: 2px; }

/* Stripe-style Tabular Ledger */
.ledger { width: 100%; border-collapse: collapse; margin-top: 6px; }
.ledger tr { border-bottom: 1px solid var(--hairline); }
.ledger tr:last-child { border-bottom: none; }
.ledger td { padding: 11px 0; font-size: 13.5px; }
.ledger td:first-child { color: var(--ink-secondary); padding-right: 12px; }
.ledger td:last-child {
  text-align: right;
  font-family: 'JetBrains Mono', monospace;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  color: var(--ink);
  white-space: nowrap;
}
.ledger td.pos { color: var(--pos); font-weight: 600; }
.ledger td.neg { color: var(--neg); font-weight: 600; }
.ledger td.muted { color: var(--ink-muted); }

/* Action Row & Editorial Gumroad Callout */
.result-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px solid var(--hairline);
}
.copy-btn {
  appearance: none;
  background: var(--paper);
  border: 1px solid var(--hairline-strong);
  border-radius: var(--radius-sm);
  padding: 7px 12px;
  font-family: inherit;
  font-size: 12.5px;
  font-weight: 500;
  color: var(--ink);
  cursor: pointer;
}
.copy-btn:hover { border-color: var(--ink); }

.pro-callout {
  margin-top: 20px;
  padding: 18px 20px;
  border-radius: var(--radius-md);
  background: var(--accent-soft);
  border: 1px solid rgba(11, 79, 63, 0.18);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}
.pro-callout h3 { margin: 0 0 3px; font-size: 14.5px; font-weight: 600; color: var(--ink); }
.pro-callout p { margin: 0; font-size: 13px; color: var(--ink-secondary); }
.pro-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--accent);
  color: #FFFFFF;
  text-decoration: none;
  font-size: 13.5px;
  font-weight: 600;
  padding: 10px 16px;
  border-radius: var(--radius-sm);
  white-space: nowrap;
  transition: background 0.15s ease;
}
.pro-btn:hover { background: var(--accent-hover); }

/* Editorial Directory Grid */
.section-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--hairline);
}
.section-head h2 {
  font-family: 'Instrument Serif', Georgia, serif;
  font-weight: 400;
  font-size: 28px;
  margin: 0;
}
.section-head span { font-size: 13px; color: var(--ink-muted); }

.dir-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 16px;
  margin-bottom: 64px;
}
.dir-card {
  background: var(--surface);
  border: 1px solid var(--hairline);
  border-radius: var(--radius-md);
  padding: 20px;
  text-decoration: none;
  color: inherit;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: border-color 0.15s ease, transform 0.15s ease;
}
.dir-card:hover { border-color: var(--ink); transform: translateY(-2px); }
.dir-cat {
  font-size: 11.5px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent);
  margin-bottom: 8px;
}
.dir-card h3 { margin: 0 0 6px; font-size: 16px; font-weight: 600; letter-spacing: -0.01em; }
.dir-card p { margin: 0 0 14px; font-size: 13px; color: var(--ink-secondary); }
.dir-go { font-size: 12.5px; font-weight: 600; color: var(--ink); }

/* Footer */
.site-footer {
  border-top: 1px solid var(--hairline);
  padding: 28px 0 44px;
  font-size: 13px;
  color: var(--ink-muted);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}
.site-footer a { color: var(--ink-secondary); text-decoration: none; }
.site-footer a:hover { color: var(--ink); }

@media (max-width: 600px) {
  .panel { padding: 20px; }
  .nav-links a:not(.nav-cta) { display: none; }
}
"""


def render_tool_script_engine():
    """Shared client-side calculator renderer supporting synced sliders, composition bar, ledger, and copy."""
    tools_js = []
    for t in TOOLS:
        inp_arr = json.dumps([
            {"k": k, "lbl": lbl, "pre": pre, "suf": suf, "def": d, "min": mn, "max": mx, "step": st}
            for (k, lbl, pre, suf, d, mn, mx, st) in t["inputs"]
        ])
        tools_js.append(f"""  "{t['slug']}": {{
    slug: {json.dumps(t['slug'])},
    title: {json.dumps(t['title'])},
    short: {json.dumps(t['short'])},
    cat: {json.dumps(t['cat'])},
    eyebrow: {json.dumps(t['eyebrow'])},
    desc: {json.dumps(t['desc'])},
    heroLabel: {json.dumps(t['hero_label'])},
    gumroadUrl: {json.dumps(t['gumroad_url'])},
    gumroadName: {json.dumps(t['gumroad_name'])},
    gumroadPrice: {json.dumps(t['gumroad_price'])},
    inputs: {inp_arr},
    compute(v) {{
      {t['js']}
    }}
  }}""")

    return """const fmt$ = (n) => {
  const neg = n < 0;
  return (neg ? '-$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US');
};

const TOOLS = {
""" + ",\n".join(tools_js) + """
};

function mountCalculator(slug) {
  const tool = TOOLS[slug];
  if (!tool) return;
  const inputsEl = document.getElementById('calc-inputs');
  const resultsEl = document.getElementById('calc-results');
  const state = {};
  tool.inputs.forEach(i => { state[i.k] = i.def; });

  inputsEl.innerHTML = tool.inputs.map(i => `
    <div class="input-group">
      <div class="input-row">
        <label for="num_${i.k}">${i.lbl}</label>
        <div class="num-wrap">
          ${i.pre ? `<span class="num-affix">${i.pre}</span>` : ''}
          <input id="num_${i.k}" type="number" step="${i.step}" value="${i.def}" />
          ${i.suf ? `<span class="num-affix">${i.suf}</span>` : ''}
        </div>
      </div>
      <input id="rng_${i.k}" type="range" min="${i.min}" max="${i.max}" step="${i.step}" value="${i.def}" />
    </div>
  `).join('');

  function renderOutput() {
    const out = tool.compute(state);
    const totalSeg = out.segments.reduce((s, x) => s + Math.max(0, x.val), 0) || 1;
    const segHtml = out.segments.map(s => {
      const pct = Math.max(0, (s.val / totalSeg) * 100);
      return `<div class="comp-seg" style="width:${pct.toFixed(1)}%;background:${s.color}" title="${s.label}: ${fmt$(s.val)}"></div>`;
    }).join('');
    const legHtml = out.segments.map(s =>
      `<span class="comp-item"><span class="comp-dot" style="background:${s.color}"></span>${s.label}</span>`
    ).join('');
    const rowsHtml = out.rows.map(([l, val, cls]) =>
      `<tr><td>${l}</td><td class="${cls}">${val}</td></tr>`
    ).join('');

    resultsEl.innerHTML = `
      <div class="hero-metric">
        <div class="hero-metric-lbl">${tool.heroLabel}</div>
        <div class="hero-metric-val ${out.heroState}">${out.hero}</div>
        <div class="hero-metric-sub">${out.heroSub}</div>
      </div>
      <div class="comp-wrap">
        <div class="comp-bar">${segHtml}</div>
        <div class="comp-legend">${legHtml}</div>
      </div>
      <table class="ledger"><tbody>${rowsHtml}</tbody></table>
      <div class="result-actions">
        <span style="font-size:12px;color:var(--ink-muted)">Instant client-side model · Zero data stored</span>
        <button id="copy-summary" class="copy-btn" type="button">Copy Summary</button>
      </div>
      <div class="pro-callout">
        <div>
          <h3>Need the full multi-tab model?</h3>
          <p>${tool.gumroadName} — Excel &amp; Google Sheets, zero macros.</p>
        </div>
        <a class="pro-btn" href="${tool.gumroadUrl}" target="_blank" rel="noopener">Get Spreadsheet (${tool.gumroadPrice}) &rarr;</a>
      </div>
    `;

    document.getElementById('copy-summary').onclick = () => {
      const txt = [tool.title, `${tool.heroLabel}: ${out.hero}`, ...out.rows.map(r => `${r[0]}: ${r[1]}`)].join('\\n');
      navigator.clipboard?.writeText(txt);
      const b = document.getElementById('copy-summary');
      b.textContent = 'Copied';
      setTimeout(() => { b.textContent = 'Copy Summary'; }, 1400);
    };
  }

  tool.inputs.forEach(i => {
    const num = document.getElementById('num_' + i.k);
    const rng = document.getElementById('rng_' + i.k);
    num.addEventListener('input', () => {
      state[i.k] = parseFloat(num.value) || 0;
      rng.value = Math.min(i.max, Math.max(i.min, state[i.k]));
      renderOutput();
    });
    rng.addEventListener('input', () => {
      state[i.k] = parseFloat(rng.value) || 0;
      num.value = state[i.k];
      renderOutput();
    });
  });

  const resetBtn = document.getElementById('reset-inputs');
  if (resetBtn) {
    resetBtn.onclick = () => mountCalculator(slug);
  }
  renderOutput();
}
"""


def build():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "styles.css"), "w") as f:
        f.write(CSS.strip() + "\n")
    with open(os.path.join(OUT, "engine.js"), "w") as f:
        f.write(render_tool_script_engine().strip() + "\n")

    # 1. Build 8 standalone SEO calculator pages
    for t in TOOLS:
        ld_json = json.dumps({
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "name": t["title"],
            "description": t["desc"],
            "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        })
        related = "".join(
            f'<a class="dir-card" href="{o["slug"]}.html">'
            f'<div><div class="dir-cat">{o["cat"]}</div><h3>{o["short"]}</h3><p>{o["desc"]}</p></div>'
            f'<span class="dir-go">Open model &rarr;</span></a>'
            for o in TOOLS if o["slug"] != t["slug"]
        )[:4000]
        # Keep top 4 related
        rel_cards = "".join(
            f'<a class="dir-card" href="{o["slug"]}.html">'
            f'<div><div class="dir-cat">{o["cat"]}</div><h3>{o["short"]}</h3><p>{o["desc"]}</p></div>'
            f'<span class="dir-go">Open model &rarr;</span></a>'
            for o in [x for x in TOOLS if x["slug"] != t["slug"]][:4]
        )
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']} — SmartCalculators</title>
  <meta name="description" content="{t['desc']}">
  <link rel="canonical" href="{BASE_URL}/{t['slug']}.html">
  {FONT_LINKS}
  <link rel="stylesheet" href="styles.css">
  <script type="application/ld+json">{ld_json}</script>
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="./"><span class="brand-mark">S</span>SmartCalculators</a>
      <nav class="nav-links">
        <a href="./">All Calculators</a>
        <a class="nav-cta" href="https://hagali.gumroad.com" target="_blank" rel="noopener">Excel Templates</a>
      </nav>
    </div>
  </header>

  <main class="container">
    <section class="hero">
      <div class="eyebrow">{t['eyebrow']}</div>
      <h1>{t['title']}</h1>
      <p>{t['desc']}</p>
    </section>

    <section class="workbench">
      <div class="panel">
        <div class="panel-head">
          <span class="panel-title">Assumptions</span>
          <button id="reset-inputs" class="reset-btn" type="button">Reset defaults</button>
        </div>
        <div id="calc-inputs"></div>
      </div>
      <div class="panel" id="calc-results"></div>
    </section>

    <section>
      <div class="section-head">
        <h2>More Financial Models</h2>
        <span>Zero sign-up · Browser-native</span>
      </div>
      <div class="dir-grid">{rel_cards}</div>
    </section>
  </main>

  <footer class="container site-footer">
    <span>&copy; 2027 SmartCalculators &bull; 100% browser-based, zero tracking.</span>
    <a href="./">&larr; All 8 Calculators</a>
  </footer>

  <script src="engine.js"></script>
  <script>mountCalculator({json.dumps(t['slug'])});</script>
</body>
</html>
"""
        with open(os.path.join(OUT, f"{t['slug']}.html"), "w") as f:
            f.write(html)

    # 2. Build Homepage (Wise-style live interactive workbench right above the fold + Editorial Directory)
    tabs_html = "".join(
        f'<button class="tab-btn{" active" if i == 0 else ""}" data-slug="{t["slug"]}" type="button">{t["short"]}</button>'
        for i, t in enumerate(TOOLS)
    )
    dir_html = "".join(
        f'<a class="dir-card" href="{t["slug"]}.html">'
        f'<div><div class="dir-cat">{t["cat"]}</div><h3>{t["title"]}</h3><p>{t["desc"]}</p></div>'
        f'<span class="dir-go">Open full page &rarr;</span></a>'
        for t in TOOLS
    )
    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>SmartCalculators — Precision Financial &amp; Business Models</title>
  <meta name="description" content="Editorial-grade, zero-sign-up browser calculators for Airbnb ROI, SaaS runway, freelancer tax reserves, rental cash flow, e-commerce ROAS, debt payoff, dividends, and home remodels.">
  <link rel="canonical" href="{BASE_URL}/">
  {FONT_LINKS}
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="./"><span class="brand-mark">S</span>SmartCalculators</a>
      <nav class="nav-links">
        <a href="#directory">All 8 Models</a>
        <a class="nav-cta" href="https://hagali.gumroad.com" target="_blank" rel="noopener">Excel Templates</a>
      </nav>
    </div>
  </header>

  <main class="container">
    <section class="hero">
      <div class="eyebrow">Precision Financial Instruments</div>
      <h1>Clear numbers before you commit capital.</h1>
      <p>Interactive underwriting, cash-flow, and unit-economics models that run privately in your browser. Adjust any assumption below for immediate answers.</p>
    </section>

    <div class="switcher-wrap" role="tablist" aria-label="Select calculator">
      <div class="switcher">{tabs_html}</div>
    </div>

    <section class="workbench" aria-live="polite">
      <div class="panel">
        <div class="panel-head">
          <span id="active-title" class="panel-title">Airbnb &amp; Short-Term Rental ROI</span>
          <button id="reset-inputs" class="reset-btn" type="button">Reset defaults</button>
        </div>
        <div id="calc-inputs"></div>
      </div>
      <div class="panel" id="calc-results"></div>
    </section>

    <section id="directory">
      <div class="section-head">
        <h2>Standalone Calculator Pages</h2>
        <span>8 models &bull; Direct bookmarkable links</span>
      </div>
      <div class="dir-grid">{dir_html}</div>
    </section>
  </main>

  <footer class="container site-footer">
    <span>&copy; 2027 SmartCalculators &bull; Private browser execution &bull; Zero trackers.</span>
    <a href="https://hagali.gumroad.com" target="_blank" rel="noopener">Full Excel &amp; Google Sheets Library &rarr;</a>
  </footer>

  <script src="engine.js"></script>
  <script>
    const buttons = document.querySelectorAll('.tab-btn');
    function selectTool(slug) {{
      buttons.forEach(b => b.classList.toggle('active', b.dataset.slug === slug));
      document.getElementById('active-title').textContent = TOOLS[slug].title;
      mountCalculator(slug);
    }}
    buttons.forEach(b => b.addEventListener('click', () => selectTool(b.dataset.slug)));
    selectTool('airbnb-roi-calculator');
  </script>
</body>
</html>
"""
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(index_html)

    # Sitemap & Robots
    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/{t['slug']}.html" for t in TOOLS]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{u}</loc></url>")
    sm.append("</urlset>")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    print(f"REBUILT Editorial Fintech SmartCalculators ({len(TOOLS)} models) in {OUT}")


if __name__ == "__main__":
    build()

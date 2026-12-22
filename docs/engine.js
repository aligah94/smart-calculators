const fmt$ = (n) => {
  const neg = n < 0;
  return (neg ? '-$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US');
};

const TOOLS = {
  "airbnb-roi-calculator": {
    slug: "airbnb-roi-calculator",
    title: "Airbnb & Short-Term Rental ROI Calculator",
    short: "Airbnb & STR",
    cat: "Real Estate",
    eyebrow: "Short-Term Rental Underwriting",
    desc: "Estimate annual booking revenue, turnover cleaning drag, RevPAR, and Cash-on-Cash return before signing a lease or purchase.",
    heroLabel: "Estimated Annual Net Profit",
    gumroadUrl: "https://hagali.gumroad.com/l/airbnb-str-profit-calculator-2027",
    gumroadName: "Airbnb & STR Profit Calculator (5-Tab Excel & Sheets)",
    gumroadPrice: "$19",
    inputs: [{"k": "adr", "lbl": "Average Daily Rate", "pre": "$", "suf": "", "def": 210, "min": 50, "max": 800, "step": 5}, {"k": "occ", "lbl": "Annual Occupancy", "pre": "", "suf": "%", "def": 72, "min": 20, "max": 98, "step": 1}, {"k": "fixed", "lbl": "Monthly Fixed Costs (Rent, Utilities, Ins.)", "pre": "$", "suf": "", "def": 2775, "min": 500, "max": 12000, "step": 25}, {"k": "clean", "lbl": "Cleaning Cost per Turnover", "pre": "$", "suf": "", "def": 110, "min": 0, "max": 400, "step": 5}, {"k": "stay", "lbl": "Average Length of Stay", "pre": "", "suf": " nights", "def": 3.2, "min": 1, "max": 14, "step": 0.2}, {"k": "capex", "lbl": "Startup Furnishing & Setup CapEx", "pre": "$", "suf": "", "def": 11400, "min": 1000, "max": 60000, "step": 250}],
    compute(v) {
      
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
        
    }
  },
  "saas-runway-calculator": {
    slug: "saas-runway-calculator",
    title: "SaaS Runway, Net Burn & LTV:CAC Calculator",
    short: "SaaS Runway",
    cat: "Startups",
    eyebrow: "Startup Treasury & Unit Economics",
    desc: "Model monthly net burn, remaining cash runway, annualized recurring revenue, and CAC payback period with clean unit economics.",
    heroLabel: "Implied Cash Runway",
    gumroadUrl: "https://hagali.gumroad.com/l/saas-startup-mrr-runway-model-2027",
    gumroadName: "SaaS Startup MRR & 36-Mo Runway Model (Excel & Sheets)",
    gumroadPrice: "$24",
    inputs: [{"k": "cash", "lbl": "Cash Balance in Bank", "pre": "$", "suf": "", "def": 350000, "min": 10000, "max": 3000000, "step": 10000}, {"k": "mrr", "lbl": "Monthly Recurring Revenue (MRR)", "pre": "$", "suf": "", "def": 18000, "min": 0, "max": 250000, "step": 1000}, {"k": "burn", "lbl": "Monthly Gross Operating Burn", "pre": "$", "suf": "", "def": 42000, "min": 2000, "max": 300000, "step": 1000}, {"k": "arpu", "lbl": "Average Revenue per Account", "pre": "$", "suf": "/mo", "def": 99, "min": 10, "max": 1500, "step": 5}, {"k": "churn", "lbl": "Monthly Logo Churn", "pre": "", "suf": "%", "def": 3.5, "min": 0.5, "max": 20, "step": 0.5}, {"k": "cac", "lbl": "Customer Acquisition Cost (CAC)", "pre": "$", "suf": "", "def": 450, "min": 25, "max": 5000, "step": 25}],
    compute(v) {
      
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
        
    }
  },
  "freelancer-tax-calculator": {
    slug: "freelancer-tax-calculator",
    title: "Freelancer Quarterly Tax Reserve & Owner Pay Calculator",
    short: "Freelancer Tax",
    cat: "Freelance",
    eyebrow: "Independent Cash Flow Allocation",
    desc: "Split gross freelance revenue into deductible expenses, quarterly tax reserves, emergency buffers, and safe monthly owner pay.",
    heroLabel: "Safe Monthly Owner Pay",
    gumroadUrl: "https://hagali.gumroad.com/l/freelancer-cashflow-tax-kit-2027",
    gumroadName: "Freelancer Cashflow, Invoice & Tax Reserve Kit (6-Tab Excel)",
    gumroadPrice: "$19",
    inputs: [{"k": "rev", "lbl": "Annual Collected Revenue", "pre": "$", "suf": "", "def": 85000, "min": 10000, "max": 500000, "step": 2500}, {"k": "exp", "lbl": "Deductible Business Expenses", "pre": "$", "suf": "", "def": 12000, "min": 0, "max": 150000, "step": 500}, {"k": "tax", "lbl": "Effective Tax Set-Aside Rate", "pre": "", "suf": "%", "def": 28, "min": 0, "max": 50, "step": 1}, {"k": "emerg", "lbl": "Emergency Cash Reserve", "pre": "", "suf": "%", "def": 10, "min": 0, "max": 30, "step": 1}],
    compute(v) {
      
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
        
    }
  },
  "rental-property-roi-calculator": {
    slug: "rental-property-roi-calculator",
    title: "Rental Property Cash Flow, Cap Rate & ROI Calculator",
    short: "Rental ROI",
    cat: "Real Estate",
    eyebrow: "Long-Term Buy & Hold Underwriting",
    desc: "Stress-test residential rental deals with net operating income, Cap Rate, 1% rule screening, and Cash-on-Cash yield.",
    heroLabel: "Monthly Net Cash Flow",
    gumroadUrl: "https://hagali.gumroad.com/l/rental-property-roi-analyzer-2027",
    gumroadName: "Rental Property ROI & 10-Yr Equity Analyzer (Excel & Sheets)",
    gumroadPrice: "$19",
    inputs: [{"k": "price", "lbl": "Purchase Price", "pre": "$", "suf": "", "def": 320000, "min": 50000, "max": 2000000, "step": 5000}, {"k": "down", "lbl": "Total Cash Invested (Down + Closing)", "pre": "$", "suf": "", "def": 74000, "min": 10000, "max": 500000, "step": 2000}, {"k": "rent", "lbl": "Monthly Gross Rent", "pre": "$", "suf": "", "def": 2800, "min": 500, "max": 15000, "step": 50}, {"k": "mortgage", "lbl": "Monthly Mortgage (P&I)", "pre": "$", "suf": "", "def": 1520, "min": 0, "max": 10000, "step": 25}, {"k": "opex", "lbl": "Monthly Tax, Ins., Maint & Vacancy", "pre": "$", "suf": "", "def": 680, "min": 100, "max": 5000, "step": 25}],
    compute(v) {
      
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
        
    }
  },
  "ecommerce-roas-calculator": {
    slug: "ecommerce-roas-calculator",
    title: "E-Commerce Profit Margin & Break-Even ROAS Calculator",
    short: "E-Com ROAS",
    cat: "E-Commerce",
    eyebrow: "DTC Unit Economics & Ad Scaling",
    desc: "Calculate true contribution margin per order, break-even ROAS, maximum allowable CPA, and net monthly profit after ad spend.",
    heroLabel: "Monthly Net Profit After Ads",
    gumroadUrl: "https://hagali.gumroad.com/l/ecommerce-profit-roas-tracker-2027",
    gumroadName: "E-Commerce Profit, SKU Margin & ROAS Tracker (Excel & Sheets)",
    gumroadPrice: "$19",
    inputs: [{"k": "aov", "lbl": "Average Order Value (AOV)", "pre": "$", "suf": "", "def": 68, "min": 10, "max": 500, "step": 1}, {"k": "cogs", "lbl": "Landed COGS + Shipping", "pre": "$", "suf": "", "def": 22, "min": 1, "max": 300, "step": 1}, {"k": "fee", "lbl": "Payment Processing Fee", "pre": "", "suf": "%", "def": 2.9, "min": 0.5, "max": 8, "step": 0.1}, {"k": "adspend", "lbl": "Monthly Paid Ad Spend", "pre": "$", "suf": "", "def": 5000, "min": 250, "max": 100000, "step": 250}, {"k": "roas", "lbl": "Current Blended ROAS", "pre": "", "suf": "x", "def": 2.8, "min": 0.5, "max": 10, "step": 0.1}],
    compute(v) {
      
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
        
    }
  },
  "debt-payoff-calculator": {
    slug: "debt-payoff-calculator",
    title: "Debt Payoff & Extra Payment Interest Savings Calculator",
    short: "Debt Payoff",
    cat: "Personal Finance",
    eyebrow: "Liability Amortization & Interest Drag",
    desc: "Measure how extra monthly principal payments compress your debt-free timeline and eliminate compounding APR interest.",
    heroLabel: "Total Interest Saved",
    gumroadUrl: "https://hagali.gumroad.com/l/net-worth-debt-snowball-os-2027",
    gumroadName: "Net Worth & Debt Snowball vs Avalanche OS (Excel & Sheets)",
    gumroadPrice: "$14",
    inputs: [{"k": "bal", "lbl": "Current Total Debt Balance", "pre": "$", "suf": "", "def": 18500, "min": 1000, "max": 250000, "step": 500}, {"k": "apr", "lbl": "Weighted Average APR", "pre": "", "suf": "%", "def": 19.5, "min": 1, "max": 36, "step": 0.5}, {"k": "pmt", "lbl": "Current Monthly Payment", "pre": "$", "suf": "", "def": 550, "min": 50, "max": 5000, "step": 25}, {"k": "extra", "lbl": "Extra Monthly Principal Payment", "pre": "$", "suf": "", "def": 250, "min": 0, "max": 3000, "step": 25}],
    compute(v) {
      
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
        
    }
  },
  "dividend-income-calculator": {
    slug: "dividend-income-calculator",
    title: "Dividend Snowball & DRIP Compounding Calculator",
    short: "Dividends",
    cat: "Investing",
    eyebrow: "Compounding Passive Income Projection",
    desc: "Forecast 10-year portfolio value, reinvested dividend compounding (DRIP), monthly passive income, and effective Yield on Cost.",
    heroLabel: "Projected Annual Dividends",
    gumroadUrl: "https://hagali.gumroad.com/l/dividend-stock-portfolio-tracker-2027",
    gumroadName: "Dividend & Stock Portfolio Income Tracker (5-Tab Excel)",
    gumroadPrice: "$19",
    inputs: [{"k": "start", "lbl": "Starting Portfolio Value", "pre": "$", "suf": "", "def": 50000, "min": 1000, "max": 1000000, "step": 2500}, {"k": "monthly", "lbl": "Monthly New Contribution", "pre": "$", "suf": "", "def": 1000, "min": 0, "max": 15000, "step": 100}, {"k": "yld", "lbl": "Portfolio Dividend Yield", "pre": "", "suf": "%", "def": 3.8, "min": 0.5, "max": 10, "step": 0.1}, {"k": "growth", "lbl": "Annual Price + Dividend Growth", "pre": "", "suf": "%", "def": 6.5, "min": 0, "max": 15, "step": 0.5}, {"k": "years", "lbl": "Compounding Horizon", "pre": "", "suf": " yrs", "def": 10, "min": 1, "max": 35, "step": 1}],
    compute(v) {
      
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
        
    }
  },
  "home-remodel-budget-calculator": {
    slug: "home-remodel-budget-calculator",
    title: "Home Renovation Budget & 15% Contingency Estimator",
    short: "Home Remodel",
    cat: "Home & Planning",
    eyebrow: "Construction Cost & Reserve Planning",
    desc: "Calculate total remodel funding needs across labor, materials, permits, contingency reserve, and installed cost per square foot.",
    heroLabel: "Total Funded Budget Needed",
    gumroadUrl: "https://hagali.gumroad.com/l/home-renovation-remodel-budget-tracker-2027",
    gumroadName: "Home Renovation & Remodel Budget Tracker (5-Tab Excel)",
    gumroadPrice: "$16",
    inputs: [{"k": "labor", "lbl": "Contractor & Trade Labor", "pre": "$", "suf": "", "def": 24000, "min": 1000, "max": 250000, "step": 1000}, {"k": "mat", "lbl": "Materials, Cabinets & Finishes", "pre": "$", "suf": "", "def": 18000, "min": 1000, "max": 200000, "step": 1000}, {"k": "permits", "lbl": "Permits, Design & Hauling", "pre": "$", "suf": "", "def": 3500, "min": 0, "max": 30000, "step": 250}, {"k": "cont", "lbl": "Contingency Reserve Buffer", "pre": "", "suf": "%", "def": 15, "min": 0, "max": 30, "step": 1}, {"k": "sqft", "lbl": "Remodeled Area", "pre": "", "suf": " sq ft", "def": 650, "min": 50, "max": 5000, "step": 25}],
    compute(v) {
      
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
        
    }
  }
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
      const txt = [tool.title, `${tool.heroLabel}: ${out.hero}`, ...out.rows.map(r => `${r[0]}: ${r[1]}`)].join('\n');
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

"""
Example Financial Analysis Scenarios
Demonstrates various use cases of the multi-agent financial analysis system
"""

from financial_agent import analyze_financial_data
from file_processor import FileProcessor
import os


# ============================================================================
# SCENARIO 1: Tech Startup Analysis
# ============================================================================

def scenario_tech_startup():
    """Analyze a growing tech startup with strong revenue but burn rate concerns"""

    financial_data = """
TECHVISION INNOVATIONS - FINANCIAL ANALYSIS REQUEST

Company Profile:
- Founded: 2020
- Headquarters: San Francisco, CA
- Industry: Artificial Intelligence & Machine Learning Solutions
- Stage: Series B (Post-Series A funding: $50M)
- Employees: 120

2024 FINANCIAL PERFORMANCE:
Revenue Metrics:
- Total ARR (Annual Recurring Revenue): $12M
- MRR (Monthly Recurring Revenue): $1M
- YoY Growth: 145%
- Customer Count: 85 enterprise clients
- Average Contract Value: $140K

Profitability:
- Gross Margin: 78%
- Operating Expenses: $8.5M (mainly R&D and sales)
- Net Burn Rate: -$2M/month
- Runway: 18 months at current burn

Balance Sheet (as of Dec 2024):
- Cash on Hand: $38M
- Accounts Receivable: $3.2M
- Equipment & IP: $2.1M
- Total Assets: $43.3M
- Accounts Payable: $800K
- Total Liabilities: $800K
- Stockholders Equity: $42.5M

Cash Flow (2024):
- Operating Cash Flow: -$24M (R&D and sales investment)
- Capital Expenditures: $1.5M
- Customer Acquisition Cost (CAC): $45K
- Payback Period: 8 months

Key Metrics:
- CAC Ratio (LTV/CAC): 4.2x (healthy)
- Churn Rate: 2% annually (excellent)
- Net Dollar Retention: 125% (strong expansion)
- Customer Satisfaction Score: 92/100

Market Context:
- TAM: $200B (generative AI market)
- Market Growth: 40% CAGR
- Competitive Landscape: Well-funded competitors (OpenAI, Anthropic, Cohere)
- Differentiation: Specialized vertical solutions, lower cost than OpenAI

Future Plans:
- Series C round planned: Q2 2025 ($30M target)
- Geographic expansion: EU, APAC markets
- Product expansion: 3 new product lines
    """

    print("\n" + "=" * 70)
    print("SCENARIO 1: TECH STARTUP ANALYSIS")
    print("=" * 70)
    print("Analyzing: TechVision Innovations (Series B AI Company)")
    print("Focus: Growth trajectory, burn rate, funding needs, market positioning")
    print("=" * 70 + "\n")

    analysis_result, report_path = analyze_financial_data(financial_data)
    return analysis_result, report_path


# ============================================================================
# SCENARIO 2: Established Manufacturing Company
# ============================================================================

def scenario_manufacturing_company():
    """Analyze an established manufacturing company facing market challenges"""

    financial_data = """
INDUSTRIAL SOLUTIONS CORP - FINANCIAL ANALYSIS REQUEST

Company Profile:
- Founded: 1985
- Headquarters: Ohio, USA
- Industry: Industrial Manufacturing & Automation
- Stage: Mature public company
- Employees: 2,500
- Stock: Listed on NYSE (symbol: INDU)

2024 FINANCIAL PERFORMANCE:
Income Statement:
- Total Revenue: $850M (↓3% YoY)
- Cost of Goods Sold: $425M (50% of revenue)
- Gross Profit: $425M
- Operating Expenses: $280M
  - R&D: $60M
  - SG&A: $180M
  - Depreciation: $40M
- Operating Income (EBIT): $145M (17% margin)
- Interest Expense: $25M
- Taxes: $30M
- Net Income: $90M (10.6% margin)

Balance Sheet:
Assets:
- Cash & Equivalents: $120M
- Accounts Receivable: $180M
- Inventory: $150M
- Current Assets: $450M
- Fixed Assets (Net): $600M
- Intangibles: $50M
- Total Assets: $1,100M

Liabilities & Equity:
- Current Liabilities: $250M
- Long-term Debt: $400M
- Total Liabilities: $650M
- Stockholders Equity: $450M

Cash Flow Statement (2024):
- Operating Cash Flow: $130M
- Capital Expenditures: $75M
- Free Cash Flow: $55M
- Dividends Paid: $40M
- Debt Repayment: $25M

Financial Ratios:
- Current Ratio: 1.8
- Quick Ratio: 1.2
- Debt-to-Equity: 0.89
- Return on Equity (ROE): 20%
- Return on Assets (ROA): 8.2%
- Asset Turnover: 0.77x
- Interest Coverage: 5.8x

Market & Industry:
- Industry Average Growth: 2%
- Margin Comparison: Market average 15%
- Competitive Position: #2 in market (market share 22%)
- Market Leader: Company X (35% market share)
- Commodity Price Pressure: Steel +12%, Energy +8% (2024)

Challenges:
- Declining domestic demand
- Chinese competition with lower costs
- Need for plant modernization
- Supply chain disruptions

Growth Initiatives:
- Automation solutions market expansion
- International market penetration (40% of revenue)
- Digital transformation and IoT integration
- Strategic acquisition pipeline: $100M budget

Dividend & Shareholder Returns:
- Dividend Yield: 3.2%
- Payout Ratio: 44%
- 10-year dividend CAGR: 4.5%
    """

    print("\n" + "=" * 70)
    print("SCENARIO 2: ESTABLISHED MANUFACTURING COMPANY")
    print("=" * 70)
    print("Analyzing: Industrial Solutions Corp (NYSE: INDU)")
    print("Focus: Profitability, debt management, competitive position, growth")
    print("=" * 70 + "\n")

    analysis_result, report_path = analyze_financial_data(financial_data)
    return analysis_result, report_path


# ============================================================================
# SCENARIO 3: eCommerce Platform
# ============================================================================

def scenario_ecommerce_platform():
    """Analyze a fast-growing eCommerce platform with scaling challenges"""

    financial_data = """
MARKETPLACE CONNECT - FINANCIAL ANALYSIS REQUEST

Company Profile:
- Founded: 2018
- Headquarters: Seattle, WA
- Industry: Digital Marketplace & eCommerce
- Stage: Post-IPO (went public 2023)
- Employees: 850
- Active Sellers: 45,000
- GMV (Gross Merchandise Value): $3.2B

2024 FINANCIAL PERFORMANCE:
Revenue & Growth:
- Marketplace Revenue: $280M (transaction fees: 15%)
- Advertising Revenue: $45M (high-margin)
- Service Revenue: $18M
- Total Revenue: $343M (↑67% YoY)
- Total GMV: $3.2B (↑85% YoY)

Profitability:
- Gross Profit: $188M (54.8% margin) [improved from 48% in 2023]
- Operating Expenses: $165M
  - Technology & Operations: $55M
  - Sales & Marketing: $65M
  - G&A: $45M
- EBITDA: $47M (13.7% margin)
- Net Income: $12M (3.5% margin)
- Adjusted EBITDA: $65M (18.9% margin)

Balance Sheet:
- Cash & Marketable Securities: $250M
- Accounts Receivable: $35M
- Inventory: $8M (minimal as marketplace model)
- Total Current Assets: $295M
- Total Assets: $450M
- Short-term Debt: $0
- Long-term Debt: $75M (convertible)
- Total Liabilities: $120M
- Stockholders Equity: $330M

Cash Flow:
- Operating Cash Flow: $85M
- CapEx: $35M (tech infrastructure)
- Free Cash Flow: $50M
- Stock buyback: $20M

Key Metrics:
- Customer Acquisition Cost (CAC): $45
- Customer Lifetime Value (LTV): $850
- Payback Period: 7 months
- Monthly Active Users (MAU): 8.5M
- GMV Growth: 85% YoY
- Customer Retention Rate: 78%

Market Opportunity:
- TAM: $1.7T (global eCommerce)
- Currently penetrating: $3.2B GMV (0.19% TAM)
- Growth Runway: Significant
- Competitive Landscape: Amazon (75% market), niche players

Risk Factors:
- Seller concentration: Top 5% of sellers = 35% of GMV
- Regulatory scrutiny on marketplace models
- Dependency on logistics partners
- Competition from established players
- International expansion risks

Growth Initiatives:
- International expansion: Asia-Pacific launch Q2 2025
- Seller financing program: Up to $100M
- Vertical integration: Logistics partnerships
- Emerging market focus: 3-5 year expansion plan
- Advertising platform enhancement: Goal $100M+ revenue by 2026

Shareholder Metrics:
- Stock Price (IPO): $18 → Current $42 (+133%)
- Market Cap: $18B
- P/E Ratio: 85x (growth premium)
- EV/EBITDA: 24x
    """

    print("\n" + "=" * 70)
    print("SCENARIO 3: eCOMMERCE PLATFORM ANALYSIS")
    print("=" * 70)
    print("Analyzing: Marketplace Connect (Rapid growth eCommerce)")
    print("Focus: Growth sustainability, profitability, market risks, expansion")
    print("=" * 70 + "\n")

    analysis_result, report_path = analyze_financial_data(financial_data)
    return analysis_result, report_path


# ============================================================================
# SCENARIO 4: Financial Services Company
# ============================================================================

def scenario_financial_services():
    """Analyze a financial services company with regulatory considerations"""

    financial_data = """
FINTECH INNOVATIONS BANK - FINANCIAL ANALYSIS REQUEST

Company Profile:
- Founded: 2015
- Headquarters: New York, NY
- Type: Digital Bank & Financial Services Platform
- Regulatory Status: Chartered Bank (FDIC insured)
- Employees: 600
- Customers: 2.3M accounts
- Assets Under Management: $45B

2024 FINANCIAL PERFORMANCE:
Revenue Streams:
- Interest Income: $245M
  - Loan Interest: $180M
  - Investment Income: $65M
- Fee Income: $85M
  - Transaction Fees: $35M
  - Advisory Fees: $28M
  - Account Fees: $22M
- Total Revenue: $330M (↑22% YoY)

Operating Metrics:
- Operating Expenses: $180M
  - Compensation: $85M
  - Technology: $45M
  - Compliance & Regulatory: $28M
  - Marketing: $22M
- EBITDA: $150M (45.5% margin)
- Provision for Credit Losses: $25M
- Net Income: $95M (28.8% margin)

Balance Sheet (Regulatory View):
Assets:
- Cash & Equivalents: $8B (regulatory requirement)
- Investment Securities: $18B
- Loans Outstanding: $35B
- Fixed Assets: $500M
- Total Assets: $62B

Liabilities:
- Customer Deposits: $48B (interest-bearing)
- Short-term Funding: $5B
- Long-term Debt: $3B
- Total Liabilities: $56B

Equity:
- Stockholders Equity: $6B
- Tier 1 Capital Ratio: 18.5% (regulatory minimum: 10.5%)

Risk Management:
- Loan Loss Reserve: $1.2B (3.4% of loans)
- Non-Performing Loans: 0.8% of total loans
- Loan-to-Value Ratio: 85%
- Credit Loss Coverage: 2.1x

Regulatory Metrics:
- Capital Adequacy Ratio: 22%
- Liquidity Coverage Ratio: 145%
- Net Stable Funding Ratio: 108%
- All regulatory metrics: Exceeding minimums

Key Performance Indicators:
- Return on Assets (ROA): 1.53%
- Return on Equity (ROE): 15.8%
- Net Interest Margin: 3.2%
- Efficiency Ratio: 54.5% (below industry avg 58%)
- Cost-to-Income Ratio: 54.5%

Growth Initiatives:
- Digital Banking Platform: 15M digital customers
- Lending Product Expansion: SME lending program
- International Operations: European license application pending
- Blockchain/Crypto: Pilot programs for digital assets

Market Opportunity:
- Digital banking penetration: 35% (growing 20% annually)
- SME lending market: $8T globally
- Wealth management market: $450T AUM globally
- Competitive position: Growing challenger bank

Risk Factors:
- Interest Rate Risk: Exposure to rate decreases
- Credit Risk: Economic downturn impact
- Regulatory Risk: Ongoing compliance requirements
- Cybersecurity Risk: Digital platform exposure
- Competition: From traditional banks and fintech

Strategic Priorities:
- Expand customer base to 5M by 2026
- Increase AUM to $100B
- Launch European operations
- Build wealth management capabilities
- Achieve 25%+ ROE
    """

    print("\n" + "=" * 70)
    print("SCENARIO 4: FINANCIAL SERVICES COMPANY")
    print("=" * 70)
    print("Analyzing: FinTech Innovations Bank")
    print("Focus: Regulatory compliance, risk management, growth, profitability")
    print("=" * 70 + "\n")

    analysis_result, report_path = analyze_financial_data(financial_data)
    return analysis_result, report_path


# ============================================================================
# Main Execution
# ============================================================================

def main():
    """Run example scenarios"""

    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║   MULTI-AGENT FINANCIAL ANALYSIS SYSTEM - EXAMPLE SCENARIOS               ║
║   Demonstrates the system analyzing different industry/company types      ║
╚════════════════════════════════════════════════════════════════════════════╝
    """)

    scenarios = [
        ("Tech Startup", scenario_tech_startup),
        ("Manufacturing Company", scenario_manufacturing_company),
        ("eCommerce Platform", scenario_ecommerce_platform),
        ("Financial Services", scenario_financial_services),
    ]

    print("\nAvailable Scenarios:")
    for i, (name, _) in enumerate(scenarios, 1):
        print(f"  {i}. {name}")
    print(f"  {len(scenarios) + 1}. Run all scenarios")
    print(f"  {len(scenarios) + 2}. Exit")

    choice = input("\nSelect scenario (enter number): ").strip()

    try:
        choice_num = int(choice)

        if 1 <= choice_num <= len(scenarios):
            name, scenario_func = scenarios[choice_num - 1]
            print(f"\nRunning: {name}")
            analysis, report = scenario_func()
            print(f"\nAnalysis complete. Report saved to: {report}")

        elif choice_num == len(scenarios) + 1:
            print("\nRunning all scenarios...")
            for name, scenario_func in scenarios:
                try:
                    print(f"\nStarting: {name}")
                    analysis, report = scenario_func()
                    print(f"Completed: {name}")
                except Exception as e:
                    print(f"Error in {name}: {str(e)}")

        elif choice_num == len(scenarios) + 2:
            print("Exiting...")

        else:
            print("Invalid selection")

    except ValueError:
        print("Please enter a valid number")


if __name__ == "__main__":
    main()

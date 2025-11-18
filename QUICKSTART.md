# Quick Start Guide - Multi-Agent Financial Analysis System

## 🚀 Get Started in 5 Minutes

### Step 1: Set Up Environment

```bash
# Navigate to project directory
cd "Langgraph Experiments"

# Install dependencies
pip install -r llmapplication_experiments/requirements.txt
```

### Step 2: Configure API Keys

Create `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

Get your API key from: https://platform.openai.com/api-keys

### Step 3: Run the Application

**Option A: Interactive Mode (Recommended for first-time users)**
```bash
python llmapplication_experiments/main_financial.py
```

**Option B: Quick Demo with Sample Data**
```bash
python llmapplication_experiments/main_financial.py --batch
```

## 📊 Example Workflow

### 1. Generate Sample Data
The application can automatically create sample financial files:
- `sample_financial_data.csv` - Monthly revenue metrics
- `financial_summary.xlsx` - Income statement, balance sheet, cash flow

### 2. Run Analysis
When prompted in interactive mode, select:
```
1) Analyze sample financial data
```

### 3. View Results
The system will:
- ✓ Process all files
- ✓ Run multi-agent analysis
- ✓ Generate `financial_report.pdf`

Open the PDF to see:
- Executive Summary
- Financial Data Analysis
- Risk Assessment
- Strategic Recommendations
- Key Metrics & Conclusions

## 📁 File Organization

```
Langgraph Experiments/
├── llmapplication_experiments/
│   ├── financial_agent.py          (Core agents)
│   ├── file_processor.py           (File handling)
│   ├── main_financial.py           (Main app)
│   ├── requirements.txt            (Dependencies)
│   ├── FINANCIAL_SYSTEM_README.md  (Full documentation)
│   ├── QUICKSTART.md              (This file)
│   └── financial_report.pdf       (Generated report)
├── .env                           (Your API keys)
└── main.py
```

## 🎯 Common Use Cases

### Use Case 1: Analyze Your Own Financial Data

1. Prepare data in any supported format:
   - CSV files with financial metrics
   - Excel spreadsheet with statements
   - PDF reports
   - Word documents

2. Run interactive mode:
```bash
python llmapplication_experiments/main_financial.py
```

3. Select option 2: "Analyze your own financial files"

4. Provide file paths when prompted

### Use Case 2: Custom Financial Description

1. Run interactive mode:
```bash
python llmapplication_experiments/main_financial.py
```

2. Select option 3: "Analyze custom financial description"

3. Type or paste your financial information:
```
Company: MyCompany Inc
Revenue 2024: $100M
Expenses: $70M
Assets: $500M
Debt: $200M
...
END
```

### Use Case 3: Programmatic Usage

```python
from llmapplication_experiments.financial_agent import analyze_financial_data

financial_info = """
Company: TechCorp
Revenue: $500M
Net Income: $75M
Total Assets: $1.2B
"""

analysis, report_path = analyze_financial_data(financial_info)
print(f"Report saved to: {report_path}")
```

## 🔍 Agent Roles

### 🔢 Data Analyst
- Processes CSV, Excel, PDF, DOCX files
- Extracts financial metrics
- Identifies trends and patterns
- Calculates ratios and growth rates

### ⚠️ Risk Analyst
- Evaluates credit risk
- Assesses liquidity positions
- Identifies operational risks
- Provides risk mitigation strategies

### 📈 Strategy Agent
- Analyzes market positioning
- Identifies growth opportunities
- Makes investment recommendations
- Evaluates strategic initiatives

## 🆘 Troubleshooting

### "No module named 'openai'"
```bash
pip install openai
```

### "API Key not found"
- Create `.env` file in project root
- Add: `OPENAI_API_KEY=your_key_here`
- Verify key is valid at: https://platform.openai.com/api-keys

### "PDF generation failed"
```bash
pip install --upgrade reportlab
```

### "Unable to process file"
- Check file format is supported (.csv, .xlsx, .pdf, .docx, .json, .txt)
- Verify file path is correct
- Ensure file is not corrupted

## 📚 Supported Financial Metrics

The system understands and analyzes:

**Income Statement:**
- Revenue, Cost of Revenue, Gross Profit
- Operating Expenses, Net Income
- EBITDA, Operating Margin

**Balance Sheet:**
- Cash, Accounts Receivable, Inventory
- Current Assets, Fixed Assets
- Liabilities, Equity

**Cash Flow:**
- Operating Cash Flow
- Investing Cash Flow
- Free Cash Flow

**Financial Ratios:**
- Current Ratio, Quick Ratio
- Debt-to-Equity, ROE, ROA
- Profit Margins, Growth Rates

## 💡 Tips for Best Results

1. **Provide Context**: Include industry, company size, and business model
2. **Use Specific Numbers**: Actual figures are better than estimates
3. **Include Time Periods**: Specify years or quarters for data
4. **Multiple Perspectives**: Use all three agents by running team analysis
5. **Consistent Formats**: Use same currency and units throughout

## 📊 Sample Financial Data Format

```
COMPANY FINANCIAL SUMMARY

Company Name: TechVenture Inc.
Industry: Software & Cloud Services
Fiscal Year: 2024

REVENUE & PROFITABILITY
- Revenue: $500M (↑11% YoY)
- Gross Profit: $220M (44% margin)
- Operating Income: $100M
- Net Income: $75M
- EBITDA: $120M

BALANCE SHEET
- Total Assets: $1,200M
  - Cash: $150M
  - AR: $120M
- Total Liabilities: $600M
- Equity: $600M

CASH FLOW
- Operating CF: $110M
- CapEx: $80M
- Free CF: $30M

KEY RATIOS
- Current Ratio: 1.8
- Debt/Equity: 1.0
- ROE: 15%
- Profit Margin: 15%
```

## 🎓 Learning Resources

- **Agno Framework**: https://github.com/agno-agi/agno
- **Financial Metrics Guide**: Understanding key financial indicators
- **Multi-Agent AI**: How teams of agents can solve complex problems
- **Document Processing**: Extracting information from multiple formats

## ✅ Verification Checklist

Before running analysis, ensure:
- [ ] Python 3.12+ installed
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] `.env` file created with API key
- [ ] API key is valid and has quota
- [ ] Financial data is in supported format
- [ ] File paths are correct and accessible

## 📞 Next Steps

1. **Install**: Follow Step 1-2 above
2. **Test**: Run with sample data
3. **Customize**: Adapt to your financial data
4. **Integrate**: Use in your applications
5. **Extend**: Add custom agents or tools

## 🎉 You're Ready!

Your multi-agent financial analysis system is now set up. Run:
```bash
python llmapplication_experiments/main_financial.py
```

Select option 1 to see it in action with sample data!

---

**Need help?** Check `FINANCIAL_SYSTEM_README.md` for comprehensive documentation.

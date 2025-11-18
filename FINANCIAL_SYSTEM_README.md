# Multi-Agent Financial Analysis System

A sophisticated financial analysis platform built with the **Agno Framework** that leverages multiple specialized AI agents to analyze financial data from various formats and produce comprehensive PDF reports with strategic recommendations.

## 🎯 System Overview

This system implements a **three-agent architecture** for financial analysis:

### 1. **Data Analyst Agent**
- **Role**: Financial Data Analysis Expert
- **Responsibilities**:
  - Process financial data from CSV, Excel, PDF, and DOCX formats
  - Extract key financial metrics (revenue, expenses, assets, liabilities)
  - Identify data quality issues and anomalies
  - Calculate important financial ratios and trends
  - Prepare structured data insights for other agents
  
### 2. **Risk Analyst Agent**
- **Role**: Financial Risk Assessment Expert
- **Responsibilities**:
  - Evaluate credit risk based on financial health metrics
  - Assess market risk and volatility exposure
  - Evaluate liquidity risk and working capital adequacy
  - Identify operational and compliance risks
  - Quantify risk exposures with numerical metrics
  - Recommend risk mitigation strategies

### 3. **Strategy Agent**
- **Role**: Financial Strategy & Market Insights Expert
- **Responsibilities**:
  - Analyze competitive positioning and market trends
  - Identify growth opportunities and expansion strategies
  - Provide investment and capital allocation recommendations
  - Assess strategic financial performance
  - Recommend optimization strategies
  - Evaluate M&A or partnership opportunities

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│           Financial Data (Multi-Format)                  │
│    CSV | Excel | PDF | DOCX | JSON | TXT               │
└────────────────┬────────────────────────────────────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ File Processor     │
        │ (Format Handler)   │
        └────────────────────┘
                 │
                 ▼
    ┌────────────────────────────────┐
    │   Financial Analysis Team      │
    │   (Agno Multi-Agent System)    │
    ├────────────────────────────────┤
    │ 1. Data Analyst Agent          │
    │ 2. Risk Analyst Agent          │
    │ 3. Strategy Agent              │
    │ Team Coordinator               │
    └────────────────────────────────┘
                 │
    ┌────────────┴─────────────────────┐
    │     Analysis & Insights          │
    │  - Financial Summary             │
    │  - Risk Assessment               │
    │  - Strategic Recommendations     │
    │  - Key Performance Indicators    │
    └────────────────────────────────────┘
                 │
                 ▼
         ┌──────────────────┐
         │  PDF Report      │
         │  Generation      │
         │  (ReportLab)     │
         └──────────────────┘
                 │
                 ▼
         ┌──────────────────┐
         │  Final PDF       │
         │  Financial       │
         │  Report          │
         └──────────────────┘
```

## 📦 Project Structure

```
llmapplication_experiments/
├── financial_agent.py          # Core multi-agent system & agents
├── file_processor.py           # Multi-format file processing
├── main_financial.py           # Main application entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.12+
- OpenAI API Key (for GPT-4 models)
- Google API Key (optional, for Gemini support)

### Installation Steps

1. **Clone or navigate to project directory**
```bash
cd "Langgraph Experiments"
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install agno>=2.2.13
pip install pandas openpyxl
pip install PyPDF2 python-docx
pip install reportlab
pip install python-dotenv
```

3. **Set up environment variables**

Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
```

## 💻 Usage

### Option 1: Interactive Mode

```bash
python llmapplication_experiments/main_financial.py
```

Follow the interactive menu:
- **Option 1**: Analyze sample financial data (automatically creates sample CSV and Excel files)
- **Option 2**: Analyze your own financial files
- **Option 3**: Provide custom financial description
- **Option 4**: Exit

### Option 2: Batch Mode (Programmatic)

```bash
# With sample data
python llmapplication_experiments/main_financial.py --batch

# With custom data file
python llmapplication_experiments/main_financial.py --batch path/to/financial_data.txt
```

### Option 3: Direct Python Import

```python
from llmapplication_experiments.financial_agent import analyze_financial_data

financial_data = """
Company: TechCorp Inc.
Revenue 2024: $500M
Net Income: $75M
Total Assets: $1.2B
...
"""

analysis_result, report_path = analyze_financial_data(financial_data)
print(f"Report saved to: {report_path}")
```

## 📊 Supported Data Formats

The system can process financial data from:

| Format | Extension | Use Case |
|--------|-----------|----------|
| CSV | .csv | Tabular data, time-series metrics |
| Excel | .xlsx, .xls | Multi-sheet financial statements |
| PDF | .pdf | Quarterly/annual reports |
| DOCX | .docx | Financial narratives and analysis |
| JSON | .json | Structured financial data |
| TXT | .txt | Raw financial descriptions |

## 🔄 Agent Workflow

1. **Data Collection & Processing**
   - File processor handles multiple input formats
   - Data is normalized and structured

2. **Data Analysis Phase**
   - Data Analyst Agent processes all financial data
   - Extracts metrics, identifies trends
   - Provides data summary to other agents

3. **Risk Assessment Phase**
   - Risk Analyst Agent reviews data from Data Analyst
   - Evaluates multiple dimensions of financial risk
   - Calculates risk metrics and exposure levels

4. **Strategic Analysis Phase**
   - Strategy Agent incorporates insights from both agents
   - Provides market context and competitive analysis
   - Generates strategic recommendations

5. **Synthesis & Report Generation**
   - Team Coordinator consolidates all insights
   - Structures findings into coherent report
   - PDF report is generated with professional formatting

## 📋 Report Contents

The generated PDF financial report includes:

1. **Executive Summary**
   - High-level overview of financial position
   - Key findings from all three agents

2. **Financial Data Overview**
   - Summary of processed data
   - Key financial metrics
   - Historical trends and changes

3. **Risk Assessment**
   - Credit risk evaluation
   - Market risk analysis
   - Liquidity risk assessment
   - Operational risk evaluation
   - Risk mitigation recommendations

4. **Strategic Recommendations**
   - Growth opportunities
   - Cost optimization strategies
   - Market positioning recommendations
   - Investment recommendations
   - M&A or partnership opportunities

5. **Key Performance Indicators (KPIs)**
   - Financial ratios and metrics
   - Trend analysis
   - Comparative benchmarks

6. **Conclusions & Next Steps**
   - Summary of findings
   - Priority action items
   - Monitoring requirements
   - Follow-up analysis needs

## 🔧 Customization

### Adding Custom Tools to Agents

```python
from agno.tools.duckduckgo import DuckDuckGoTools

data_analyst = create_data_analyst_agent()
data_analyst.tools = [DuckDuckGoTools()]
```

### Modifying Agent Instructions

Edit the `instructions` parameter in agent creation functions:

```python
def create_data_analyst_agent():
    return Agent(
        id="data-analyst",
        instructions="""
Your custom instructions here...
        """,
        ...
    )
```

### Changing the LLM Model

```python
model=OpenAIChat(id="gpt-4-turbo")  # or any other model
```

## 📈 Example Financial Data Format

```
Company: TechVenture Solutions Inc.
Industry: FinTech & Cloud Services

FINANCIAL PERFORMANCE (2024):
- Total Revenue: $500 Million (↑11% YoY)
- Net Income: $90 Million
- EBITDA: $120 Million

BALANCE SHEET:
- Total Assets: $1,200 Million
- Total Liabilities: $600 Million
- Stockholders' Equity: $600 Million

KEY RATIOS:
- Current Ratio: 1.8
- Debt-to-Equity: 1.0
- ROE: 15%
- Net Profit Margin: 18%
```

## 🛠️ Troubleshooting

### Missing Dependencies
```bash
pip install -r requirements.txt
```

### PDF Generation Issues
```bash
pip install --upgrade reportlab
```

### File Processing Errors
Ensure files exist and are in supported formats:
```bash
python -c "from file_processor import FileProcessor; print(FileProcessor.SUPPORTED_FORMATS)"
```

### API Key Issues
- Verify `.env` file is in the correct directory
- Ensure API keys have sufficient permissions
- Check API quota limits

## 🎓 Educational Value

This project demonstrates:

- **Multi-agent architecture** design patterns
- **Tool integration** and specialized capabilities
- **Information synthesis** across multiple perspectives
- **Financial domain knowledge** application
- **Document processing** from multiple formats
- **Report generation** and formatting
- **Collaborative AI** problem-solving

## 📚 Files Reference

### `financial_agent.py`
Core implementation of the three agents and team coordination:
- `create_data_analyst_agent()` - Data processing specialist
- `create_risk_analyst_agent()` - Risk assessment specialist
- `create_strategy_agent()` - Strategy specialist
- `create_financial_analysis_team()` - Team coordinator
- `generate_pdf_report()` - PDF report generation
- `analyze_financial_data()` - Main analysis function

### `file_processor.py`
Multi-format file processing utilities:
- `FileProcessor.process_csv()` - CSV handling
- `FileProcessor.process_excel()` - Excel handling
- `FileProcessor.process_pdf()` - PDF text extraction
- `FileProcessor.process_docx()` - DOCX text extraction
- `FileProcessor.process_multiple_files()` - Batch processing

### `main_financial.py`
Application entry point with user interface:
- `create_sample_financial_files()` - Sample data generation
- `process_financial_files()` - File processing workflow
- `run_interactive_analysis()` - Interactive CLI
- `run_batch_analysis()` - Batch processing mode

## 🔐 Security Considerations

- Store API keys in `.env` files (not in code)
- Don't commit `.env` to version control
- Add `.env` to `.gitignore`
- Validate file inputs before processing
- Consider file size limits for large documents

## 📞 Support & Resources

- **Agno Framework**: https://github.com/agno-agi/agno
- **OpenAI API**: https://platform.openai.com/docs
- **Python Documentation**: https://docs.python.org/3/
- **Pandas Documentation**: https://pandas.pydata.org/docs/

## 📝 License

This project is provided as an educational example. Modify and extend as needed for your use case.

## 🎯 Future Enhancements

- [ ] Integration with real-time market data APIs
- [ ] Support for more file formats (TSV, parquet, etc.)
- [ ] Web interface for report generation
- [ ] Interactive dashboard for financial metrics
- [ ] Email integration for automated reporting
- [ ] Database persistence for historical analysis
- [ ] Custom financial models and calculations
- [ ] Multi-language support
- [ ] Sentiment analysis on financial news
- [ ] Predictive modeling and forecasting

---

**Built with Agno Framework** | Multi-Agent AI for Financial Analysis

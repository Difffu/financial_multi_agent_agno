# System Architecture & Components Diagram

## 🏗️ Overall System Architecture

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                      MULTI-AGENT FINANCIAL ANALYSIS SYSTEM               ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

                            ┌─────────────────────┐
                            │  INPUT DATA FILES   │
                            ├─────────────────────┤
                            │ CSV, Excel, PDF     │
                            │ DOCX, JSON, TXT     │
                            └──────────┬──────────┘
                                       │
                                       ▼
                    ┌──────────────────────────────────┐
                    │    FILE PROCESSOR MODULE         │
                    ├──────────────────────────────────┤
                    │ • Parse CSV files                │
                    │ • Extract from Excel sheets      │
                    │ • Extract text from PDFs         │
                    │ • Process DOCX documents         │
                    │ • Parse JSON structures          │
                    │ • Handle text files              │
                    └──────────┬───────────────────────┘
                               │
                    ┌──────────▼───────────────────────┐
                    │  NORMALIZED DATA STRUCTURE       │
                    │ {format, data, metadata}         │
                    └──────────┬───────────────────────┘
                               │
        ┌──────────────────────┴──────────────────────┐
        │                                             │
        ▼                                             ▼
    ┌─────────────────────┐              ┌─────────────────────┐
    │ DATA VALIDATION     │              │ CONSOLIDATION       │
    │ • Format check      │              │ • Merge datasets    │
    │ • Quality check     │              │ • Create summaries  │
    └──────────┬──────────┘              └──────────┬──────────┘
               │                                    │
               └────────────┬─────────────────────┘
                            │
                            ▼
        ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
        ┃     AGNO MULTI-AGENT FINANCIAL TEAM             ┃
        ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌─────────────────┐ ┌────────────────┐ ┌──────────────────┐
│  DATA ANALYST   │ │ RISK ANALYST   │ │ STRATEGY AGENT   │
│     AGENT       │ │     AGENT      │ │      AGENT       │
├─────────────────┤ ├────────────────┤ ├──────────────────┤
│ GPT-4o-mini     │ │ GPT-4o-mini    │ │ GPT-4o-mini      │
├─────────────────┤ ├────────────────┤ ├──────────────────┤
│ Specializes in: │ │ Specializes in:│ │ Specializes in:  │
│ • Data parsing  │ │ • Risk eval    │ │ • Market analysis│
│ • Metrics calc  │ │ • Risk scoring │ │ • Growth opptys  │
│ • Trend analysis│ │ • Mitigation   │ │ • Recommendations│
│ • Data quality  │ │ • Monitoring   │ │ • Optimization   │
│ • Data summaries│ │ • Thresholds   │ │ • Strategic plans│
└────────┬────────┘ └────────┬───────┘ └────────┬─────────┘
         │                   │                  │
         └───────────────────┼──────────────────┘
                             │
                    ┌────────▼──────────┐
                    │  TEAM COORDINATOR │
                    │  (GPT-4o)         │
                    ├───────────────────┤
                    │ • Orchestrates    │
                    │ • Synthesizes     │
                    │ • Validates       │
                    │ • Consolidates    │
                    └────────┬──────────┘
                             │
                    ┌────────▼──────────┐
                    │  CONSOLIDATED     │
                    │  INSIGHTS         │
                    │ • Analysis        │
                    │ • Findings        │
                    │ • Recommendations │
                    │ • KPIs            │
                    └────────┬──────────┘
                             │
                    ┌────────▼──────────────┐
                    │ PDF REPORT GENERATOR  │
                    │ (ReportLab)           │
                    ├───────────────────────┤
                    │ • Professional layout │
                    │ • Styled sections     │
                    │ • Tables & charts     │
                    │ • Executive summaries │
                    └────────┬──────────────┘
                             │
                    ┌────────▼──────────┐
                    │  FINAL PDF REPORT │
                    └───────────────────┘
```

## 🔄 Data Flow Diagram

```
START
  │
  ▼
INPUT SELECTION
├─ Sample data (auto-generated)
├─ Own files (CSV, Excel, PDF, DOCX, JSON, TXT)
└─ Custom description

  │
  ▼
FILE PROCESSING (if files selected)
  │
  ├─ Detect file format
  ├─ Extract content
  ├─ Parse data structures
  ├─ Handle errors
  └─ Consolidate data

  │
  ▼
PREPARE ANALYSIS PROMPT
  │
  └─ Create structured request for agents

  │
  ▼
INITIATE MULTI-AGENT ANALYSIS
  │
  ├─ DATA ANALYST PHASE
  │  ├─ Request: Analyze the financial data
  │  ├─ Process: Extract metrics, identify patterns
  │  └─ Output: Data summary, metrics, trends
  │
  ├─ RISK ANALYST PHASE
  │  ├─ Input: Data summary from Data Analyst
  │  ├─ Process: Evaluate risks, score exposures
  │  └─ Output: Risk assessment, recommendations
  │
  ├─ STRATEGY AGENT PHASE
  │  ├─ Input: Insights from both analysts
  │  ├─ Process: Market analysis, strategy development
  │  └─ Output: Strategic recommendations
  │
  └─ SYNTHESIS PHASE
     ├─ Coordinator: Consolidate all insights
     └─ Structure: Create report outline

  │
  ▼
GENERATE PDF REPORT
  │
  ├─ Title and metadata
  ├─ Executive summary
  ├─ Financial data overview
  ├─ Risk assessment
  ├─ Strategic recommendations
  ├─ KPIs and metrics
  └─ Conclusions

  │
  ▼
OUTPUT
  │
  ├─ PDF file: financial_report.pdf
  ├─ Console output: Analysis summary
  └─ Success message: Report location

  │
  ▼
END
```

## 🔗 Agent Interaction Diagram

```
                        ┌─────────────────┐
                        │  USER REQUEST   │
                        └────────┬────────┘
                                 │
                        ┌────────▼────────┐
                        │TEAM COORDINATOR │
                        └────────┬────────┘
                                 │
                ┌────────────────┼────────────────┐
                │                │                │
                ▼                ▼                ▼
        ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
        │ DATA ANALYST │ │ RISK ANALYST │ │STRATEGY TEAM │
        └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
               │                │                │
               │ PROVIDES       │ PROVIDES       │ PROVIDES
               │ • Metrics      │ • Risk scores  │ • Strategies
               │ • Trends       │ • Exposures    │ • Opportunities
               │ • Data summary │ • Mitigations  │ • Recommendations
               │                │                │
               └────────────────┼────────────────┘
                                │
                        ┌────────▼────────┐
                        │  CONSOLIDATE    │
                        │  ALL INSIGHTS   │
                        └────────┬────────┘
                                 │
                        ┌────────▼─────────┐
                        │FINAL REPORT      │
                        │GENERATION        │
                        └──────────────────┘
```

## 📊 Component Dependencies

```
┌─────────────────────────────────────────────────────────────┐
│                    CORE DEPENDENCIES                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  AGNO FRAMEWORK                                            │
│  ├── Agent (Core agent class)                              │
│  ├── Team (Multi-agent coordination)                       │
│  └── Models                                                │
│      ├── OpenAIChat (GPT-4, GPT-4o)                        │
│      └── Gemini (Google models)                            │
│                                                             │
│  PYTHON ECOSYSTEM                                          │
│  ├── pandas (Data processing)                              │
│  ├── openpyxl (Excel handling)                             │
│  ├── PyPDF2 (PDF extraction)                               │
│  ├── python-docx (DOCX processing)                         │
│  └── reportlab (PDF generation)                            │
│                                                             │
│  UTILITIES                                                 │
│  ├── python-dotenv (Environment variables)                 │
│  ├── os, pathlib (File operations)                         │
│  └── json (Data serialization)                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## 🗂️ Module Structure

```
financial_agent.py
├── DataProcessingTools
│   ├── parse_csv_data()
│   ├── parse_excel_data()
│   ├── parse_pdf_data()
│   ├── parse_docx_data()
│   └── create_financial_insights()
├── Agent Creation
│   ├── create_data_analyst_agent()
│   ├── create_risk_analyst_agent()
│   └── create_strategy_agent()
├── Team Creation
│   └── create_financial_analysis_team()
├── Report Generation
│   └── generate_pdf_report()
└── Main Analysis
    └── analyze_financial_data()

file_processor.py
├── FileProcessor
│   ├── is_supported()
│   ├── process_csv()
│   ├── process_excel()
│   ├── process_pdf()
│   ├── process_docx()
│   ├── process_json()
│   ├── process_txt()
│   ├── process_file()
│   └── process_multiple_files()

main_financial.py
├── create_sample_financial_files()
├── process_financial_files()
├── run_interactive_analysis()
├── run_batch_analysis()
└── main()

examples.py
├── scenario_tech_startup()
├── scenario_manufacturing_company()
├── scenario_ecommerce_platform()
├── scenario_financial_services()
└── main()
```

## 🔀 Data Transformation Pipeline

```
RAW INPUT
    │
    ├─ CSV File ─────────────────┐
    │                            │
    ├─ Excel Sheet ──────────────┤
    │                            ▼
    ├─ PDF Document ────────► FORMAT PARSER
    │                            ▲
    ├─ DOCX Document ──────────┤
    │                            │
    ├─ JSON Data ──────────────┐
    │                           │
    └─ Text Description ───────┘
                │
                ▼
        NORMALIZED DATA
        {
          format: str,
          file: str,
          data: dict/str,
          metadata: dict
        }
                │
                ▼
        DATA CONSOLIDATION
        │
        ├─ Merge datasets
        ├─ Create summaries
        ├─ Identify patterns
        └─ Extract metrics
                │
                ▼
        ANALYSIS REQUEST
        │
        └─ Formatted prompt for agents
                │
                ▼
        AGENT ANALYSIS
        │
        ├─ Data Analysis
        ├─ Risk Assessment
        └─ Strategic Planning
                │
                ▼
        CONSOLIDATED INSIGHTS
        │
        ├─ Executive Summary
        ├─ Findings
        ├─ Recommendations
        └─ Metrics
                │
                ▼
        PDF REPORT
        │
        └─ financial_report.pdf
```

## 💾 File I/O Operations

```
INPUT FILES
    │
    ├─ .csv ──────► pandas.read_csv()
    │               │
    │               └─ DataFrame
    │
    ├─ .xlsx/.xls ─► pd.ExcelFile()
    │               │
    │               └─ DataFrame (per sheet)
    │
    ├─ .pdf ──────► PyPDF2.PdfReader()
    │               │
    │               └─ Extracted text
    │
    ├─ .docx ─────► python-docx Document()
    │               │
    │               └─ Extracted text + tables
    │
    ├─ .json ─────► json.load()
    │               │
    │               └─ Python dict
    │
    └─ .txt ──────► open().read()
                    │
                    └─ Raw text

OUTPUT FILES
    │
    └─ .pdf ──────► reportlab SimpleDocTemplate()
                    │
                    ├─ Title & Metadata
                    ├─ Analysis Content
                    ├─ Styled Sections
                    └─ Professional Formatting
```

## 🔐 Security & Validation Layer

```
INPUT VALIDATION
    │
    ├─ API Key Check
    │   └─ Load from .env
    │
    ├─ File Validation
    │   ├─ Path security
    │   ├─ File size limits
    │   ├─ Format verification
    │   └─ Existence check
    │
    ├─ Data Validation
    │   ├─ Format compliance
    │   ├─ Size limits
    │   └─ Content sanitization
    │
    └─ Environment Check
        ├─ Python version
        ├─ Dependencies
        └─ API availability
```

## 📈 Processing Performance

```
EXPECTED TIMELINES

File Processing Phase:
├─ CSV processing: <1 sec
├─ Excel processing: 1-2 sec
├─ PDF extraction: 2-5 sec
├─ DOCX processing: 1-2 sec
└─ Total: <10 seconds

Agent Analysis Phase:
├─ Data Analyst: 30-60 sec
├─ Risk Analyst: 30-60 sec
├─ Strategy Agent: 30-60 sec
├─ Team Coordination: 30-60 sec
└─ Total: 2-4 minutes

Report Generation:
└─ PDF creation: 30-60 sec

TOTAL ANALYSIS TIME: 3-5 minutes per request
```

---

This architecture provides:
- **Modularity**: Each component has clear responsibilities
- **Scalability**: Easy to add new agents or tools
- **Maintainability**: Well-structured code paths
- **Extensibility**: Simple to customize behavior
- **Robustness**: Error handling at each stage

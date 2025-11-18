"""
Multi-Agent Financial Analysis System
Main Application Entry Point

This application demonstrates a three-agent financial analysis system using the Agno framework.
The agents collaborate to analyze financial data from multiple formats and produce a comprehensive
PDF report with insights on data analysis, risk assessment, and strategic recommendations.
"""

import os
import sys
from pathlib import Path
from typing import List, Optional
from datetime import datetime

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from financial_agent import analyze_financial_data, create_financial_analysis_team
from fin_agent.file_processor import FileProcessor


def create_sample_financial_files():
    """Create sample financial data files for testing"""
    import pandas as pd

    # Create sample CSV file
    csv_data = {
        "Month": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
            "Jul",
            "Aug",
            "Sep",
            "Oct",
            "Nov",
            "Dec",
        ],
        "Revenue": [
            40,
            42,
            41,
            43,
            45,
            47,
            50,
            52,
            51,
            54,
            56,
            58,
        ],
        "Expenses": [30, 31, 30, 32, 34, 35, 37, 38, 38, 40, 41, 42],
        "Net_Income": [10, 11, 11, 11, 11, 12, 13, 14, 13, 14, 15, 16],
    }

    df = pd.DataFrame(csv_data)
    csv_path = "sample_financial_data.csv"
    df.to_csv(csv_path, index=False)
    print(f"✓ Created sample CSV: {csv_path}")

    # Create sample Excel file
    excel_path = "financial_summary.xlsx"
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        # Income Statement
        income_data = {
            "Item": [
                "Revenue",
                "Cost of Revenue",
                "Gross Profit",
                "Operating Expenses",
                "Net Income",
            ],
            "2023": [450, 270, 180, 120, 60],
            "2024": [500, 280, 220, 130, 90],
        }
        df_income = pd.DataFrame(income_data)
        df_income.to_excel(writer, sheet_name="Income Statement", index=False)

        # Balance Sheet
        balance_data = {
            "Item": [
                "Cash",
                "Accounts Receivable",
                "Inventory",
                "Total Assets",
                "Accounts Payable",
                "Long-term Debt",
                "Total Liabilities",
                "Stockholders Equity",
            ],
            "2024": [150, 120, 80, 1200, 100, 500, 600, 600],
        }
        df_balance = pd.DataFrame(balance_data)
        df_balance.to_excel(writer, sheet_name="Balance Sheet", index=False)

        # Cash Flow
        cashflow_data = {
            "Item": [
                "Operating Cash Flow",
                "Investing Cash Flow",
                "Financing Cash Flow",
                "Net Change in Cash",
            ],
            "Q1": [50, -20, -10, 20],
            "Q2": [55, -25, -15, 15],
            "Q3": [60, -30, -20, 10],
            "Q4": [65, -35, -25, 5],
        }
        df_cashflow = pd.DataFrame(cashflow_data)
        df_cashflow.to_excel(writer, sheet_name="Cash Flow", index=False)

    print(f"✓ Created sample Excel: {excel_path}")

    return csv_path, excel_path


def process_financial_files(file_paths: List[str]) -> str:
    """Process multiple financial files and create consolidated data summary"""
    print("\n" + "=" * 60)
    print("PROCESSING FINANCIAL DATA FILES")
    print("=" * 60 + "\n")

    results = FileProcessor.process_multiple_files(file_paths)

    print(f"Total files: {results['total_files']}")
    print(f"Successfully processed: {len(results['processed_files'])}")
    print(f"Failed: {len(results['failed_files'])}")

    if results["failed_files"]:
        print("\nFailed files:")
        for failed in results["failed_files"]:
            print(f"  - {failed.get('file', 'Unknown')}: {failed.get('error', 'Unknown error')}")

    print("\n" + "-" * 60)
    print("Data Processing Summary:")
    print("-" * 60)

    for processed in results["processed_files"]:
        file_format = processed.get("format")
        file_name = processed.get("file")
        print(f"\n{file_format} File: {file_name}")

        if file_format == "CSV":
            shape = processed.get("shape")
            print(f"  Shape: {shape}")
            print(f"  Columns: {processed.get('columns')}")

        elif file_format == "Excel":
            print(f"  Sheets: {processed.get('sheets')}")
            for sheet, data in processed.get("sheets_data", {}).items():
                print(f"    - {sheet}: {data.get('shape')}")

        elif file_format in ["PDF", "DOCX"]:
            print(f"  Content extracted successfully")

    return results["consolidated_data"]


def run_interactive_analysis():
    """Run interactive financial analysis"""
    print("\n" + "=" * 70)
    print("MULTI-AGENT FINANCIAL ANALYSIS SYSTEM")
    print("=" * 70)
    print("\nWelcome to the Agno Multi-Agent Financial Analysis System!")
    print("This system uses three specialized agents to analyze financial data:\n")
    print("  1. DATA ANALYST AGENT - Processes multi-format financial data")
    print("  2. RISK ANALYST AGENT - Evaluates financial risks")
    print("  3. STRATEGY AGENT - Provides strategic recommendations\n")

    menu = """
Options:
  1) Analyze sample financial data (creates sample files)
  2) Analyze your own financial files
  3) Analyze custom financial description
  4) Exit

Select option (1-4): """

    while True:
        choice = input(menu).strip()

        if choice == "1":
            print("\nCreating sample financial files...")
            csv_file, excel_file = create_sample_financial_files()

            financial_data = f"""
Financial Analysis Request:

Files processed:
- {csv_file}: Monthly revenue, expenses, and net income data for 2024
- {excel_file}: Complete income statement, balance sheet, and cash flow statement

Sample Financial Metrics from Files:
- Average Monthly Revenue: $48M (from CSV data)
- Total 2024 Revenue: $500M (from Excel)
- Gross Profit Margin: 44% (from Income Statement)
- Current Ratio: 2.0 (from Balance Sheet)
- Operating Cash Flow: $230M (from Cash Flow)
- Debt-to-Equity Ratio: 1.0 (from Balance Sheet)

Company Profile:
- Industry: Software & Cloud Services
- Market Position: Mid-tier SaaS provider
- Growth Rate: 11% YoY revenue growth
"""

            analysis_result, report_path = analyze_financial_data(financial_data)

        elif choice == "2":
            file_input = input("\nEnter file paths (comma-separated): ").strip()
            file_paths = [f.strip() for f in file_input.split(",")]

            valid_files = [f for f in file_paths if os.path.exists(f)]

            if not valid_files:
                print("No valid files found.")
                continue

            consolidated_data = process_financial_files(valid_files)

            financial_data = f"""
Financial Analysis Request:

Processed Files:
{consolidated_data[:2000]}

Please analyze this financial data comprehensively.
"""

            analysis_result, report_path = analyze_financial_data(financial_data)

        elif choice == "3":
            print("\nEnter your financial description (type 'END' on a new line when done):")
            lines = []
            while True:
                line = input()
                if line.strip().upper() == "END":
                    break
                lines.append(line)

            financial_data = "\n".join(lines)

            if financial_data.strip():
                analysis_result, report_path = analyze_financial_data(financial_data)
            else:
                print("No financial data provided.")

        elif choice == "4":
            print("Thank you for using the Financial Analysis System. Goodbye!")
            break

        else:
            print("Invalid option. Please select 1-4.")

        again = input("\nAnalyze another case? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using the Financial Analysis System. Goodbye!")
            break


def run_batch_analysis(financial_data_path: Optional[str] = None):
    """Run batch analysis with provided data"""

    if financial_data_path and os.path.exists(financial_data_path):
        # Load financial data from file
        with open(financial_data_path, "r") as f:
            financial_data = f.read()
    else:
        # Use sample data
        print("No data file provided. Using sample financial data...\n")

        sample_financial_data = """
COMPANY FINANCIAL ANALYSIS

Company Name: TechVenture Solutions Inc.
Industry: FinTech & Cloud Services
Analysis Date: 2024

FINANCIAL PERFORMANCE (2024):
- Total Revenue: $500 Million (↑11% YoY)
- Operating Expenses: $350 Million
- Gross Profit: $220 Million (44% margin)
- Net Income: $90 Million
- EBITDA: $120 Million

BALANCE SHEET SNAPSHOT:
- Total Assets: $1,200 Million
  * Cash & Equivalents: $150 Million
  * Accounts Receivable: $120 Million
  * Inventory: $80 Million
  * Fixed Assets: $850 Million

- Total Liabilities: $600 Million
  * Short-term Debt: $100 Million
  * Long-term Debt: $500 Million

- Stockholders' Equity: $600 Million

CASH FLOW ANALYSIS (2024):
- Operating Cash Flow: $110 Million
- Capital Expenditures: $80 Million
- Free Cash Flow: $30 Million
- Dividend Paid: $15 Million

KEY FINANCIAL RATIOS:
- Current Ratio: 1.8 (healthy liquidity)
- Quick Ratio: 1.4
- Debt-to-Equity: 1.0
- Return on Equity (ROE): 15%
- Return on Assets (ROA): 7.5%
- Net Profit Margin: 18%

INDUSTRY & MARKET CONTEXT:
- Industry Average Growth: 8%
- Market Cap: $2.5 Billion
- Competitor Benchmarks: Revenue growth 6-9%
- Market Trends: Strong demand for cloud solutions

OPERATIONAL METRICS:
- Employee Count: 5,000
- Revenue per Employee: $100K
- Customer Retention Rate: 92%
- New Customer Acquisition Growth: 25% YoY
"""

        financial_data = sample_financial_data

    # Run analysis
    analysis_result, report_path = analyze_financial_data(financial_data)

    return analysis_result, report_path


# ==================== Main Entry Point ====================


if __name__ == "__main__":
    # Check for command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--batch":
            # Run batch analysis
            data_file = sys.argv[2] if len(sys.argv) > 2 else None
            run_batch_analysis(data_file)
        elif sys.argv[1] == "--help":
            print("""
Multi-Agent Financial Analysis System

Usage:
  python main.py                    # Interactive mode
  python main.py --batch            # Batch mode with sample data
  python main.py --batch <file>     # Batch mode with custom data file
  python main.py --help             # Show this help message
            """)
    else:
        # Run interactive mode
        try:
            run_interactive_analysis()
        except KeyboardInterrupt:
            print("\n\nAnalysis interrupted. Goodbye!")
        except Exception as e:
            print(f"\nError during analysis: {str(e)}")
            print("Please check that all required dependencies are installed.")
            print("Run: pip install -r requirements.txt")

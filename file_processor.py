"""
File Processing Utilities for Multi-Format Financial Data

Supports: CSV, Excel, PDF, DOCX, JSON, and TXT formats
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Any
import json


class FileProcessor:
    """Handle multiple financial data file formats"""

    SUPPORTED_FORMATS = {".csv", ".xlsx", ".xls", ".pdf", ".docx", ".json", ".txt"}

    @staticmethod
    def is_supported(file_path: str) -> bool:
        """Check if file format is supported"""
        return Path(file_path).suffix.lower() in FileProcessor.SUPPORTED_FORMATS

    @staticmethod
    def process_csv(file_path: str) -> Dict[str, Any]:
        """Process CSV file"""
        try:
            import pandas as pd

            df = pd.read_csv(file_path)
            return {
                "format": "CSV",
                "file": Path(file_path).name,
                "shape": df.shape,
                "columns": list(df.columns),
                "data": df.to_string(),
                "numeric_summary": df.describe().to_string(),
                "success": True,
            }
        except Exception as e:
            return {
                "format": "CSV",
                "file": Path(file_path).name,
                "error": str(e),
                "success": False,
            }

    @staticmethod
    def process_excel(file_path: str) -> Dict[str, Any]:
        """Process Excel file"""
        try:
            import pandas as pd

            xl_file = pd.ExcelFile(file_path)
            sheets_data = {}

            for sheet in xl_file.sheet_names:
                df = pd.read_excel(file_path, sheet_name=sheet)
                sheets_data[sheet] = {
                    "shape": df.shape,
                    "columns": list(df.columns),
                    "data": df.head(10).to_string(),
                }

            return {
                "format": "Excel",
                "file": Path(file_path).name,
                "sheets": xl_file.sheet_names,
                "sheets_data": sheets_data,
                "success": True,
            }
        except Exception as e:
            return {
                "format": "Excel",
                "file": Path(file_path).name,
                "error": str(e),
                "success": False,
            }

    @staticmethod
    def process_pdf(file_path: str) -> Dict[str, Any]:
        """Process PDF file"""
        try:
            import PyPDF2

            text_content = []
            with open(file_path, "rb") as f:
                pdf_reader = PyPDF2.PdfReader(f)
                for page_num, page in enumerate(pdf_reader.pages):
                    text = page.extract_text()
                    text_content.append(f"Page {page_num + 1}: {text}")

            full_text = "\n".join(text_content)
            return {
                "format": "PDF",
                "file": Path(file_path).name,
                "pages": len(pdf_reader.pages),
                "text": full_text[:3000],  # First 3000 chars
                "success": True,
            }
        except ImportError:
            return {
                "format": "PDF",
                "file": Path(file_path).name,
                "error": "PyPDF2 not installed",
                "success": False,
            }
        except Exception as e:
            return {
                "format": "PDF",
                "file": Path(file_path).name,
                "error": str(e),
                "success": False,
            }

    @staticmethod
    def process_docx(file_path: str) -> Dict[str, Any]:
        """Process DOCX file"""
        try:
            from docx import Document

            doc = Document(file_path)
            text_content = []

            for para in doc.paragraphs:
                if para.text.strip():
                    text_content.append(para.text)

            # Extract tables if any
            tables_data = []
            for table in doc.tables:
                table_data = []
                for row in table.rows:
                    row_data = [cell.text for cell in row.cells]
                    table_data.append(row_data)
                tables_data.append(table_data)

            full_text = "\n".join(text_content)
            return {
                "format": "DOCX",
                "file": Path(file_path).name,
                "text": full_text[:3000],
                "tables": tables_data,
                "success": True,
            }
        except ImportError:
            return {
                "format": "DOCX",
                "file": Path(file_path).name,
                "error": "python-docx not installed",
                "success": False,
            }
        except Exception as e:
            return {
                "format": "DOCX",
                "file": Path(file_path).name,
                "error": str(e),
                "success": False,
            }

    @staticmethod
    def process_json(file_path: str) -> Dict[str, Any]:
        """Process JSON file"""
        try:
            with open(file_path, "r") as f:
                data = json.load(f)

            return {
                "format": "JSON",
                "file": Path(file_path).name,
                "data": json.dumps(data, indent=2)[:3000],
                "success": True,
            }
        except Exception as e:
            return {
                "format": "JSON",
                "file": Path(file_path).name,
                "error": str(e),
                "success": False,
            }

    @staticmethod
    def process_txt(file_path: str) -> Dict[str, Any]:
        """Process TXT file"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            return {
                "format": "TXT",
                "file": Path(file_path).name,
                "text": content[:3000],
                "success": True,
            }
        except Exception as e:
            return {
                "format": "TXT",
                "file": Path(file_path).name,
                "error": str(e),
                "success": False,
            }

    @staticmethod
    def process_file(file_path: str) -> Dict[str, Any]:
        """Process any supported file format"""
        if not os.path.exists(file_path):
            return {"error": f"File not found: {file_path}", "success": False}

        suffix = Path(file_path).suffix.lower()

        if suffix == ".csv":
            return FileProcessor.process_csv(file_path)
        elif suffix in {".xlsx", ".xls"}:
            return FileProcessor.process_excel(file_path)
        elif suffix == ".pdf":
            return FileProcessor.process_pdf(file_path)
        elif suffix == ".docx":
            return FileProcessor.process_docx(file_path)
        elif suffix == ".json":
            return FileProcessor.process_json(file_path)
        elif suffix == ".txt":
            return FileProcessor.process_txt(file_path)
        else:
            return {
                "error": f"Unsupported format: {suffix}",
                "success": False,
            }

    @staticmethod
    def process_multiple_files(file_paths: List[str]) -> Dict[str, Any]:
        """Process multiple files and consolidate results"""
        results = {
            "total_files": len(file_paths),
            "processed_files": [],
            "failed_files": [],
            "consolidated_data": "",
        }

        consolidated_text = []

        for file_path in file_paths:
            result = FileProcessor.process_file(file_path)

            if result.get("success"):
                results["processed_files"].append(result)

                # Extract text/data for consolidation
                if "data" in result:
                    consolidated_text.append(f"From {result['file']}:\n{result['data']}")
                elif "text" in result:
                    consolidated_text.append(f"From {result['file']}:\n{result['text']}")
            else:
                results["failed_files"].append(result)

        results["consolidated_data"] = "\n\n".join(consolidated_text)
        return results


# ==================== Example Usage ====================

if __name__ == "__main__":
    # Example: Process sample financial files
    print("Financial Data File Processor")
    print("=" * 50)

    # Test with sample data
    sample_files = [
        "sample_financial_data.csv",
        "financial_report.xlsx",
        "quarterly_report.pdf",
    ]

    for file_path in sample_files:
        if os.path.exists(file_path):
            print(f"\nProcessing: {file_path}")
            result = FileProcessor.process_file(file_path)
            print(json.dumps(result, indent=2))
        else:
            print(f"File not found: {file_path}")

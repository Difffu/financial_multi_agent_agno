# Configuration & Advanced Usage Guide

## 🔧 Environment Setup

### 1. API Configuration

Create a `.env` file in your project root:

```env
# OpenAI API (Required)
OPENAI_API_KEY=sk-proj-your-key-here

# Google API (Optional - for Gemini models)
GOOGLE_API_KEY=your-google-api-key

# Optional: Custom Configuration
AGNO_LOG_LEVEL=INFO
```

### 2. Python Environment

**Recommended: Virtual Environment**

```bash
# Create virtual environment
python -m venv venv

# Activate
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r llmapplication_experiments/requirements.txt
```

**Alternative: Using uv (if available)**

```bash
uv venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
uv pip install -r requirements.txt
```

## 📊 Customizing the Agents

### Adding Custom Tools

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat

# Create custom tool function
def calculate_financial_ratios(data_summary: str) -> str:
    """Custom tool for calculating financial ratios"""
    # Your implementation here
    return "Ratio calculations"

# Add to agent
agent = Agent(
    id="data-analyst",
    name="Data Analyst",
    tools=[],  # Add tool objects here if available
    model=OpenAIChat(id="gpt-4o-mini"),
)
```

### Modifying Agent Instructions

Edit the instructions parameter for more specific behavior:

```python
def create_data_analyst_agent():
    return Agent(
        id="data-analyst",
        name="Data Analyst",
        instructions="""
You are a Financial Data Analyst with expertise in:
- Data quality assessment
- Anomaly detection
- Statistical analysis
- Time series analysis

Your specific focus areas:
1. Revenue trends and seasonality
2. Cost structure analysis
3. Working capital management
4. Cash conversion efficiency

Always provide:
- Quantitative metrics
- Historical comparisons
- Trend analysis
- Data quality assessment
        """,
        model=OpenAIChat(id="gpt-4o-mini"),
    )
```

### Changing LLM Models

```python
# Use different OpenAI models
from agno.models.openai import OpenAIChat

# Standard models
model=OpenAIChat(id="gpt-4-turbo")      # More capable
model=OpenAIChat(id="gpt-4o")           # Latest with vision
model=OpenAIChat(id="gpt-3.5-turbo")    # Faster, cheaper

# Custom model parameters
model=OpenAIChat(
    id="gpt-4o",
    temperature=0.7,           # 0-1: randomness/creativity
    max_tokens=2000,          # Response length limit
    top_p=0.9,               # Nucleus sampling
)
```

### Using Alternative LLM Providers

```python
# Google Gemini
from agno.models.google import Gemini

model=Gemini(id="gemini-2.0-flash")

# Claude (if available through Agno)
from agno.models.anthropic import Claude

model=Claude(id="claude-3-opus")
```

## 🎯 Team Customization

### Modify Team Coordination

```python
team = Team(
    name="Financial Analysis Team",
    description="Custom team configuration",
    members=[data_analyst, risk_analyst, strategy_agent],
    model=OpenAIChat(id="gpt-4o"),
    instructions="""
CUSTOM TEAM WORKFLOW:

Phase 1 - DATA ASSESSMENT:
- Request comprehensive data analysis from Data Analyst
- Include quality checks and data validation

Phase 2 - RISK QUANTIFICATION:
- Risk Analyst evaluates all identified risks
- Provide specific risk scores and metrics

Phase 3 - STRATEGIC ALIGNMENT:
- Strategy Agent proposes initiatives
- Consider resource constraints and market conditions

Phase 4 - SYNTHESIS:
- Consolidate findings into executive summary
- Prioritize top 5 recommendations
- Provide implementation roadmap

Output Format:
- Executive Summary (500 words)
- Financial Overview (from Data Analyst)
- Risk Assessment (from Risk Analyst)
- Strategic Recommendations (from Strategy Agent)
- Action Items (with timelines and owners)
    """,
    stream=True,
    verbose=True,  # Enable detailed logging
)
```

## 🔍 Report Customization

### Custom PDF Report Styling

```python
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors

def generate_custom_pdf_report(analysis_text: str, output_path: str):
    """Generate PDF with custom styling"""
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )
    
    # Custom styles
    styles = getSampleStyleSheet()
    
    # Custom title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#003366'),
        spaceAfter=30,
        alignment=1,
        fontName='Helvetica-Bold',
    )
    
    # Custom heading style
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#0066CC'),
        spaceAfter=12,
        spaceBefore=6,
        fontName='Helvetica-Bold',
    )
    
    # Your implementation here
```

## 📁 File Processing Configuration

### Processing Specific File Types Only

```python
from file_processor import FileProcessor

# Process only certain formats
supported_formats = {'.csv', '.xlsx'}
files_to_process = [f for f in file_list 
                    if Path(f).suffix in supported_formats]

results = FileProcessor.process_multiple_files(files_to_process)
```

### Custom Data Extraction

```python
class CustomFileProcessor(FileProcessor):
    """Extended processor for custom formats"""
    
    @staticmethod
    def process_custom_format(file_path: str) -> dict:
        """Handle custom financial format"""
        with open(file_path, 'r') as f:
            content = f.read()
        
        # Custom parsing logic
        return {
            'format': 'CUSTOM',
            'file': Path(file_path).name,
            'data': content,
            'success': True,
        }
```

## 🚀 Performance Optimization

### Batch Processing Large Datasets

```python
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

def process_large_dataset(file_list, max_workers=3):
    """Process multiple files in parallel"""
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(
            FileProcessor.process_file,
            file_list
        ))
    
    return results
```

### Caching Analysis Results

```python
import json
from datetime import datetime, timedelta
import hashlib

class AnalysisCache:
    """Simple caching for analysis results"""
    
    def __init__(self, cache_dir='cache'):
        self.cache_dir = cache_dir
        Path(cache_dir).mkdir(exist_ok=True)
    
    def get_cache_key(self, data: str) -> str:
        """Generate cache key from data"""
        return hashlib.md5(data.encode()).hexdigest()
    
    def get(self, data: str) -> dict:
        """Retrieve cached result"""
        cache_key = self.get_cache_key(data)
        cache_file = Path(self.cache_dir) / f"{cache_key}.json"
        
        if cache_file.exists():
            with open(cache_file) as f:
                return json.load(f)
        return None
    
    def save(self, data: str, result: dict):
        """Save analysis result to cache"""
        cache_key = self.get_cache_key(data)
        cache_file = Path(self.cache_dir) / f"{cache_key}.json"
        
        with open(cache_file, 'w') as f:
            json.dump(result, f)
```

## 🔒 Security Best Practices

### API Key Management

```python
# ✓ GOOD: Using environment variables
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

# ✗ BAD: Hardcoding keys
api_key = "sk-proj-..."  # Never do this!

# ✓ BETTER: Using secure vaults (for production)
from google.cloud import secretmanager

def access_secret_version(secret_id, version_id="latest"):
    client = secretmanager.SecretManagerServiceClient()
    project_id = os.environ.get('GCP_PROJECT_ID')
    name = f"projects/{project_id}/secrets/{secret_id}/versions/{version_id}"
    response = client.access_secret_version(request={"name": name})
    return response.payload.data.decode('UTF-8')
```

### Input Validation

```python
from pathlib import Path
import os

def validate_financial_data_input(data: str) -> bool:
    """Validate financial data input"""
    
    # Check length
    if len(data) > 10000:
        raise ValueError("Data too large")
    
    # Check for SQL injection patterns
    dangerous_patterns = ['--', '/*', '*/', 'xp_', 'sp_']
    for pattern in dangerous_patterns:
        if pattern in data.lower():
            raise ValueError("Invalid characters detected")
    
    return True

def validate_file_path(file_path: str) -> bool:
    """Validate file path safety"""
    
    # Resolve to absolute path
    abs_path = Path(file_path).resolve()
    
    # Ensure file exists and is readable
    if not abs_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Ensure it's a file, not directory
    if not abs_path.is_file():
        raise ValueError(f"Not a file: {file_path}")
    
    # Check file size (e.g., max 50MB)
    if abs_path.stat().st_size > 50 * 1024 * 1024:
        raise ValueError("File too large (max 50MB)")
    
    return True
```

## 📈 Monitoring & Logging

### Enable Detailed Logging

```python
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('financial_analysis.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Log analysis steps
logger.info("Starting financial analysis...")
logger.info("Processing files: %s", file_list)
logger.info("Analysis complete")
```

### Performance Monitoring

```python
import time
from functools import wraps

def timing_decorator(func):
    """Measure function execution time"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.2f} seconds")
        return result
    return wrapper

@timing_decorator
def analyze_financial_data(data):
    # Your analysis code
    pass
```

## 🧪 Testing Configuration

### Unit Testing Setup

```python
import pytest
from financial_agent import create_data_analyst_agent

def test_data_analyst_creation():
    """Test agent creation"""
    agent = create_data_analyst_agent()
    assert agent.id == "data-analyst"
    assert agent.name == "Data Analyst"

def test_file_processor():
    """Test file processing"""
    from file_processor import FileProcessor
    
    # Test CSV processing
    result = FileProcessor.process_csv("test_data.csv")
    assert result['success'] == True
    assert 'shape' in result
```

### Integration Testing

```python
@pytest.mark.integration
def test_full_analysis_workflow():
    """Test complete analysis workflow"""
    
    financial_data = "Test financial data..."
    analysis_result, report_path = analyze_financial_data(financial_data)
    
    assert report_path.endswith('.pdf')
    assert Path(report_path).exists()
```

## 🌍 Production Deployment

### Docker Configuration

```dockerfile
FROM python:3.12-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Set environment
ENV PYTHONUNBUFFERED=1

# Run application
CMD ["python", "llmapplication_experiments/main_financial.py", "--batch"]
```

### Environment-Specific Configuration

```python
import os
from enum import Enum

class Environment(Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"

current_env = Environment(os.getenv('ENV', 'development'))

config = {
    Environment.DEVELOPMENT: {
        'model': 'gpt-3.5-turbo',
        'max_tokens': 1000,
        'cache_enabled': False,
    },
    Environment.PRODUCTION: {
        'model': 'gpt-4o',
        'max_tokens': 2000,
        'cache_enabled': True,
    },
}

active_config = config[current_env]
```

## 💡 Advanced Usage Examples

### Custom Analysis Workflow

```python
def advanced_financial_analysis(financial_data):
    """Custom workflow with enhanced analysis"""
    
    # 1. Parse and validate data
    team = create_financial_analysis_team()
    
    # 2. Run initial analysis
    response1 = team.print_response(
        f"Initial assessment: {financial_data}"
    )
    
    # 3. Deep dive based on findings
    follow_up = f"""
Based on the initial assessment, provide deeper analysis on:
- Most significant risk factors
- Key growth opportunities
- Top 3 strategic priorities
    """
    
    response2 = team.print_response(follow_up)
    
    # 4. Generate comprehensive report
    combined_analysis = f"{response1}\n\n{response2}"
    pdf_path = generate_pdf_report(combined_analysis)
    
    return pdf_path
```

---

For more information, see:
- `FINANCIAL_SYSTEM_README.md` - Complete system documentation
- `QUICKSTART.md` - Quick start guide
- `examples.py` - Example scenarios

# API Integration Guide for Legacy Code Analyzer

## Overview
This guide explains how to replace the mock data in `app.py` with real AI API calls. The code has been refactored to make integration straightforward and maintainable.

## File Structure

```
app.py
├── CONFIGURATION SECTION (Lines 1-15)
├── MOCK DATA SECTION (Lines 17-280)
├── STYLING SECTION (Lines 282-350)
├── UTILITY FUNCTIONS (Lines 352-430)
├── UI COMPONENT FUNCTIONS (Lines 432-650)
└── MAIN APPLICATION (Lines 652-881)
```

## Quick Start: 3 Steps to Integration

### Step 1: Update Configuration (Lines 13-14)
```python
# Change this:
analyzer = get_analyzer(use_mock=True)

# To this:
analyzer = get_analyzer(use_mock=False)
```

### Step 2: Implement Real API in analyzer.py
The `analyzer.py` file already has the structure. Replace the `MockAnalyzer` implementation with your real AI service.

### Step 3: Replace Mock Data (Optional)
If you want to customize the UI examples, update the `MOCK_DATA SECTION` (Lines 17-280).

## Detailed Integration Points

### 1. Mock Data Section (Lines 17-280)

#### MOCK_CODE_EXAMPLES Dictionary
**Location:** Lines 23-240  
**Purpose:** Provides side-by-side code comparison examples  
**When to Update:** If you want different example code snippets in the UI

```python
MOCK_CODE_EXAMPLES = {
    "C++": {
        "legacy": "...",      # Legacy code example
        "modern": "...",      # Modern Python equivalent
        "legacy_caption": "...",
        "modern_caption": "..."
    },
    # Add more languages as needed
}
```

#### SECURITY_SCORE_CONFIG Dictionary
**Location:** Lines 243-278  
**Purpose:** Configures security scoring system  
**When to Update:** If you want to adjust scoring weights or thresholds

```python
SECURITY_SCORE_CONFIG = {
    "weights": {
        "CRITICAL": 25,  # Adjust these weights
        "HIGH": 15,
        "MEDIUM": 8,
        "LOW": 2
    },
    "thresholds": {
        "excellent": 80,  # Adjust score thresholds
        "good": 60,
        "warning": 40
    },
    # ... colors and messages
}
```

### 2. API Call Points in Main Application

#### Point A: Code Explanation (Line 730)
```python
# CURRENT (Mock):
explanation = analyzer.explain_code(code_content, filename, language)

# REPLACE WITH YOUR API:
explanation = your_ai_service.analyze_code(
    code=code_content,
    filename=filename,
    language=language,
    analysis_type="explanation"
)
```

#### Point B: Vulnerability Scanning (Line 746)
```python
# CURRENT (Mock):
vulnerabilities = analyzer.find_vulnerabilities(code_content, filename, language)

# REPLACE WITH YOUR API:
vulnerabilities = your_ai_service.scan_vulnerabilities(
    code=code_content,
    filename=filename,
    language=language
)

# Expected format:
# [
#     {
#         'severity': 'CRITICAL',  # or 'HIGH', 'MEDIUM', 'LOW'
#         'title': 'Vulnerability Title',
#         'description': 'Detailed description',
#         'line': 'Line number or location',
#         'recommendation': 'How to fix'
#     },
#     ...
# ]
```

#### Point C: Modernization Suggestions (Line 770)
```python
# CURRENT (Mock):
suggestions = analyzer.modernize_code(code_content, filename, language)

# REPLACE WITH YOUR API:
suggestions = your_ai_service.generate_modernization_guide(
    code=code_content,
    filename=filename,
    source_language=language,
    target_language="Python 3"
)
```

#### Point D: Code Chatbot (Line 831)
```python
# CURRENT (Mock):
response = analyzer.chat_about_code(
    code_content,
    filename,
    language,
    user_question,
    st.session_state.chat_history
)

# REPLACE WITH YOUR API:
response = your_ai_service.chat(
    code=code_content,
    filename=filename,
    language=language,
    question=user_question,
    conversation_history=st.session_state.chat_history
)
```

## Utility Functions (Ready to Use)

These functions are already implemented and work with any data source:

### calculate_security_score(vulnerabilities)
**Location:** Lines 354-375  
**Purpose:** Calculates 0-100 security score from vulnerability list  
**No changes needed** - Works with any vulnerability data

### get_score_level(score)
**Location:** Lines 377-393  
**Purpose:** Determines score level (excellent/good/warning/critical)  
**No changes needed** - Pure calculation function

### get_code_example(language)
**Location:** Lines 395-407  
**Purpose:** Retrieves code examples for UI display  
**Update only if:** You want to change the example code snippets

## UI Component Functions (Ready to Use)

These render functions are complete and don't need modification:

- `render_security_score(vulnerabilities)` - Lines 413-450
- `render_side_by_side_comparison(language)` - Lines 452-520
- `render_vulnerability_metrics(vulnerabilities)` - Lines 522-542
- `render_vulnerability_details(vulnerabilities)` - Lines 544-557
- `generate_vulnerability_report(...)` - Lines 559-586

**All UI functions work with any data format** - Just ensure your API returns data in the expected format.

## Example: Integrating with OpenAI

```python
# In analyzer.py, create a new class:

from openai import OpenAI

class OpenAIAnalyzer(BaseAnalyzer):
    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)
    
    def explain_code(self, code, filename, language):
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a code analysis expert."},
                {"role": "user", "content": f"Explain this {language} code:\n\n{code}"}
            ]
        )
        return response.choices[0].message.content
    
    def find_vulnerabilities(self, code, filename, language):
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a security expert. Return vulnerabilities as JSON."},
                {"role": "user", "content": f"Find vulnerabilities in:\n\n{code}"}
            ]
        )
        # Parse JSON response into expected format
        return parse_vulnerabilities(response.choices[0].message.content)
    
    # Implement other methods...

# In app.py, update line 14:
analyzer = OpenAIAnalyzer(api_key=os.getenv("OPENAI_API_KEY"))
```

## Example: Integrating with IBM watsonx

```python
# In analyzer.py:

from ibm_watson_machine_learning.foundation_models import Model

class WatsonxAnalyzer(BaseAnalyzer):
    def __init__(self, api_key, project_id):
        self.model = Model(
            model_id="meta-llama/llama-3-70b-instruct",
            credentials={"apikey": api_key},
            project_id=project_id
        )
    
    def explain_code(self, code, filename, language):
        prompt = f"Explain this {language} code:\n\n{code}"
        response = self.model.generate_text(prompt=prompt)
        return response
    
    # Implement other methods...

# In app.py, update line 14:
analyzer = WatsonxAnalyzer(
    api_key=os.getenv("WATSONX_API_KEY"),
    project_id=os.getenv("WATSONX_PROJECT_ID")
)
```

## Testing Your Integration

1. **Start with one function**: Begin with `explain_code()` only
2. **Test with sample files**: Use the provided sample files in the repo
3. **Verify data format**: Ensure your API returns data in the expected format
4. **Add error handling**: Wrap API calls in try-except blocks
5. **Test all modes**: Verify Explain, Vulnerabilities, Modernize, and Chat

## Common Issues and Solutions

### Issue: API returns different data format
**Solution:** Create a parser function to transform your API response into the expected format.

```python
def parse_api_response(api_response):
    """Transform API response to expected format"""
    # Your transformation logic here
    return formatted_data
```

### Issue: API is slow
**Solution:** Add caching or show progress indicators

```python
import streamlit as st

with st.spinner("Analyzing code... This may take a moment"):
    result = your_api_call()
```

### Issue: API rate limits
**Solution:** Implement retry logic with exponential backoff

```python
import time
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
def call_api_with_retry():
    return your_api_call()
```

## Environment Variables

Create a `.env` file for your API credentials:

```bash
# .env file
OPENAI_API_KEY=your_key_here
WATSONX_API_KEY=your_key_here
WATSONX_PROJECT_ID=your_project_id
# Add other credentials as needed
```

Load in your code:
```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

## Best Practices

1. **Keep mock data**: Don't delete `MOCK_DATA_SECTION` - useful for testing
2. **Use environment variables**: Never hardcode API keys
3. **Add error handling**: Wrap all API calls in try-except blocks
4. **Log API calls**: Track usage and debug issues
5. **Cache responses**: Avoid redundant API calls for the same code
6. **Validate inputs**: Check code content before sending to API
7. **Set timeouts**: Prevent hanging on slow API responses

## Support

For questions or issues:
1. Check the comments in `app.py` marked with "REPLACE THIS"
2. Review the `BaseAnalyzer` interface in `analyzer.py`
3. Test with mock data first to verify UI works correctly
4. Gradually replace one function at a time

## Summary

The refactored code provides:
- ✅ Clear separation of concerns
- ✅ Mock data in dedicated section
- ✅ Clean function shells ready for API integration
- ✅ Reusable UI components
- ✅ Well-documented integration points
- ✅ Easy to test and maintain

**You only need to modify 4 lines in the main application** (marked with "REPLACE THIS") to integrate your AI service!
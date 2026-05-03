# 🤖 AI Integration Guide

## Overview
This guide explains how to replace the mock analyzer with real AI services like IBM watsonx, OpenAI, or other LLMs.

## Architecture

The application uses a clean separation between UI and analysis logic:

```
app.py (UI Layer)
    ↓
analyzer.py (Analysis Layer)
    ↓
BaseAnalyzer (Interface)
    ↓
MockAnalyzer / RealAnalyzer (Implementation)
```

## Quick Start: Integrating watsonx

### Step 1: Install watsonx SDK
```bash
pip install ibm-watsonx-ai
```

### Step 2: Create WatsonXAnalyzer Class

Add this to `analyzer.py`:

```python
from ibm_watsonx_ai.foundation_models import Model
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
import os

class WatsonXAnalyzer(BaseAnalyzer):
    """Real AI-powered analyzer using IBM watsonx"""
    
    def __init__(self, api_key: str, project_id: str):
        self.api_key = api_key
        self.project_id = project_id
        
        # Initialize watsonx model
        self.model = Model(
            model_id="ibm/granite-13b-chat-v2",
            params={
                GenParams.MAX_NEW_TOKENS: 2000,
                GenParams.TEMPERATURE: 0.7,
            },
            credentials={
                "apikey": api_key,
                "url": "https://us-south.ml.cloud.ibm.com"
            },
            project_id=project_id
        )
        
        # Language detection still uses file extensions
        self.language_extensions = {
            'C++': ['.cpp', '.cc', '.cxx', '.h', '.hpp'],
            'Java': ['.java'],
            'Python': ['.py'],
            'COBOL': ['.cbl', '.cob', '.cobol']
        }
    
    def detect_language(self, code: str, filename: str) -> str:
        """Detect programming language from file extension"""
        for language, extensions in self.language_extensions.items():
            if any(filename.endswith(ext) for ext in extensions):
                return language
        return 'Unknown'
    
    def explain_code(self, code: str, filename: str, language: str) -> str:
        """Use watsonx to explain code"""
        prompt = f"""You are a code analysis expert. Analyze the following {language} code and provide:
1. High-level overview
2. Key components and features
3. Code complexity assessment
4. Design patterns used
5. Recommendations for improvement

Code:
```{language.lower()}
{code}
```

Provide a detailed markdown-formatted analysis."""

        response = self.model.generate_text(prompt=prompt)
        return response
    
    def find_vulnerabilities(self, code: str, filename: str, language: str) -> List[Dict]:
        """Use watsonx to find security vulnerabilities"""
        prompt = f"""You are a security expert. Analyze this {language} code for security vulnerabilities.
For each vulnerability found, provide:
- severity (CRITICAL, HIGH, MEDIUM, LOW)
- title
- description
- line location
- recommendation

Code:
```{language.lower()}
{code}
```

Return findings as a JSON array."""

        response = self.model.generate_text(prompt=prompt)
        
        # Parse JSON response
        import json
        try:
            vulnerabilities = json.loads(response)
            return vulnerabilities
        except:
            # Fallback if parsing fails
            return [{
                'severity': 'MEDIUM',
                'title': 'Analysis Complete',
                'description': response,
                'line': 'See description',
                'recommendation': 'Review the analysis above'
            }]
    
    def modernize_code(self, code: str, filename: str, language: str) -> str:
        """Use watsonx to generate modernization suggestions"""
        prompt = f"""You are a modernization expert. Provide a comprehensive guide for converting this {language} code to modern Python 3.10+.

Include:
1. Key transformations needed
2. Code examples (before/after)
3. Modern Python features to use
4. Best practices
5. Recommended libraries

Code:
```{language.lower()}
{code}
```

Provide a detailed markdown-formatted guide."""

        response = self.model.generate_text(prompt=prompt)
        return response
```

### Step 3: Update get_analyzer Function

Modify the `get_analyzer()` function in `analyzer.py`:

```python
def get_analyzer(use_mock: bool = True) -> BaseAnalyzer:
    """Factory function to get the appropriate analyzer"""
    if use_mock:
        return MockAnalyzer()
    else:
        # Get credentials from environment variables
        api_key = os.getenv('WATSONX_API_KEY')
        project_id = os.getenv('WATSONX_PROJECT_ID')
        
        if not api_key or not project_id:
            raise ValueError("WATSONX_API_KEY and WATSONX_PROJECT_ID must be set")
        
        return WatsonXAnalyzer(api_key, project_id)
```

### Step 4: Set Environment Variables

Create a `.env` file:
```bash
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
```

Install python-dotenv:
```bash
pip install python-dotenv
```

Update `app.py`:
```python
from dotenv import load_dotenv
load_dotenv()

# Change this to False to use real AI
analyzer = get_analyzer(use_mock=False)
```

## Alternative: OpenAI Integration

```python
from openai import OpenAI

class OpenAIAnalyzer(BaseAnalyzer):
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4-turbo-preview"
    
    def explain_code(self, code: str, filename: str, language: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a code analysis expert."},
                {"role": "user", "content": f"Analyze this {language} code:\n\n{code}"}
            ]
        )
        return response.choices[0].message.content
    
    # Implement other methods similarly...
```

## Alternative: Anthropic Claude Integration

```python
from anthropic import Anthropic

class ClaudeAnalyzer(BaseAnalyzer):
    def __init__(self, api_key: str):
        self.client = Anthropic(api_key=api_key)
        self.model = "claude-3-opus-20240229"
    
    def explain_code(self, code: str, filename: str, language: str) -> str:
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[
                {"role": "user", "content": f"Analyze this {language} code:\n\n{code}"}
            ]
        )
        return message.content[0].text
    
    # Implement other methods similarly...
```

## Alternative: Local LLM (Ollama)

```python
import requests

class OllamaAnalyzer(BaseAnalyzer):
    def __init__(self, model: str = "codellama"):
        self.model = model
        self.base_url = "http://localhost:11434"
    
    def explain_code(self, code: str, filename: str, language: str) -> str:
        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": f"Analyze this {language} code:\n\n{code}",
                "stream": False
            }
        )
        return response.json()["response"]
    
    # Implement other methods similarly...
```

## Testing Your Integration

1. **Start with a small file**: Test with `sample_legacy_code.cpp`
2. **Check API limits**: Monitor your API usage
3. **Handle errors**: Add try-catch blocks for API failures
4. **Add caching**: Cache results to avoid redundant API calls
5. **Implement rate limiting**: Respect API rate limits

## Best Practices

1. **Environment Variables**: Never hardcode API keys
2. **Error Handling**: Gracefully handle API failures
3. **Fallback**: Keep mock analyzer as fallback
4. **Logging**: Log API calls for debugging
5. **Cost Management**: Monitor API usage and costs
6. **Prompt Engineering**: Optimize prompts for better results
7. **Response Parsing**: Validate and sanitize AI responses

## Cost Optimization

```python
# Add caching
from functools import lru_cache

class CachedAnalyzer(BaseAnalyzer):
    def __init__(self, base_analyzer: BaseAnalyzer):
        self.analyzer = base_analyzer
    
    @lru_cache(maxsize=100)
    def explain_code(self, code: str, filename: str, language: str) -> str:
        return self.analyzer.explain_code(code, filename, language)
```

## Troubleshooting

### Issue: API Key Not Found
**Solution**: Ensure `.env` file is in the project root and `load_dotenv()` is called

### Issue: Rate Limit Exceeded
**Solution**: Implement exponential backoff or use caching

### Issue: Poor Quality Responses
**Solution**: Improve prompts with more specific instructions and examples

### Issue: Slow Response Times
**Solution**: Use streaming responses or show progress indicators

## Support

For issues or questions:
- Check the AI provider's documentation
- Review the `BaseAnalyzer` interface in `analyzer.py`
- Test with mock analyzer first to isolate issues

## Next Steps

1. Choose your AI provider
2. Get API credentials
3. Implement the analyzer class
4. Test thoroughly
5. Deploy to production

Happy coding! 🚀
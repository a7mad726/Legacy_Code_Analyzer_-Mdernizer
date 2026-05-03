# 🔍 Legacy Code Analyzer & Modernizer

A powerful Streamlit-based web application for analyzing, securing, and modernizing legacy codebases. Supports C++, Java, Python, and COBOL. Built for hackathons and rapid code assessment with easy AI integration.

## ✨ Features

### 💬 Interactive Code Chatbot (NEW!)
- **Ask Questions:** Interactive Q&A about your uploaded code
- **Context-Aware:** Understands your code and provides relevant answers
- **Conversation History:** Maintains chat history for reference
- **Suggested Questions:** Quick-start prompts for common queries
- **Language-Specific:** Tailored responses based on programming language

### 🔍 Explain Code
- **Comprehensive Analysis**: Get detailed insights into your legacy code structure
- **Complexity Metrics**: Understand code complexity and maintainability
- **Design Pattern Detection**: Identify common design patterns in use
- **Line-by-Line Breakdown**: Detailed analysis of key code sections

### 🛡️ Find Vulnerabilities
- **Security Scanning**: Detect common security vulnerabilities
- **Severity Classification**: Issues categorized as Critical, High, Medium, or Low
- **Common Weaknesses**: Identify buffer overflows, SQL injection risks, memory leaks, and more
- **Remediation Guidance**: Get actionable recommendations to fix issues

### 🐍 Modernize to Python 3
- **Conversion Guidelines**: Step-by-step guide to convert C++/Java to Python 3
- **Modern Python Features**: Learn about type hints, dataclasses, pattern matching, and more
- **Best Practices**: Follow Python 3.10+ best practices
- **Library Recommendations**: Discover the best Python libraries for your use case

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**
   ```bash
   cd legacy_code_explainer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in your terminal

## 📖 How to Use

### Step 1: Upload Your Code
- Click the **"Browse files"** button in the sidebar
- Select a C++ (`.cpp`, `.cc`, `.cxx`, `.h`, `.hpp`) or Java (`.java`) file
- The file will be automatically loaded and analyzed

### Step 2: Select Analysis Mode
Choose one of three analysis modes from the sidebar:

1. **🔍 Explain Code** - Get a comprehensive explanation of your code
2. **🛡️ Find Vulnerabilities** - Scan for security issues
3. **🐍 Modernize to Python 3** - Get Python conversion guidelines

### Step 3: Review Results
- View the analysis results in the main panel
- Expand the code preview to see your uploaded file
- Review metrics, findings, and recommendations

### Step 4: Ask Questions (NEW!)
- Scroll down to the **Code Chatbot** section
- Type your question about the code
- Get instant, intelligent responses
- View conversation history
- Use suggested questions for inspiration

### Step 5: Download Report
- Click the **"Download Report"** button
- Save the analysis as a Markdown file for future reference

## 🎯 Supported File Types

| Extension | Language | Description |
|-----------|----------|-------------|
| `.cpp`, `.cc`, `.cxx` | C++ | C++ source files |
| `.h`, `.hpp` | C++ | C++ header files |
| `.java` | Java | Java source files |
| `.py` | Python | Python source files |
| `.cbl`, `.cob`, `.cobol` | COBOL | COBOL source files |

## 🔧 Configuration

### Easy AI Integration (Enterprise Ready!)
The application is architected for seamless AI integration:

**Current Setup (Mock):**
```python
# In app.py
analyzer = get_analyzer(use_mock=True)
```

**For Real AI Integration:**
```python
# In analyzer.py - Create your own analyzer class
class WatsonXAnalyzer(BaseAnalyzer):
    def __init__(self, api_key):
        self.api_key = api_key
        # Initialize watsonx client
    
    def explain_code(self, code, filename, language):
        # Call watsonx API
        pass
    
    # Implement other methods...

# In app.py
analyzer = get_analyzer(use_mock=False)  # Uses your AI analyzer
```

**Supported AI Platforms:**
- IBM watsonx
- OpenAI GPT-4
- Anthropic Claude
- Google Gemini
- Local LLMs (Ollama, LM Studio)

The `BaseAnalyzer` interface in `analyzer.py` makes it trivial to swap implementations!

### Styling
Custom CSS is included in `app.py`. Modify the `st.markdown()` section to change:
- Colors and themes
- Layout and spacing
- Vulnerability severity styling

## 📊 Example Output

### Explain Code Mode
```
📊 Code Analysis Report
- File Information: filename.cpp, C++, 150 lines
- High-Level Overview: Class-based implementation with OOP
- Key Components: Classes, Functions, Loops, Conditionals
- Complexity Level: Medium
- Design Patterns: Singleton, Factory
```

### Find Vulnerabilities Mode
```
🔒 Security Vulnerability Report
- Critical: 2 (Buffer overflow, SQL injection)
- High: 1 (Memory leak)
- Medium: 3 (Type casting, error handling)
- Low: 0
```

### Modernize to Python 3 Mode
```
🐍 Python 3 Modernization Guide
- Structural conversions (classes, functions)
- Data structure mappings
- Modern Python features (type hints, dataclasses)
- Best practices and recommendations
```

### Code Chatbot
```
💬 Interactive Q&A
User: "What does the main function do?"
Assistant: "Based on the C++ code, the main function..."

User: "How can I improve performance?"
Assistant: "Here are performance optimization suggestions..."
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit 1.31.0
- **Language**: Python 3.8+
- **Analysis**: Regex-based pattern matching (mock implementation)

## 🎨 UI Features

- **Responsive Design**: Works on desktop and tablet devices
- **Dark/Light Mode**: Follows system preferences
- **Syntax Highlighting**: Code preview with language-specific highlighting
- **Expandable Sections**: Collapsible code preview and detailed findings
- **Download Reports**: Export analysis as Markdown files

## 🔒 Security & Privacy

- **Local Processing**: All analysis happens locally in your browser
- **No Data Storage**: Uploaded files are not stored on any server
- **No External Calls**: Mock implementation doesn't make external API calls

## 🚧 Limitations

- **Mock Analysis**: Current implementation uses pattern matching, not AI (easily replaceable!)
- **Language Support**: C++, Java, Python, and COBOL (extensible architecture)
- **File Size**: Large files (>10MB) may cause performance issues
- **Accuracy**: Mock analysis provides general insights, not production-grade security audits

## 🔮 Future Enhancements

- [ ] Real AI integration (watsonx, OpenAI GPT-4, Claude, or local LLMs) - **Architecture ready!**
- [ ] Support for more languages (JavaScript, PHP, Ruby, Go, etc.)
- [ ] Interactive code editing and real-time analysis
- [ ] Batch file processing
- [ ] Export to PDF format
- [ ] Custom vulnerability rule definitions
- [ ] Integration with CI/CD pipelines
- [ ] Multi-file project analysis

## 📝 License

This project is created for hackathon purposes. Feel free to use and modify as needed.

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 💡 Tips for Best Results

1. **Clean Code**: Remove unnecessary comments before uploading
2. **Complete Files**: Upload complete source files, not snippets
3. **Context**: Include header files when analyzing C++ implementations
4. **Review**: Always manually review security findings
5. **Testing**: Test modernization suggestions in a safe environment

## 📞 Support

For issues or questions:
- Check the console for error messages
- Ensure file encoding is UTF-8
- Verify file extensions are correct
- Try with a smaller file first

## 🎓 Educational Use

This tool is perfect for:
- Learning about code analysis techniques
- Understanding security vulnerabilities
- Exploring Python modernization strategies
- Hackathon projects and demos
- Educational workshops

---

**Built with ❤️ for the Hackathon**

*Happy Coding! 🚀*
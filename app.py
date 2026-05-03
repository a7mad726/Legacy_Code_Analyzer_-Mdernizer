import streamlit as st
from datetime import datetime
from analyzer import get_analyzer

# ============================================================================
# CONFIGURATION SECTION
# ============================================================================

# Page configuration
st.set_page_config(
    page_title="Legacy Code Analyzer & Modernizer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize analyzer (set use_mock=False when integrating real AI)
analyzer = get_analyzer(use_mock=True)

# ============================================================================
# MOCK DATA SECTION - Replace with real API calls
# ============================================================================

# Mock code examples for side-by-side comparison
MOCK_CODE_EXAMPLES = {
    "C++": {
        "legacy": """```cpp
class DataProcessor {
private:
    int* data;
    int size;
public:
    DataProcessor(int s) {
        size = s;
        data = new int[size];
    }
    
    ~DataProcessor() {
        delete[] data;
    }
    
    int getSum() {
        int sum = 0;
        for(int i = 0; i < size; i++) {
            sum += data[i];
        }
        return sum;
    }
};
```""",
        "modern": """```python
from dataclasses import dataclass
from typing import List

@dataclass
class DataProcessor:
    \"\"\"Modern Python 3.10+ data processor.\"\"\"
    data: List[int]
    
    def __post_init__(self):
        \"\"\"Validate data after initialization.\"\"\"
        if not isinstance(self.data, list):
            raise TypeError("Data must be a list")
    
    def get_sum(self) -> int:
        \"\"\"Calculate sum using built-in function.\"\"\"
        return sum(self.data)
    
    def process_data(self) -> None:
        \"\"\"Process data with modern patterns.\"\"\"
        # Use list comprehension
        processed = [x * 2 for x in self.data]
        print(f"Processed {len(processed)} items")

# Usage example
processor = DataProcessor(data=[1, 2, 3, 4, 5])
total = processor.get_sum()  # Returns 15
```""",
        "legacy_caption": "⚠️ Legacy patterns: manual memory management, verbose syntax, outdated conventions",
        "modern_caption": "✅ Modern features: type hints, dataclasses, built-in functions, f-strings"
    },
    "JAVA": {
        "legacy": """```java
public class DataProcessor {
    private int[] data;
    
    public DataProcessor(int size) {
        data = new int[size];
    }
    
    public int getSum() {
        int sum = 0;
        for(int i = 0; i < data.length; i++) {
            sum += data[i];
        }
        return sum;
    }
    
    public void processData() {
        // Legacy processing
    }
}
```""",
        "modern": """```python
from dataclasses import dataclass
from typing import List

@dataclass
class DataProcessor:
    \"\"\"Modern Python 3.10+ data processor.\"\"\"
    data: List[int]
    
    def __post_init__(self):
        \"\"\"Validate data after initialization.\"\"\"
        if not isinstance(self.data, list):
            raise TypeError("Data must be a list")
    
    def get_sum(self) -> int:
        \"\"\"Calculate sum using built-in function.\"\"\"
        return sum(self.data)
    
    def process_data(self) -> None:
        \"\"\"Process data with modern patterns.\"\"\"
        # Use list comprehension
        processed = [x * 2 for x in self.data]
        print(f"Processed {len(processed)} items")

# Usage example
processor = DataProcessor(data=[1, 2, 3, 4, 5])
total = processor.get_sum()  # Returns 15
```""",
        "legacy_caption": "⚠️ Legacy patterns: manual memory management, verbose syntax, outdated conventions",
        "modern_caption": "✅ Modern features: type hints, dataclasses, built-in functions, f-strings"
    },
    "PYTHON": {
        "legacy": """```python
# Python 2 style code
class DataProcessor:
    def __init__(self, size):
        self.data = [0] * size
    
    def getSum(self):
        sum = 0
        for i in xrange(len(self.data)):
            sum += self.data[i]
        return sum
    
    def printData(self):
        print self.data
```""",
        "modern": """```python
from dataclasses import dataclass
from typing import List

@dataclass
class DataProcessor:
    \"\"\"Modern Python 3.10+ data processor.\"\"\"
    data: List[int]
    
    def __post_init__(self):
        \"\"\"Validate data after initialization.\"\"\"
        if not isinstance(self.data, list):
            raise TypeError("Data must be a list")
    
    def get_sum(self) -> int:
        \"\"\"Calculate sum using built-in function.\"\"\"
        return sum(self.data)
    
    def process_data(self) -> None:
        \"\"\"Process data with modern patterns.\"\"\"
        # Use list comprehension
        processed = [x * 2 for x in self.data]
        print(f"Processed {len(processed)} items")

# Usage example
processor = DataProcessor(data=[1, 2, 3, 4, 5])
total = processor.get_sum()  # Returns 15
```""",
        "legacy_caption": "⚠️ Legacy patterns: manual memory management, verbose syntax, outdated conventions",
        "modern_caption": "✅ Modern features: type hints, dataclasses, built-in functions, f-strings"
    },
    "COBOL": {
        "legacy": """```cobol
IDENTIFICATION DIVISION.
PROGRAM-ID. DATAPROC.
DATA DIVISION.
WORKING-STORAGE SECTION.
01 DATA-ARRAY.
   05 DATA-ITEM PIC 9(4) OCCURS 100.
01 SUM-TOTAL PIC 9(6) VALUE 0.
PROCEDURE DIVISION.
    PERFORM VARYING I FROM 1 BY 1
        UNTIL I > 100
        ADD DATA-ITEM(I) TO SUM-TOTAL
    END-PERFORM.
```""",
        "modern": """```python
from dataclasses import dataclass
from typing import List

@dataclass
class DataProcessor:
    \"\"\"Modern Python 3.10+ data processor.\"\"\"
    data: List[int]
    
    def __post_init__(self):
        \"\"\"Validate data after initialization.\"\"\"
        if not isinstance(self.data, list):
            raise TypeError("Data must be a list")
    
    def get_sum(self) -> int:
        \"\"\"Calculate sum using built-in function.\"\"\"
        return sum(self.data)
    
    def process_data(self) -> None:
        \"\"\"Process data with modern patterns.\"\"\"
        # Use list comprehension
        processed = [x * 2 for x in self.data]
        print(f"Processed {len(processed)} items")

# Usage example
processor = DataProcessor(data=[1, 2, 3, 4, 5])
total = processor.get_sum()  # Returns 15
```""",
        "legacy_caption": "⚠️ Legacy patterns: manual memory management, verbose syntax, outdated conventions",
        "modern_caption": "✅ Modern features: type hints, dataclasses, built-in functions, f-strings"
    }
}

# Security score configuration
SECURITY_SCORE_CONFIG = {
    "weights": {
        "CRITICAL": 25,
        "HIGH": 15,
        "MEDIUM": 8,
        "LOW": 2
    },
    "thresholds": {
        "excellent": 80,
        "good": 60,
        "warning": 40
    },
    "colors": {
        "excellent": {"emoji": "🟢", "bar": "#4caf50"},
        "good": {"emoji": "🟡", "bar": "#fbc02d"},
        "warning": {"emoji": "🟠", "bar": "#ff9800"},
        "critical": {"emoji": "🔴", "bar": "#f44336"}
    },
    "messages": {
        "excellent": "✅ Excellent security posture!",
        "good": "⚠️ Good, but needs improvement",
        "warning": "⚠️ Multiple security concerns detected",
        "critical": "❌ Critical security issues require immediate attention"
    }
}

# ============================================================================
# STYLING SECTION
# ============================================================================

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .vulnerability-critical {
        background-color: #ffebee;
        border-left: 4px solid #f44336;
        padding: 10px;
        margin: 10px 0;
    }
    .vulnerability-high {
        background-color: #fff3e0;
        border-left: 4px solid #ff9800;
        padding: 10px;
        margin: 10px 0;
    }
    .vulnerability-medium {
        background-color: #fff9c4;
        border-left: 4px solid #fbc02d;
        padding: 10px;
        margin: 10px 0;
    }
    .vulnerability-low {
        background-color: #e8f5e9;
        border-left: 4px solid #4caf50;
        padding: 10px;
        margin: 10px 0;
    }
    .code-section {
        background-color: #f5f5f5;
        border-radius: 5px;
        padding: 15px;
        margin: 10px 0;
    }
    .success-box {
        background-color: #e8f5e9;
        border-left: 4px solid #4caf50;
        padding: 15px;
        margin: 10px 0;
        border-radius: 4px;
    }
    .language-badge {
        display: inline-block;
        padding: 5px 10px;
        border-radius: 5px;
        font-weight: bold;
        margin: 5px;
    }
    .lang-cpp { background-color: #f34b7d; color: white; }
    .lang-java { background-color: #b07219; color: white; }
    .lang-python { background-color: #3572A5; color: white; }
    .lang-cobol { background-color: #555555; color: white; }
    
    /* Enhanced metric cards styling */
    div[data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: bold;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 1rem;
        font-weight: 600;
    }
    div[data-testid="stMetricDelta"] {
        font-size: 0.9rem;
    }
    
    /* Demo button styling */
    .stButton button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        font-weight: 600;
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def calculate_security_score(vulnerabilities):
    """
    Calculate security score based on vulnerabilities.
    
    Args:
        vulnerabilities: List of vulnerability dictionaries
        
    Returns:
        int: Security score (0-100)
    """
    weights = SECURITY_SCORE_CONFIG["weights"]
    
    critical = sum(1 for v in vulnerabilities if v['severity'] == 'CRITICAL')
    high = sum(1 for v in vulnerabilities if v['severity'] == 'HIGH')
    medium = sum(1 for v in vulnerabilities if v['severity'] == 'MEDIUM')
    low = sum(1 for v in vulnerabilities if v['severity'] == 'LOW')
    
    weighted_score = (critical * weights["CRITICAL"] + 
                     high * weights["HIGH"] + 
                     medium * weights["MEDIUM"] + 
                     low * weights["LOW"])
    
    return max(0, 100 - weighted_score)

def get_score_level(score):
    """
    Determine score level based on thresholds.
    
    Args:
        score: Security score (0-100)
        
    Returns:
        str: Score level (excellent, good, warning, critical)
    """
    thresholds = SECURITY_SCORE_CONFIG["thresholds"]
    
    if score >= thresholds["excellent"]:
        return "excellent"
    elif score >= thresholds["good"]:
        return "good"
    elif score >= thresholds["warning"]:
        return "warning"
    else:
        return "critical"

def get_code_example(language):
    """
    Get code example for the given language.
    
    Args:
        language: Programming language name
        
    Returns:
        dict: Code example with legacy and modern versions
    """
    lang_upper = language.upper()
    return MOCK_CODE_EXAMPLES.get(lang_upper, MOCK_CODE_EXAMPLES["C++"])

def calculate_code_metrics(code, language):
    """
    Calculate code quality metrics for visual display.
    
    Args:
        code: Source code content
        language: Programming language
        
    Returns:
        dict: Metrics including complexity, quality score, and maintainability
    """
    lines = code.split('\n')
    total_lines = len(lines)
    blank_lines = sum(1 for line in lines if not line.strip())
    code_lines = total_lines - blank_lines
    
    # Calculate complexity score (0-100, lower is better)
    complexity_factors = {
        'lines': min(code_lines / 10, 50),  # Penalize long files
        'nesting': len([l for l in lines if l.startswith('    ' * 3)]) / max(total_lines, 1) * 30,
        'functions': max(0, 20 - len([l for l in lines if 'def ' in l or 'function' in l or 'void ' in l]) * 2)
    }
    complexity_score = int(100 - sum(complexity_factors.values()))
    
    # Calculate quality score (0-100, higher is better)
    quality_factors = {
        'comments': len([l for l in lines if '//' in l or '#' in l or '*' in l]) / max(total_lines, 1) * 30,
        'structure': 40 if any(keyword in code.lower() for keyword in ['class', 'function', 'def']) else 20,
        'modern': 30 if language == 'Python' and any(feat in code for feat in [':', 'def', 'class']) else 15
    }
    quality_score = int(sum(quality_factors.values()))
    
    # Calculate maintainability index (0-100, higher is better)
    maintainability = int((quality_score + complexity_score) / 2)
    
    return {
        'complexity': complexity_score,
        'quality': quality_score,
        'maintainability': maintainability,
        'total_lines': total_lines,
        'code_lines': code_lines,
        'blank_lines': blank_lines
    }

def render_metrics_dashboard(metrics):
    """
    Render visual metrics dashboard with color-coded cards.
    
    Args:
        metrics: Dictionary of code metrics
    """
    st.markdown("### 📊 Code Quality Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        complexity_color = "🟢" if metrics['complexity'] >= 70 else "🟡" if metrics['complexity'] >= 50 else "🔴"
        st.metric(
            label=f"{complexity_color} Complexity Score",
            value=f"{metrics['complexity']}/100",
            delta="Good" if metrics['complexity'] >= 70 else "Needs Work",
            delta_color="normal" if metrics['complexity'] >= 70 else "inverse"
        )
    
    with col2:
        quality_color = "🟢" if metrics['quality'] >= 70 else "🟡" if metrics['quality'] >= 50 else "🔴"
        st.metric(
            label=f"{quality_color} Quality Score",
            value=f"{metrics['quality']}/100",
            delta="Excellent" if metrics['quality'] >= 70 else "Fair",
            delta_color="normal" if metrics['quality'] >= 70 else "inverse"
        )
    
    with col3:
        maintain_color = "🟢" if metrics['maintainability'] >= 70 else "🟡" if metrics['maintainability'] >= 50 else "🔴"
        st.metric(
            label=f"{maintain_color} Maintainability",
            value=f"{metrics['maintainability']}/100",
            delta="Maintainable" if metrics['maintainability'] >= 70 else "Challenging",
            delta_color="normal" if metrics['maintainability'] >= 70 else "inverse"
        )
    
    with col4:
        st.metric(
            label="📏 Code Lines",
            value=metrics['code_lines'],
            delta=f"{metrics['blank_lines']} blank"
        )
    
    st.markdown("---")

# ============================================================================
# UI COMPONENT FUNCTIONS
# ============================================================================

def render_security_score(vulnerabilities):
    """
    Render the visual security score component.
    
    Args:
        vulnerabilities: List of vulnerability dictionaries
    """
    st.markdown("### 🎯 Security Score")
    
    # Calculate score
    security_score = calculate_security_score(vulnerabilities)
    score_level = get_score_level(security_score)
    
    # Get styling
    colors = SECURITY_SCORE_CONFIG["colors"][score_level]
    message = SECURITY_SCORE_CONFIG["messages"][score_level]
    
    # Display score with custom styling
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown(
            f"<h1 style='text-align: center; color: {colors['bar']};'>"
            f"{colors['emoji']} {security_score}/100</h1>",
            unsafe_allow_html=True
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.progress(security_score / 100)
        
        if score_level == "excellent":
            st.success(message)
        elif score_level in ["good", "warning"]:
            st.warning(message)
        else:
            st.error(message)
    
    st.markdown("---")

def render_side_by_side_comparison(language):
    """
    Render side-by-side code comparison.
    
    Args:
        language: Programming language name
    """
    st.markdown("### 📊 Code Comparison: Legacy vs Modern Python 3")
    st.markdown("---")
    
    # Get code examples
    examples = get_code_example(language)
    
    # Create two columns for side-by-side comparison
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📜 Legacy Code Snippet")
        st.markdown("*Original code structure*")
        st.markdown(examples["legacy"])
        st.caption(examples["legacy_caption"])
    
    with col2:
        st.markdown("#### ✨ Modern Python 3 Equivalent")
        st.markdown("*Pythonic, clean, and efficient*")
        st.markdown(examples["modern"])
        st.caption(examples["modern_caption"])
    
    st.markdown("---")
    
    # Key improvements section
    st.markdown("### 🎯 Key Improvements in Modern Python 3")
    
    imp_col1, imp_col2, imp_col3 = st.columns(3)
    
    with imp_col1:
        st.markdown("""
        **🔧 Language Features**
        - Type hints (PEP 484)
        - Dataclasses (PEP 557)
        - F-strings formatting
        - Pattern matching (3.10+)
        - Walrus operator (3.8+)
        """)
    
    with imp_col2:
        st.markdown("""
        **📦 Best Practices**
        - Context managers
        - List comprehensions
        - Generator expressions
        - Built-in functions
        - Pathlib for files
        """)
    
    with imp_col3:
        st.markdown("""
        **🚀 Performance**
        - NumPy for numerics
        - Asyncio for concurrency
        - Efficient data structures
        - Memory optimization
        - Profiling tools
        """)
    
    st.markdown("---")

def render_vulnerability_metrics(vulnerabilities):
    """
    Render vulnerability count metrics.
    
    Args:
        vulnerabilities: List of vulnerability dictionaries
    """
    critical = sum(1 for v in vulnerabilities if v['severity'] == 'CRITICAL')
    high = sum(1 for v in vulnerabilities if v['severity'] == 'HIGH')
    medium = sum(1 for v in vulnerabilities if v['severity'] == 'MEDIUM')
    low = sum(1 for v in vulnerabilities if v['severity'] == 'LOW')
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🔴 Critical", critical)
    with col2:
        st.metric("🟠 High", high)
    with col3:
        st.metric("🟡 Medium", medium)
    with col4:
        st.metric("🟢 Low", low)
    
    st.markdown("---")
    
    return critical, high, medium, low

def render_vulnerability_details(vulnerabilities):
    """
    Render detailed vulnerability information.
    
    Args:
        vulnerabilities: List of vulnerability dictionaries
    """
    for vuln in vulnerabilities:
        severity_class = f"vulnerability-{vuln['severity'].lower()}"
        st.markdown(f'<div class="{severity_class}">', unsafe_allow_html=True)
        st.markdown(f"### {vuln['severity']}: {vuln['title']}")
        st.markdown(f"**Description:** {vuln['description']}")
        st.markdown(f"**Location:** {vuln['line']}")
        st.markdown(f"**Recommendation:** {vuln['recommendation']}")
        st.markdown('</div>', unsafe_allow_html=True)

def generate_vulnerability_report(filename, language, vulnerabilities, critical, high, medium, low):
    """
    Generate vulnerability report text.
    
    Args:
        filename: Source file name
        language: Programming language
        vulnerabilities: List of vulnerabilities
        critical, high, medium, low: Vulnerability counts
        
    Returns:
        str: Formatted report text
    """
    report = f"# Security Vulnerability Report\n\n"
    report += f"**File:** {filename}\n"
    report += f"**Language:** {language}\n"
    report += f"**Scan Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    report += f"## Summary\n"
    report += f"- Critical: {critical}\n"
    report += f"- High: {high}\n"
    report += f"- Medium: {medium}\n"
    report += f"- Low: {low}\n\n"
    report += f"## Detailed Findings\n\n"
    
    for i, vuln in enumerate(vulnerabilities, 1):
        report += f"### {i}. [{vuln['severity']}] {vuln['title']}\n"
        report += f"**Description:** {vuln['description']}\n"
        report += f"**Location:** {vuln['line']}\n"
        report += f"**Recommendation:** {vuln['recommendation']}\n\n"
    
    return report

# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    # Header
    st.markdown('<div class="main-header">🔍 Legacy Code Analyzer & Modernizer</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Analyze, Secure, and Modernize Your Legacy Codebase</div>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("⚙️ Configuration")
    st.sidebar.markdown("---")
    
    # Mode selection
    mode = st.sidebar.radio(
        "Select Analysis Mode:",
        ["🔍 Explain Code", "🛡️ Find Vulnerabilities", "🐍 Modernize to Python 3"],
        index=0
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📁 Upload File")
    
    # File uploader with expanded language support
    uploaded_file = st.sidebar.file_uploader(
        "Choose a source code file",
        type=['cpp', 'cc', 'cxx', 'h', 'hpp', 'java', 'py', 'cbl', 'cob', 'cobol'],
        help="Upload C++, Java, Python, or COBOL source code files"
    )
    
    st.sidebar.markdown("---")
    
    # Language support info
    st.sidebar.markdown("### 🌐 Supported Languages")
    st.sidebar.markdown("""
    <div class="language-badge lang-cpp">C++</div>
    <div class="language-badge lang-java">Java</div>
    <div class="language-badge lang-python">Python</div>
    <div class="language-badge lang-cobol">COBOL</div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ℹ️ About")
    st.sidebar.info(
        "This tool helps you understand, secure, and modernize legacy code. "
        "Upload your source files and select an analysis mode to get started."
    )
    
    # Main content area
    
    if uploaded_file is not None:
        # Read file content
        try:
            code_content = uploaded_file.read().decode('utf-8')
            filename = uploaded_file.name
            
            language = analyzer.detect_language(code_content, filename)
            
            # Display file info with language badge
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📄 Filename", filename)
            with col2:
                lang_class = f"lang-{language.lower().replace('+', 'p')}"
                st.markdown(f'<div class="language-badge {lang_class}">{language}</div>', unsafe_allow_html=True)
            with col3:
                st.metric("📏 Lines", len(code_content.split('\n')))
            
            st.markdown("---")
            
            # Calculate and display metrics dashboard
            metrics = calculate_code_metrics(code_content, language)
            render_metrics_dashboard(metrics)
            
            # Show code preview
            with st.expander("📝 View Uploaded Code", expanded=False):
                st.code(code_content, language=language.lower())
            
            st.markdown("---")
            
            # Process based on selected mode
            if mode == "🔍 Explain Code":
                st.header("📊 Code Explanation")
                
                with st.spinner("Analyzing code..."):
                    # REPLACE THIS: Call your real AI API here
                    explanation = analyzer.explain_code(code_content, filename, language)
                    st.markdown(explanation)
                
                # Download button
                st.download_button(
                    label="📥 Download Analysis Report",
                    data=explanation,
                    file_name=f"{filename}_analysis.md",
                    mime="text/markdown"
                )
            
            elif mode == "🛡️ Find Vulnerabilities":
                st.header("🔒 Security Vulnerability Report")
                
                with st.spinner("Scanning for vulnerabilities..."):
                    # REPLACE THIS: Call your real AI API here
                    vulnerabilities = analyzer.find_vulnerabilities(code_content, filename, language)
                    
                    # Feature 4: Visual Security Score
                    render_security_score(vulnerabilities)
                    
                    # Vulnerability count metrics
                    critical, high, medium, low = render_vulnerability_metrics(vulnerabilities)
                    
                    # Display vulnerabilities
                    render_vulnerability_details(vulnerabilities)
                    
                    # Generate report text
                    report = generate_vulnerability_report(
                        filename, language, vulnerabilities, 
                        critical, high, medium, low
                    )
                    
                    st.download_button(
                        label="📥 Download Vulnerability Report",
                        data=report,
                        file_name=f"{filename}_vulnerabilities.md",
                        mime="text/markdown"
                    )
            
            elif mode == "🐍 Modernize to Python 3":
                st.header("🚀 Python 3 Modernization Guide")
                
                with st.spinner("Generating modernization suggestions..."):
                    # REPLACE THIS: Call your real AI API here
                    suggestions = analyzer.modernize_code(code_content, filename, language)
                    
                    # Feature 3: Side-by-Side Comparison
                    render_side_by_side_comparison(language)
                    
                    # Full modernization guide
                    with st.expander("📖 View Complete Modernization Guide", expanded=False):
                        st.markdown(suggestions)
                
                st.download_button(
                    label="📥 Download Modernization Guide",
                    data=suggestions,
                    file_name=f"{filename}_python_guide.md",
                    mime="text/markdown"
                )
            
            # Add Interactive Code Chatbot Section
            st.markdown("---")
            st.header("💬 Code Chatbot")
            st.markdown("Ask me anything about the uploaded code!")
            
            # Initialize chat history in session state
            if 'chat_history' not in st.session_state:
                st.session_state.chat_history = []
            
            # Display chat history
            if st.session_state.chat_history:
                st.markdown("### 📝 Conversation History")
                for i, chat in enumerate(st.session_state.chat_history):
                    with st.container():
                        st.markdown(f"**You:** {chat['question']}")
                        st.markdown(f"**Assistant:** {chat['answer']}")
                        if i < len(st.session_state.chat_history) - 1:
                            st.markdown("---")
            
            # Chat input
            st.markdown("### 💭 Ask a Question")
            
            # Suggested questions
            with st.expander("💡 Suggested Questions", expanded=False):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("""
                    **Understanding the Code:**
                    - What does this code do?
                    - Explain the main functions
                    - What classes are defined?
                    - How does this code work?
                    """)
                with col2:
                    st.markdown("""
                    **Improvements:**
                    - How can I improve this code?
                    - What are the security issues?
                    - How can I optimize performance?
                    - Should I refactor this code?
                    """)
            
            # Create a form for the chat input
            with st.form(key='chat_form', clear_on_submit=True):
                user_question = st.text_input(
                    "Your question:",
                    placeholder="e.g., What are the main security vulnerabilities in this code?",
                    key="user_input"
                )
                
                col1, col2, col3 = st.columns([1, 1, 4])
                with col1:
                    submit_button = st.form_submit_button("🚀 Ask", use_container_width=True)
                with col2:
                    clear_button = st.form_submit_button("🗑️ Clear Chat", use_container_width=True)
            
            # Handle clear chat
            if clear_button:
                st.session_state.chat_history = []
                st.rerun()
            
            # Handle question submission
            if submit_button and user_question:
                with st.spinner("Thinking..."):
                    # REPLACE THIS: Call your real AI API here
                    response = analyzer.chat_about_code(
                        code_content,
                        filename,
                        language,
                        user_question,
                        st.session_state.chat_history
                    )
                    
                    # Add to chat history
                    st.session_state.chat_history.append({
                        'question': user_question,
                        'answer': response
                    })
                    
                    # Rerun to display the new message
                    st.rerun()
        
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")
            st.info("Please ensure the file is a valid text file with proper encoding.")
    
    else:
        # Welcome screen
        st.info("👈 Please upload a source code file from the sidebar to begin analysis.")
        
        st.markdown("### 🎯 Features")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            #### 🔍 Explain Code
            - Comprehensive code analysis
            - Language-specific insights
            - Complexity metrics
            - Design pattern detection
            - Maintainability assessment
            """)
        
        with col2:
            st.markdown("""
            #### 🛡️ Find Vulnerabilities
            - Security vulnerability scanning
            - Language-specific checks
            - Common weakness detection
            - Severity classification
            - Remediation recommendations
            """)
        
        with col3:
            st.markdown("""
            #### 🐍 Modernize to Python 3
            - Conversion guidelines
            - Language-specific transformations
            - Modern Python features
            - Best practices
            - Library recommendations
            """)
        
        st.markdown("---")
        st.markdown("### 🌐 Supported Languages")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            **C++**
            - `.cpp`, `.cc`, `.cxx`
            - `.h`, `.hpp`
            """)
        
        with col2:
            st.markdown("""
            **Java**
            - `.java`
            """)
        
        with col3:
            st.markdown("""
            **Python**
            - `.py`
            """)
        
        with col4:
            st.markdown("""
            **COBOL**
            - `.cbl`, `.cob`
            - `.cobol`
            """)
        
        st.markdown("---")
        st.markdown("### 📖 How to Use")
        st.markdown("""
        1. **Upload** your source code file using the sidebar
        2. **Select** an analysis mode (Explain, Vulnerabilities, or Modernize)
        3. **Review** the generated analysis and recommendations
        4. **Download** the report for future reference
        """)
        
        st.markdown("---")
        st.markdown("### 🔧 Easy AI Integration")
        st.info("""
        **For Enterprise Users:** This app is designed for easy AI integration.
        Simply replace the `MockAnalyzer` in `analyzer.py` with your AI service
        (watsonx, OpenAI, Claude, etc.) by implementing the `BaseAnalyzer` interface.
        
        **In app.py:** Look for comments marked "REPLACE THIS: Call your real AI API here"
        to identify where mock data should be replaced with real API calls.
        """)

if __name__ == "__main__":
    main()

# Made with Bob

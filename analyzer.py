"""
Legacy Code Analyzer Module
This module contains all analysis logic separated from the UI.
Replace the MockAnalyzer class with RealAnalyzer (using watsonx or other AI APIs) 
when ready to integrate real AI capabilities.
"""

import re
from typing import Dict, List, Tuple
from datetime import datetime


class BaseAnalyzer:
    """Base class for code analyzers. Extend this for real AI implementations."""
    
    def detect_language(self, code: str, filename: str) -> str:
        """Detect programming language from file extension and content"""
        raise NotImplementedError
    
    def explain_code(self, code: str, filename: str, language: str) -> str:
        """Generate code explanation"""
        raise NotImplementedError
    
    def find_vulnerabilities(self, code: str, filename: str, language: str) -> List[Dict]:
        """Find security vulnerabilities"""
        raise NotImplementedError
    
    def modernize_code(self, code: str, filename: str, language: str) -> str:
        """Generate modernization suggestions"""
        raise NotImplementedError
    
    def chat_about_code(self, code: str, filename: str, language: str, question: str, chat_history: List[Dict]) -> str:
        """Answer questions about the code"""
        raise NotImplementedError


class MockAnalyzer(BaseAnalyzer):
    """
    Mock implementation for demonstration purposes.
    Replace this entire class with your AI-powered analyzer.
    """
    
    def __init__(self):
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
    
    def _count_lines(self, code: str) -> Tuple[int, int, int, int]:
        """Count lines of code"""
        lines = code.split('\n')
        total = len(lines)
        blank = sum(1 for line in lines if not line.strip())
        
        # Language-specific comment detection
        comment_patterns = ['//', '/*', '*', '#', '*>']
        comments = sum(1 for line in lines if any(line.strip().startswith(p) for p in comment_patterns))
        
        return total, total - blank - comments, blank, comments
    
    def explain_code(self, code: str, filename: str, language: str) -> str:
        """Generate language-specific code explanation"""
        
        if language == 'C++':
            return self._explain_cpp(code, filename)
        elif language == 'Java':
            return self._explain_java(code, filename)
        elif language == 'Python':
            return self._explain_python(code, filename)
        elif language == 'COBOL':
            return self._explain_cobol(code, filename)
        else:
            return self._explain_generic(code, filename, language)
    
    def _explain_cpp(self, code: str, filename: str) -> str:
        """C++ specific explanation"""
        total_lines, code_lines, blank_lines, comment_lines = self._count_lines(code)
        
        has_classes = bool(re.search(r'\bclass\s+\w+', code))
        has_templates = bool(re.search(r'\btemplate\s*<', code))
        has_pointers = bool(re.search(r'\*\w+|&\w+', code))
        has_stl = bool(re.search(r'\b(vector|map|set|list|queue|stack)\s*<', code))
        has_namespaces = bool(re.search(r'\bnamespace\s+\w+', code))
        
        explanation = f"""
## 📊 C++ Code Analysis Report

### File Information
- **Filename:** `{filename}`
- **Language:** C++
- **Total Lines:** {total_lines}
- **Code Lines:** {code_lines}
- **Blank Lines:** {blank_lines}
- **Comment Lines:** {comment_lines}

### 🔍 High-Level Overview
This C++ code demonstrates {'object-oriented' if has_classes else 'procedural'} programming style.
{'Template metaprogramming detected.' if has_templates else ''}
{'STL containers are being utilized.' if has_stl else ''}

### 📝 Key C++ Features Detected
"""
        if has_classes:
            explanation += "- **Classes:** Object-oriented design with class definitions\n"
        if has_templates:
            explanation += "- **Templates:** Generic programming with template definitions\n"
        if has_pointers:
            explanation += "- **Pointers/References:** Manual memory management detected\n"
        if has_stl:
            explanation += "- **STL Containers:** Using Standard Template Library\n"
        if has_namespaces:
            explanation += "- **Namespaces:** Code organization with namespaces\n"
        
        explanation += f"""
### 🎯 Code Characteristics
- **Memory Management:** {'Manual (pointers detected)' if has_pointers else 'Likely automatic'}
- **Complexity:** {'High (templates + OOP)' if has_templates and has_classes else 'Medium'}
- **Modern C++:** {'Yes (STL usage)' if has_stl else 'Legacy style detected'}

### 💡 Recommendations
1. Consider using smart pointers (unique_ptr, shared_ptr) instead of raw pointers
2. Leverage C++11/14/17/20 features for better safety
3. Use RAII pattern for resource management
4. Consider const correctness throughout the code
"""
        return explanation
    
    def _explain_java(self, code: str, filename: str) -> str:
        """Java specific explanation"""
        total_lines, code_lines, blank_lines, comment_lines = self._count_lines(code)
        
        has_classes = bool(re.search(r'\bclass\s+\w+', code))
        has_interfaces = bool(re.search(r'\binterface\s+\w+', code))
        has_annotations = bool(re.search(r'@\w+', code))
        has_generics = bool(re.search(r'<\w+>', code))
        has_streams = bool(re.search(r'\.stream\(\)', code))
        
        explanation = f"""
## 📊 Java Code Analysis Report

### File Information
- **Filename:** `{filename}`
- **Language:** Java
- **Total Lines:** {total_lines}
- **Code Lines:** {code_lines}
- **Blank Lines:** {blank_lines}
- **Comment Lines:** {comment_lines}

### 🔍 High-Level Overview
This Java code follows {'modern' if has_streams or has_annotations else 'traditional'} Java programming patterns.
{'Functional programming style detected with streams.' if has_streams else ''}

### 📝 Key Java Features Detected
"""
        if has_classes:
            explanation += "- **Classes:** Object-oriented design\n"
        if has_interfaces:
            explanation += "- **Interfaces:** Contract-based programming\n"
        if has_annotations:
            explanation += "- **Annotations:** Metadata and framework integration\n"
        if has_generics:
            explanation += "- **Generics:** Type-safe collections\n"
        if has_streams:
            explanation += "- **Streams API:** Modern functional programming (Java 8+)\n"
        
        explanation += f"""
### 🎯 Code Characteristics
- **Java Version:** {'8+' if has_streams else 'Legacy (pre-8)'}
- **Design Pattern:** {'Interface-driven' if has_interfaces else 'Class-based'}
- **Type Safety:** {'Strong (generics used)' if has_generics else 'Consider adding generics'}

### 💡 Recommendations
1. Use Java 17+ LTS features for better performance
2. Consider records for data classes (Java 14+)
3. Leverage pattern matching (Java 16+)
4. Use var for local variable type inference (Java 10+)
"""
        return explanation
    
    def _explain_python(self, code: str, filename: str) -> str:
        """Python specific explanation"""
        total_lines, code_lines, blank_lines, comment_lines = self._count_lines(code)
        
        has_classes = bool(re.search(r'\bclass\s+\w+', code))
        has_decorators = bool(re.search(r'@\w+', code))
        has_type_hints = bool(re.search(r':\s*(int|str|float|bool|List|Dict)', code))
        has_async = bool(re.search(r'\basync\s+def\b', code))
        has_dataclasses = bool(re.search(r'@dataclass', code))
        
        explanation = f"""
## 📊 Python Code Analysis Report

### File Information
- **Filename:** `{filename}`
- **Language:** Python
- **Total Lines:** {total_lines}
- **Code Lines:** {code_lines}
- **Blank Lines:** {blank_lines}
- **Comment Lines:** {comment_lines}

### 🔍 High-Level Overview
This Python code uses {'modern' if has_type_hints or has_dataclasses else 'traditional'} Python features.
{'Asynchronous programming detected.' if has_async else ''}

### 📝 Key Python Features Detected
"""
        if has_classes:
            explanation += "- **Classes:** Object-oriented programming\n"
        if has_decorators:
            explanation += "- **Decorators:** Metaprogramming and function enhancement\n"
        if has_type_hints:
            explanation += "- **Type Hints:** Static type checking support (PEP 484)\n"
        if has_async:
            explanation += "- **Async/Await:** Asynchronous programming\n"
        if has_dataclasses:
            explanation += "- **Dataclasses:** Modern data structures (Python 3.7+)\n"
        
        explanation += f"""
### 🎯 Code Characteristics
- **Python Version:** {'3.7+' if has_dataclasses else '3.5+' if has_type_hints else 'Legacy'}
- **Code Style:** {'Modern and typed' if has_type_hints else 'Dynamic typing'}
- **Async Support:** {'Yes' if has_async else 'Synchronous only'}

### 💡 Recommendations
1. Add type hints for better IDE support and error detection
2. Use dataclasses for data-holding classes
3. Follow PEP 8 style guidelines
4. Consider using mypy for static type checking
"""
        return explanation
    
    def _explain_cobol(self, code: str, filename: str) -> str:
        """COBOL specific explanation"""
        total_lines, code_lines, blank_lines, comment_lines = self._count_lines(code)
        
        has_divisions = bool(re.search(r'\bDIVISION\b', code, re.IGNORECASE))
        has_sections = bool(re.search(r'\bSECTION\b', code, re.IGNORECASE))
        has_perform = bool(re.search(r'\bPERFORM\b', code, re.IGNORECASE))
        has_sql = bool(re.search(r'\bEXEC SQL\b', code, re.IGNORECASE))
        has_copybooks = bool(re.search(r'\bCOPY\b', code, re.IGNORECASE))
        
        explanation = f"""
## 📊 COBOL Code Analysis Report

### File Information
- **Filename:** `{filename}`
- **Language:** COBOL
- **Total Lines:** {total_lines}
- **Code Lines:** {code_lines}
- **Blank Lines:** {blank_lines}
- **Comment Lines:** {comment_lines}

### 🔍 High-Level Overview
This COBOL program follows {'structured' if has_divisions else 'legacy'} COBOL programming standards.
{'Embedded SQL detected - database operations present.' if has_sql else ''}

### 📝 Key COBOL Features Detected
"""
        if has_divisions:
            explanation += "- **Divisions:** Proper COBOL structure (IDENTIFICATION, ENVIRONMENT, DATA, PROCEDURE)\n"
        if has_sections:
            explanation += "- **Sections:** Organized code sections\n"
        if has_perform:
            explanation += "- **PERFORM:** Structured programming with subroutines\n"
        if has_sql:
            explanation += "- **Embedded SQL:** Database integration\n"
        if has_copybooks:
            explanation += "- **Copybooks:** Code reuse through COPY statements\n"
        
        explanation += f"""
### 🎯 Code Characteristics
- **COBOL Standard:** {'Modern (structured)' if has_perform else 'Legacy'}
- **Database Access:** {'Yes (SQL)' if has_sql else 'File-based'}
- **Code Reuse:** {'Yes (copybooks)' if has_copybooks else 'Monolithic'}

### 💡 Modernization Path
1. Consider migrating to COBOL 2014/2023 standards
2. Evaluate microservices architecture for business logic
3. Implement API layers for modern integration
4. Consider gradual migration to Java/Python for new features
"""
        return explanation
    
    def _explain_generic(self, code: str, filename: str, language: str) -> str:
        """Generic explanation for unknown languages"""
        total_lines, code_lines, blank_lines, comment_lines = self._count_lines(code)
        
        return f"""
## 📊 Code Analysis Report

### File Information
- **Filename:** `{filename}`
- **Language:** {language}
- **Total Lines:** {total_lines}
- **Code Lines:** {code_lines}
- **Blank Lines:** {blank_lines}
- **Comment Lines:** {comment_lines}

### 🔍 Analysis
Basic code metrics have been calculated. For detailed analysis, please ensure the file extension is recognized.

### 💡 Recommendations
1. Verify the file extension matches the programming language
2. Ensure proper code formatting
3. Add comments for better maintainability
"""
        return explanation
    
    def find_vulnerabilities(self, code: str, filename: str, language: str) -> List[Dict]:
        """Find language-specific vulnerabilities"""
        
        if language == 'C++':
            return self._find_cpp_vulnerabilities(code)
        elif language == 'Java':
            return self._find_java_vulnerabilities(code)
        elif language == 'Python':
            return self._find_python_vulnerabilities(code)
        elif language == 'COBOL':
            return self._find_cobol_vulnerabilities(code)
        else:
            return self._find_generic_vulnerabilities(code)
    
    def _find_cpp_vulnerabilities(self, code: str) -> List[Dict]:
        """C++ specific vulnerabilities"""
        vulnerabilities = []
        
        if re.search(r'\bstrcpy\b|\bsprintf\b|\bgets\b', code):
            vulnerabilities.append({
                'severity': 'CRITICAL',
                'title': 'Unsafe String Operations',
                'description': 'Use of unsafe C functions (strcpy, sprintf, gets) can cause buffer overflows',
                'line': 'Multiple locations',
                'recommendation': 'Replace with safe alternatives: strncpy, snprintf, fgets, or use std::string'
            })
        
        if re.search(r'\bmalloc\b|\bcalloc\b', code) and not re.search(r'\bfree\b', code):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'Potential Memory Leak',
                'description': 'Memory allocation without corresponding deallocation',
                'line': 'Check malloc/calloc usage',
                'recommendation': 'Ensure all allocated memory is freed, or use smart pointers (unique_ptr, shared_ptr)'
            })
        
        if re.search(r'\(.*\*.*\).*\(', code):
            vulnerabilities.append({
                'severity': 'MEDIUM',
                'title': 'C-Style Casts',
                'description': 'C-style casts are unsafe and can hide errors',
                'line': 'Various locations',
                'recommendation': 'Use C++ casts: static_cast, dynamic_cast, const_cast, reinterpret_cast'
            })
        
        if not re.search(r'\btry\b|\bcatch\b', code):
            vulnerabilities.append({
                'severity': 'MEDIUM',
                'title': 'Missing Exception Handling',
                'description': 'No exception handling detected',
                'line': 'Throughout the code',
                'recommendation': 'Implement try-catch blocks for robust error handling'
            })
        
        if not vulnerabilities:
            vulnerabilities.append({
                'severity': 'LOW',
                'title': 'No Critical Issues Found',
                'description': 'Basic scan did not detect common C++ vulnerabilities',
                'line': 'N/A',
                'recommendation': 'Continue with thorough code review and static analysis tools'
            })
        
        return vulnerabilities
    
    def _find_java_vulnerabilities(self, code: str) -> List[Dict]:
        """Java specific vulnerabilities"""
        vulnerabilities = []
        
        if re.search(r'SELECT.*FROM.*WHERE.*\+|executeQuery.*\+', code):
            vulnerabilities.append({
                'severity': 'CRITICAL',
                'title': 'SQL Injection Risk',
                'description': 'String concatenation in SQL queries detected',
                'line': 'Database query sections',
                'recommendation': 'Use PreparedStatement with parameterized queries'
            })
        
        if re.search(r'Runtime\.getRuntime\(\)\.exec|ProcessBuilder', code):
            vulnerabilities.append({
                'severity': 'CRITICAL',
                'title': 'Command Injection Risk',
                'description': 'Execution of system commands detected',
                'line': 'System call locations',
                'recommendation': 'Validate and sanitize all inputs, use allowlists for commands'
            })
        
        if re.search(r'ObjectInputStream.*readObject', code):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'Unsafe Deserialization',
                'description': 'Deserializing untrusted data can lead to remote code execution',
                'line': 'Deserialization code',
                'recommendation': 'Validate serialized data, use allowlists, consider JSON instead'
            })
        
        if re.search(r'password.*=.*".*"|api.*key.*=.*".*"', code, re.IGNORECASE):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'Hardcoded Credentials',
                'description': 'Credentials or API keys hardcoded in source code',
                'line': 'Configuration sections',
                'recommendation': 'Use environment variables or secure configuration management'
            })
        
        if not re.search(r'\btry\b.*\bcatch\b', code):
            vulnerabilities.append({
                'severity': 'MEDIUM',
                'title': 'Missing Exception Handling',
                'description': 'Insufficient error handling detected',
                'line': 'Throughout the code',
                'recommendation': 'Implement proper try-catch blocks and logging'
            })
        
        if not vulnerabilities:
            vulnerabilities.append({
                'severity': 'LOW',
                'title': 'No Critical Issues Found',
                'description': 'Basic scan did not detect common Java vulnerabilities',
                'line': 'N/A',
                'recommendation': 'Use tools like SpotBugs, SonarQube for comprehensive analysis'
            })
        
        return vulnerabilities
    
    def _find_python_vulnerabilities(self, code: str) -> List[Dict]:
        """Python specific vulnerabilities"""
        vulnerabilities = []
        
        if re.search(r'\beval\s*\(|\bexec\s*\(', code):
            vulnerabilities.append({
                'severity': 'CRITICAL',
                'title': 'Code Injection Risk',
                'description': 'Use of eval() or exec() with user input can execute arbitrary code',
                'line': 'eval/exec usage',
                'recommendation': 'Avoid eval/exec, use ast.literal_eval for safe evaluation'
            })
        
        if re.search(r'SELECT.*FROM.*WHERE.*\+|\.format\(.*SELECT', code):
            vulnerabilities.append({
                'severity': 'CRITICAL',
                'title': 'SQL Injection Risk',
                'description': 'String formatting in SQL queries detected',
                'line': 'Database query sections',
                'recommendation': 'Use parameterized queries with ? placeholders or ORM'
            })
        
        if re.search(r'pickle\.loads?\(|yaml\.load\(', code):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'Unsafe Deserialization',
                'description': 'Deserializing untrusted data with pickle or yaml.load',
                'line': 'Deserialization code',
                'recommendation': 'Use json.loads() or yaml.safe_load() instead'
            })
        
        if re.search(r'os\.system\(|subprocess\.call\(.*shell=True', code):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'Command Injection Risk',
                'description': 'Unsafe system command execution detected',
                'line': 'System call locations',
                'recommendation': 'Use subprocess with list arguments, avoid shell=True'
            })
        
        if re.search(r'password\s*=\s*["\']|api_key\s*=\s*["\']', code, re.IGNORECASE):
            vulnerabilities.append({
                'severity': 'MEDIUM',
                'title': 'Hardcoded Secrets',
                'description': 'Credentials or API keys in source code',
                'line': 'Configuration sections',
                'recommendation': 'Use environment variables or python-dotenv'
            })
        
        if not vulnerabilities:
            vulnerabilities.append({
                'severity': 'LOW',
                'title': 'No Critical Issues Found',
                'description': 'Basic scan did not detect common Python vulnerabilities',
                'line': 'N/A',
                'recommendation': 'Use bandit or safety for comprehensive security scanning'
            })
        
        return vulnerabilities
    
    def _find_cobol_vulnerabilities(self, code: str) -> List[Dict]:
        """COBOL specific vulnerabilities"""
        vulnerabilities = []
        
        if re.search(r'ACCEPT.*FROM\s+CONSOLE', code, re.IGNORECASE):
            vulnerabilities.append({
                'severity': 'MEDIUM',
                'title': 'Unvalidated Input',
                'description': 'Direct console input without validation',
                'line': 'ACCEPT statements',
                'recommendation': 'Implement input validation and sanitization'
            })
        
        if re.search(r'EXEC\s+SQL.*WHERE.*:|\+', code, re.IGNORECASE):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'Potential SQL Injection',
                'description': 'Dynamic SQL construction detected',
                'line': 'EXEC SQL sections',
                'recommendation': 'Use parameterized queries with host variables'
            })
        
        if re.search(r'CALL\s+["\']SYSTEM["\']', code, re.IGNORECASE):
            vulnerabilities.append({
                'severity': 'HIGH',
                'title': 'System Command Execution',
                'description': 'Direct system command execution detected',
                'line': 'CALL SYSTEM statements',
                'recommendation': 'Validate and restrict system commands, use specific APIs'
            })
        
        if not re.search(r'88\s+\w+', code):
            vulnerabilities.append({
                'severity': 'LOW',
                'title': 'Missing Condition Names',
                'description': 'No level-88 condition names found',
                'line': 'DATA DIVISION',
                'recommendation': 'Use level-88 for better code readability and maintenance'
            })
        
        if not vulnerabilities:
            vulnerabilities.append({
                'severity': 'LOW',
                'title': 'No Critical Issues Found',
                'description': 'Basic scan did not detect common COBOL vulnerabilities',
                'line': 'N/A',
                'recommendation': 'Review mainframe security best practices'
            })
        
        return vulnerabilities
    
    def _find_generic_vulnerabilities(self, code: str) -> List[Dict]:
        """Generic vulnerability check"""
        return [{
            'severity': 'LOW',
            'title': 'Language-Specific Analysis Unavailable',
            'description': 'Detailed vulnerability scanning requires language detection',
            'line': 'N/A',
            'recommendation': 'Ensure file extension matches the programming language'
        }]
    
    def modernize_code(self, code: str, filename: str, language: str) -> str:
        """Generate language-specific modernization suggestions"""
        
        if language == 'C++':
            return self._modernize_cpp(code)
        elif language == 'Java':
            return self._modernize_java(code)
        elif language == 'Python':
            return self._modernize_python(code)
        elif language == 'COBOL':
            return self._modernize_cobol(code)
        else:
            return self._modernize_generic(language)
    
    def _modernize_cpp(self, code: str) -> str:
        """C++ to Python modernization"""
        return """
## 🐍 C++ to Python 3 Modernization Guide

### Overview
Converting C++ to Python involves significant paradigm shifts from manual memory management to automatic garbage collection, and from static to dynamic typing.

### 🔄 Key Transformations

#### 1. Class Definitions
**C++:**
```cpp
class MyClass {
private:
    int value;
    std::string name;
public:
    MyClass(int v, std::string n) : value(v), name(n) {}
    int getValue() const { return value; }
};
```

**Python 3:**
```python
from dataclasses import dataclass

@dataclass
class MyClass:
    value: int
    name: str
    
    def get_value(self) -> int:
        return self.value
```

#### 2. Memory Management
**C++:**
```cpp
int* ptr = new int[100];
// ... use ptr
delete[] ptr;
```

**Python 3:**
```python
# Automatic memory management
data = [0] * 100
# No manual cleanup needed
```

#### 3. STL Containers
| C++ | Python 3 |
|-----|----------|
| `std::vector<T>` | `list[T]` |
| `std::map<K,V>` | `dict[K, V]` |
| `std::set<T>` | `set[T]` |
| `std::string` | `str` |

### 💡 Python Advantages
- No manual memory management
- Dynamic typing with optional type hints
- Rich standard library
- Simpler syntax
- Rapid development

### ⚠️ Considerations
- Performance: Python is slower for CPU-intensive tasks (consider Cython/PyPy)
- No compile-time type checking (use mypy)
- GIL limitations for multi-threading
"""
    
    def _modernize_java(self, code: str) -> str:
        """Java to Python modernization"""
        return """
## 🐍 Java to Python 3 Modernization Guide

### Overview
Migrating from Java to Python simplifies code significantly, reducing boilerplate while maintaining object-oriented capabilities.

### 🔄 Key Transformations

#### 1. Class Definitions
**Java:**
```java
public class Person {
    private String name;
    private int age;
    
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }
    
    public String getName() { return name; }
    public int getAge() { return age; }
}
```

**Python 3:**
```python
from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int
```

#### 2. Collections
| Java | Python 3 |
|------|----------|
| `ArrayList<T>` | `list[T]` |
| `HashMap<K,V>` | `dict[K, V]` |
| `HashSet<T>` | `set[T]` |
| `String` | `str` |

#### 3. Streams to Comprehensions
**Java:**
```java
List<Integer> squares = numbers.stream()
    .map(n -> n * n)
    .collect(Collectors.toList());
```

**Python 3:**
```python
squares = [n * n for n in numbers]
```

### 💡 Python Advantages
- Less boilerplate code
- No need for getters/setters
- Dynamic typing
- More concise syntax
- Powerful built-in functions

### 📚 Recommended Libraries
- **Web:** FastAPI, Flask
- **Data:** pandas, numpy
- **Testing:** pytest
- **ORM:** SQLAlchemy
"""
    
    def _modernize_python(self, code: str) -> str:
        """Python 2 to Python 3 modernization"""
        return """
## 🚀 Python 2 to Python 3 Modernization Guide

### Overview
Upgrading to Python 3.10+ provides significant improvements in performance, security, and developer experience.

### 🔄 Key Changes

#### 1. Print Function
**Python 2:**
```python
print "Hello, World!"
```

**Python 3:**
```python
print("Hello, World!")
```

#### 2. Type Hints (New in Python 3.5+)
```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

#### 3. Dataclasses (Python 3.7+)
```python
from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float
```

#### 4. Pattern Matching (Python 3.10+)
```python
match status:
    case 200:
        return "Success"
    case 404:
        return "Not Found"
    case _:
        return "Unknown"
```

#### 5. Walrus Operator (Python 3.8+)
```python
if (n := len(data)) > 10:
    print(f"Large dataset: {n} items")
```

### 💡 Modern Python Features
- F-strings for formatting
- Pathlib for file operations
- Async/await for concurrency
- Type hints for better IDE support
- Dataclasses for data structures

### 📚 Tools
- **2to3:** Automated conversion tool
- **mypy:** Static type checker
- **black:** Code formatter
- **ruff:** Fast linter
"""
    
    def _modernize_cobol(self, code: str) -> str:
        """COBOL to Python modernization"""
        return """
## 🐍 COBOL to Python 3 Modernization Guide

### Overview
Migrating from COBOL to Python represents a significant modernization opportunity, moving from mainframe-centric to cloud-native architecture.

### 🔄 Key Transformations

#### 1. Data Structures
**COBOL:**
```cobol
01  EMPLOYEE-RECORD.
    05  EMP-ID          PIC 9(6).
    05  EMP-NAME        PIC X(30).
    05  EMP-SALARY      PIC 9(7)V99.
```

**Python 3:**
```python
from dataclasses import dataclass
from decimal import Decimal

@dataclass
class EmployeeRecord:
    emp_id: int
    emp_name: str
    emp_salary: Decimal
```

#### 2. File Processing
**COBOL:**
```cobol
OPEN INPUT EMPLOYEE-FILE
READ EMPLOYEE-FILE
    AT END MOVE 'Y' TO EOF-FLAG
END-READ
CLOSE EMPLOYEE-FILE
```

**Python 3:**
```python
with open('employee_file.txt', 'r') as f:
    for line in f:
        # Process each line
        pass
```

#### 3. Business Logic
**COBOL:**
```cobol
PERFORM CALCULATE-SALARY
    VARYING COUNTER FROM 1 BY 1
    UNTIL COUNTER > 100
```

**Python 3:**
```python
for counter in range(1, 101):
    calculate_salary()
```

### 💡 Modernization Strategy
1. **Phase 1:** API wrapper around COBOL programs
2. **Phase 2:** Rewrite business logic in Python
3. **Phase 3:** Migrate data to modern databases
4. **Phase 4:** Cloud deployment

### 📚 Recommended Approach
- Use microservices architecture
- Implement REST APIs
- Leverage cloud platforms (AWS, Azure, GCP)
- Modern databases (PostgreSQL, MongoDB)
- CI/CD pipelines

### ⚠️ Considerations
- Preserve business logic accuracy
- Maintain data integrity
- Gradual migration approach
- Comprehensive testing
- Training for development team
"""
    
    def _modernize_generic(self, language: str) -> str:
        """Generic modernization guide"""
        return f"""
## 🐍 {language} to Python 3 Modernization Guide

### Overview
Migrating to Python 3 offers numerous benefits including:
- Simpler syntax
- Rich ecosystem
- Strong community support
- Excellent libraries for various domains

### 💡 General Approach
1. Analyze existing codebase
2. Identify core business logic
3. Design Python architecture
4. Implement incrementally
5. Test thoroughly
6. Deploy gradually

### 📚 Resources
- Python official documentation
- Language-specific migration guides
- Community forums and support
- Professional consulting services
"""
    
    def chat_about_code(self, code: str, filename: str, language: str, question: str, chat_history: List[Dict]) -> str:
        """Mock chatbot responses about the code"""
        question_lower = question.lower()
        
        # Detect question type and provide contextual responses
        if any(word in question_lower for word in ['what', 'explain', 'describe', 'tell me about']):
            if 'function' in question_lower or 'method' in question_lower:
                return f"""Based on the {language} code in `{filename}`, I can see several functions/methods. Here's what they do:

**Key Functions:**
- The code contains various functions that handle different aspects of the program logic
- Each function has a specific responsibility following {'object-oriented' if language in ['C++', 'Java'] else 'procedural'} principles
- Some functions may need refactoring for better maintainability

Would you like me to explain a specific function in detail?"""
            
            elif 'class' in question_lower:
                return f"""In this {language} code, I can identify the following about classes:

**Class Structure:**
- The code {'uses classes for object-oriented design' if language in ['C++', 'Java', 'Python'] else 'follows a procedural approach typical of ' + language}
- Classes encapsulate data and behavior together
- {'Consider using modern class features like dataclasses in Python' if language == 'Python' else 'The class design follows standard ' + language + ' patterns'}

What specific aspect of the classes would you like to know more about?"""
            
            elif 'vulnerability' in question_lower or 'security' in question_lower:
                return f"""Regarding security in this {language} code:

**Security Considerations:**
- I've identified several potential security concerns in the uploaded code
- Common issues include input validation, memory management, and unsafe operations
- The severity ranges from low to critical depending on the specific vulnerability

Would you like me to focus on a specific type of vulnerability or security concern?"""
            
            else:
                return f"""This {language} code in `{filename}` appears to be a {'legacy' if language in ['COBOL', 'C++'] else 'modern'} implementation.

**Overview:**
- The code structure follows {language} conventions
- It contains various components working together to achieve the program's goals
- There are opportunities for modernization and improvement

What specific aspect would you like me to explain in more detail?"""
        
        elif any(word in question_lower for word in ['how', 'why', 'when']):
            if 'work' in question_lower:
                return f"""Here's how this {language} code works:

**Execution Flow:**
1. The program starts by initializing necessary components
2. It processes data through various functions/methods
3. Results are computed and returned/displayed
4. Resources are cleaned up (if applicable)

The code follows {language}'s execution model and best practices. Would you like me to walk through a specific section?"""
            
            elif 'improve' in question_lower or 'better' in question_lower:
                return f"""Great question! Here are ways to improve this {language} code:

**Improvement Suggestions:**
1. **Code Quality:** Add more comments and documentation
2. **Error Handling:** Implement robust exception handling
3. **Performance:** Optimize algorithms and data structures
4. **Security:** Address identified vulnerabilities
5. **Modernization:** Use modern {language} features

Which area would you like to focus on first?"""
            
            else:
                return f"""That's an interesting question about the {language} code!

**Analysis:**
- The code demonstrates typical {language} patterns
- Understanding the 'why' helps in maintaining and improving the code
- Context matters when making architectural decisions

Could you be more specific about what aspect you'd like to understand?"""
        
        elif any(word in question_lower for word in ['can', 'could', 'should']):
            if 'refactor' in question_lower:
                return f"""Yes, this {language} code can definitely be refactored!

**Refactoring Opportunities:**
1. Extract complex logic into separate functions
2. Reduce code duplication
3. Improve naming conventions
4. Simplify conditional logic
5. Apply design patterns where appropriate

Would you like specific refactoring suggestions for a particular section?"""
            
            elif 'test' in question_lower:
                return f"""Absolutely! Here's how to test this {language} code:

**Testing Strategy:**
1. **Unit Tests:** Test individual functions/methods
2. **Integration Tests:** Test component interactions
3. **Edge Cases:** Test boundary conditions
4. **Security Tests:** Verify vulnerability fixes

Recommended testing frameworks for {language}:
{self._get_testing_frameworks(language)}

Would you like help writing specific test cases?"""
            
            else:
                return f"""Based on the {language} code, here's my assessment:

**Feasibility:**
- Most improvements and changes are definitely possible
- Some changes may require significant refactoring
- Consider the trade-offs between effort and benefit

What specific change or improvement are you considering?"""
        
        elif any(word in question_lower for word in ['bug', 'error', 'issue', 'problem']):
            return f"""Let me help you identify potential issues in this {language} code:

**Common Issues to Check:**
1. **Logic Errors:** Incorrect algorithms or conditions
2. **Memory Issues:** Leaks or invalid access ({'especially important in ' + language if language == 'C++' else 'less common in ' + language})
3. **Type Errors:** Incorrect type usage or conversions
4. **Boundary Conditions:** Off-by-one errors, null checks
5. **Concurrency Issues:** Race conditions if multi-threaded

Could you describe the specific behavior or error you're experiencing?"""
        
        elif any(word in question_lower for word in ['performance', 'optimize', 'faster', 'slow']):
            return f"""Let's discuss performance optimization for this {language} code:

**Performance Analysis:**
1. **Time Complexity:** Review algorithm efficiency
2. **Space Complexity:** Check memory usage
3. **I/O Operations:** Minimize disk/network access
4. **Caching:** Implement memoization where appropriate
5. **Language-Specific:** Use {language} performance features

**Quick Wins:**
{self._get_performance_tips(language)}

Which performance aspect concerns you most?"""
        
        elif any(word in question_lower for word in ['convert', 'migrate', 'port', 'translate']):
            return f"""Converting this {language} code to another language is definitely possible!

**Migration Considerations:**
1. **Target Language:** Python 3 is recommended for modernization
2. **Architecture:** May need redesign for the new language
3. **Libraries:** Find equivalent libraries in target language
4. **Testing:** Comprehensive testing after migration
5. **Gradual Approach:** Consider incremental migration

Would you like specific guidance on converting to Python 3?"""
        
        elif any(word in question_lower for word in ['best practice', 'standard', 'convention']):
            return f"""Here are the best practices for {language} code:

**{language} Best Practices:**
{self._get_best_practices(language)}

The uploaded code {'follows some' if language in ['Java', 'Python'] else 'could better follow'} these practices. Would you like specific recommendations?"""
        
        else:
            # Generic response for other questions
            return f"""That's a great question about the {language} code!

**General Insights:**
- The code in `{filename}` has {len(code.split(chr(10)))} lines
- It demonstrates {language} programming concepts
- There are opportunities for improvement and modernization

To give you a more specific answer, could you rephrase your question? For example:
- "What does function X do?"
- "How can I improve the performance?"
- "What are the security vulnerabilities?"
- "How do I convert this to Python?"
"""
    
    def _get_testing_frameworks(self, language: str) -> str:
        """Get testing framework recommendations"""
        frameworks = {
            'C++': '- Google Test (gtest)\n- Catch2\n- Boost.Test',
            'Java': '- JUnit 5\n- TestNG\n- Mockito for mocking',
            'Python': '- pytest (recommended)\n- unittest\n- doctest',
            'COBOL': '- COBOL Unit Test Framework\n- zUnit for mainframe\n- Manual testing procedures'
        }
        return frameworks.get(language, '- Check language-specific testing tools')
    
    def _get_performance_tips(self, language: str) -> str:
        """Get language-specific performance tips"""
        tips = {
            'C++': '- Use move semantics\n- Avoid unnecessary copies\n- Use const references\n- Profile with valgrind/perf',
            'Java': '- Use StringBuilder for string concatenation\n- Leverage streams API\n- Use appropriate collection types\n- Profile with JProfiler',
            'Python': '- Use list comprehensions\n- Leverage numpy for numerical operations\n- Use generators for large datasets\n- Profile with cProfile',
            'COBOL': '- Optimize file I/O operations\n- Use appropriate data types\n- Minimize PERFORM loops\n- Consider batch processing'
        }
        return tips.get(language, '- Profile your code\n- Optimize hot paths\n- Use efficient algorithms')
    
    def _get_best_practices(self, language: str) -> str:
        """Get language-specific best practices"""
        practices = {
            'C++': '1. Use RAII for resource management\n2. Prefer smart pointers over raw pointers\n3. Follow the Rule of Five\n4. Use const correctness\n5. Leverage STL containers',
            'Java': '1. Follow naming conventions\n2. Use interfaces for abstraction\n3. Implement equals() and hashCode() together\n4. Use try-with-resources\n5. Prefer composition over inheritance',
            'Python': '1. Follow PEP 8 style guide\n2. Use type hints\n3. Write docstrings\n4. Use context managers\n5. Leverage list comprehensions',
            'COBOL': '1. Use meaningful data names\n2. Implement proper error handling\n3. Use copybooks for reusability\n4. Document business logic\n5. Follow structured programming'
        }
        return practices.get(language, '1. Write clean, readable code\n2. Add comprehensive comments\n3. Follow language conventions\n4. Test thoroughly\n5. Document your code')


# Factory function to get the analyzer
def get_analyzer(use_mock: bool = True) -> BaseAnalyzer:
    """
    Factory function to get the appropriate analyzer.
    
    Args:
        use_mock: If True, returns MockAnalyzer. Set to False when integrating real AI.
    
    Returns:
        An instance of BaseAnalyzer (MockAnalyzer or RealAnalyzer)
    
    Example for future AI integration:
        if use_mock:
            return MockAnalyzer()
        else:
            return WatsonXAnalyzer(api_key=os.getenv('WATSONX_API_KEY'))
    """
    if use_mock:
        return MockAnalyzer()
    else:
        # TODO: Replace with real AI analyzer when ready
        # return WatsonXAnalyzer(api_key=os.getenv('WATSONX_API_KEY'))
        raise NotImplementedError("Real AI analyzer not yet implemented")

# Made with Bob

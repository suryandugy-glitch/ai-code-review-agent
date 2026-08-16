# 🤖 AI Code Review Agent System

A sophisticated multi-agent system that performs intelligent code reviews, security analysis, and generates comprehensive documentation using AI agents.

## 🌟 Features

- **Multi-Agent Architecture**: Specialized agents for different review aspects
  - Security Agent: Identifies vulnerabilities and security issues
  - Performance Agent: Analyzes code efficiency and optimization opportunities
  - Best Practices Agent: Ensures code quality and adherence to standards
  - Documentation Agent: Generates comprehensive documentation

- **Intelligent Analysis**: Uses Claude AI for deep code understanding
- **Multi-Language Support**: Python, JavaScript, TypeScript, Java, Go, and more
- **Actionable Feedback**: Provides specific, contextual recommendations
- **Report Generation**: Creates detailed HTML and Markdown reports
- **CI/CD Integration**: Works with GitHub Actions, GitLab CI, and more

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/chakrabortydisha841-tech/ai-code-review-agent.git
cd ai-code-review-agent

# Install dependencies
pip install -r requirements.txt

# Set up your API key
export ANTHROPIC_API_KEY='your-api-key-here'
```

### Usage

```bash
# Review a single file
python main.py review --file path/to/code.py

# Review an entire directory
python main.py review --directory ./src

# Generate documentation
python main.py document --directory ./src --output ./docs

# Run security scan
python main.py security --directory ./src
```

## 📋 Requirements

- Python 3.8+
- Anthropic API key (Claude)
- Git (for repository analysis)

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│      Orchestrator Agent             │
│  (Coordinates all agents)           │
└────────────┬────────────────────────┘
             │
     ┌───────┴───────┐
     │               │
┌────▼────┐    ┌────▼────┐
│Security │    │  Perf   │
│ Agent   │    │ Agent   │
└────┬────┘    └────┬────┘
     │               │
┌────▼────┐    ┌────▼────┐
│  Best   │    │  Docs   │
│Practice │    │ Agent   │
└─────────┘    └─────────┘
```

## 🎯 Use Cases

1. **Pre-commit Reviews**: Catch issues before they reach production
2. **Pull Request Analysis**: Automated PR reviews with detailed feedback
3. **Legacy Code Audit**: Understand and improve old codebases
4. **Security Scanning**: Identify vulnerabilities and security risks
5. **Documentation Generation**: Auto-generate comprehensive docs

## 📊 Example Output

```
🔍 Code Review Results for: app.py
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔒 Security Issues: 2
⚡ Performance Issues: 1
📝 Best Practice Violations: 3
📚 Documentation Gaps: 5

Top Issues:
1. [HIGH] SQL Injection vulnerability at line 45
2. [MEDIUM] Inefficient loop at line 78
3. [LOW] Missing error handling at line 102
```

## 🛠️ Configuration

Create a `config.yaml` file:

```yaml
agents:
  security:
    enabled: true
    severity_threshold: "medium"
  
  performance:
    enabled: true
    min_complexity: 5
  
  documentation:
    format: "markdown"
    include_examples: true

output:
  format: "html"
  verbose: true
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - see LICENSE file for details

## 👤 Author

Created by [Disha Chakraborty](https://github.com/chakrabortydisha841-tech)

## 🏆 Hackathon Project

This project was built to showcase the power of multi-agent AI systems for code analysis and improvement.

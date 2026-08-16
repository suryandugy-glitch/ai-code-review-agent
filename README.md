# 🤖 AI Code Review Agent System

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Powered by Claude](https://img.shields.io/badge/Powered%20by-Claude%20AI-blueviolet)](https://www.anthropic.com/)

A sophisticated multi-agent AI system that performs intelligent code reviews using specialized AI agents. Built for hackathons, production-ready for real projects.

![AI Code Review Banner](https://via.placeholder.com/1200x400/667eea/ffffff?text=AI+Code+Review+Agent+System)

## 🚀 One-Click Deploy & Run

[![Open in Gitpod](https://gitpod.io/button/open-in-gitpod.svg)](https://gitpod.io/#https://github.com/chakrabortydisha841-tech/ai-code-review-agent)
[![Run on Repl.it](https://repl.it/badge/github/chakrabortydisha841-tech/ai-code-review-agent)](https://repl.it/github/chakrabortydisha841-tech/ai-code-review-agent)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=chakrabortydisha841-tech/ai-code-review-agent)
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/new?template=https://github.com/chakrabortydisha841-tech/ai-code-review-agent)

**🎯 No setup required!** Click any button above to run the agent instantly in the cloud.

## ✨ Features

### 🔒 Security Agent
- SQL injection detection
- XSS vulnerability scanning
- Hardcoded secrets detection
- Authentication/authorization issues
- Insecure cryptography patterns

### ⚡ Performance Agent
- Algorithmic complexity analysis (Big O)
- Memory leak detection
- Inefficient loop identification
- Database query optimization
- Caching opportunities

### 📝 Best Practices Agent
- Code smell detection
- Design pattern violations
- Error handling gaps
- Naming convention checks
- Code maintainability scoring

### 📚 Documentation Agent
- Missing docstring detection
- API documentation generation
- Code explanation
- Usage example creation

## 🚀 Quick Start

### Option 1: One-Click Cloud Deploy (Recommended) ⚡

Click any badge above to instantly run in the cloud:
- **Gitpod**: Full IDE in browser, auto-installs dependencies
- **Repl.it**: Simple online Python environment  
- **GitHub Codespaces**: VS Code in the cloud (requires GitHub account)
- **Railway**: Deploy as a service

Just set your `ANTHROPIC_API_KEY` in the environment variables and you're ready!

### Option 2: Docker (No Python Setup) 🐳

```bash
docker-compose up
```

Set your API key in `.env` file:
```
ANTHROPIC_API_KEY=your-api-key-here
```

### Option 3: Local Installation

```bash
git clone https://github.com/chakrabortydisha841-tech/ai-code-review-agent.git
cd ai-code-review-agent
pip install -r requirements.txt
```

### Set Up API Key

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

Get your API key at: https://console.anthropic.com

### Run Your First Review

```bash
# Review a single file
python main.py review --file examples/vulnerable_code.py

# Review entire directory
python main.py review --directory ./src --output report.html

# Generate documentation
python main.py document --directory ./src --output ./docs

# Security-focused scan
python main.py security --directory ./src
```

## 📊 Example Output

```
🔍 Code Review Results for: vulnerable_code.py
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔒 Security Issues: 6
⚡ Performance Issues: 2
📝 Best Practice Violations: 8
📚 Documentation Gaps: 5

Top Issues:
1. [HIGH] SQL Injection vulnerability at line 15
   💡 Use parameterized queries
   
2. [HIGH] Hardcoded credentials at lines 35-36
   💡 Move to environment variables
   
3. [MEDIUM] O(n²) complexity at line 24
   💡 Use set intersection instead
```

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│      Orchestrator Agent             │
│  (Coordinates all agents)           │
└────────────┬────────────────────────┘
             │
     ┌───────┴────────┬──────────┬─────────┐
     │                │          │         │
┌────▼────┐    ┌─────▼───┐ ┌────▼────┐ ┌──▼─────┐
│Security │    │  Perf   │ │  Best   │ │  Docs  │
│ Agent   │    │ Agent   │ │Practice │ │ Agent  │
└─────────┘    └─────────┘ └─────────┘ └────────┘
```

## 🎯 Use Cases

- **Pre-commit Reviews**: Catch issues before they reach the repo
- **Pull Request Analysis**: Automated PR reviews with detailed feedback
- **Legacy Code Audit**: Understand and improve old codebases
- **Security Scanning**: Identify vulnerabilities and compliance issues
- **Documentation Generation**: Auto-generate comprehensive docs
- **CI/CD Integration**: Automated quality gates in your pipeline

## 🔧 Configuration

Create a `config.yaml`:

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

## 🤖 CI/CD Integration

### GitHub Actions

```yaml
- name: AI Code Review
  env:
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
  run: |
    python main.py review --directory . --output review-report.html
```

See `.github/workflows/code-review.yml` for complete example.

## 📈 Roadmap

- [ ] VSCode extension
- [ ] Custom agent builder
- [ ] Team collaboration features
- [ ] Integration with Jira/Linear
- [ ] Real-time analysis
- [ ] Multi-language support expansion
- [ ] Self-learning from codebase patterns

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Disha Chakraborty**
- GitHub: [@chakrabortydisha841-tech](https://github.com/chakrabortydisha841-tech)

## 🙏 Acknowledgments

- Powered by [Anthropic's Claude AI](https://www.anthropic.com/)
- Built with modern Python and asyncio
- Inspired by the need for intelligent code review automation

## 🏆 Hackathon Project

This project was created to showcase the power of multi-agent AI systems for solving real-world development problems. It demonstrates:

- **Advanced AI Architecture**: Multi-agent coordination and specialization
- **Practical Value**: Solves actual pain points in software development
- **Production Ready**: Complete with tests, docs, and CI/CD
- **Scalable Design**: Can handle small projects to large codebases
- **Modern Technology**: Uses Claude 5, the latest in AI capabilities

---

<div align="center">

**⭐ Star this repo if you find it useful!**

Made with ❤️ and 🤖 AI

</div>

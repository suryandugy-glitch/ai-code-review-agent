# Quick Start Guide

## Installation

1. Clone the repository:
```bash
git clone https://github.com/chakrabortydisha841-tech/ai-code-review-agent.git
cd ai-code-review-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

## Basic Usage

### Review a single file
```bash
python main.py review --file examples/vulnerable_code.py
```

### Review entire project
```bash
python main.py review --directory ./src --output review-report.html
```

### Generate documentation
```bash
python main.py document --directory ./src --output ./docs
```

### Run security scan
```bash
python main.py security --directory ./src --output security-report.html
```

## Example Outputs

After running a review, you'll get:
- **HTML Report**: Beautiful, interactive report with all findings
- **Markdown Report**: Text-based report for documentation
- **JSON Report**: Machine-readable format for CI/CD integration

## Testing the Agent

Try it on the example files:

```bash
# Test on vulnerable code (should find many issues)
python main.py review --file examples/vulnerable_code.py

# Test on good code (should find few/no issues)
python main.py review --file examples/good_code.py
```

## Configuration

Create a `config.yaml` to customize agent behavior:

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

## Tips for Hackathon Demo

1. **Show the multi-agent architecture** - explain how each agent specializes
2. **Demo on real code** - use the vulnerable_code.py example
3. **Highlight the beautiful reports** - open the HTML output
4. **Show CI/CD integration potential** - mention GitHub Actions
5. **Emphasize AI-powered insights** - not just static analysis

## Common Issues

**API Key Error**: Make sure your ANTHROPIC_API_KEY is set correctly
**Import Errors**: Ensure all dependencies are installed via pip
**Permission Errors**: Run with appropriate file permissions

## Next Steps

- Integrate with GitHub Actions for automated PR reviews
- Add support for more programming languages
- Create custom agents for your specific needs
- Deploy as a web service with API endpoints

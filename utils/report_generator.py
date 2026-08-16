"""Report Generation Utilities"""

import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime


class ReportGenerator:
    """Generates reports in various formats"""

    @staticmethod
    def generate_report(results: List[Dict[str, Any]], output_path: str, format: str = 'html'):
        """Generate a comprehensive review report"""
        if format == 'html':
            ReportGenerator._generate_html_report(results, output_path)
        elif format == 'markdown':
            ReportGenerator._generate_markdown_report(results, output_path)
        elif format == 'json':
            ReportGenerator._generate_json_report(results, output_path)
        else:
            raise ValueError(f"Unknown format: {format}")

    @staticmethod
    def _generate_html_report(results: List[Dict[str, Any]], output_path: str):
        """Generate HTML report"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Code Review Report</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
               background: #f5f7fa; color: #2c3e50; line-height: 1.6; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 40px 20px;
                 border-radius: 10px; margin-bottom: 30px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.1); }
        h1 { font-size: 2.5em; margin-bottom: 10px; }
        .timestamp { opacity: 0.9; font-size: 0.9em; }
        .summary { background: white; padding: 30px; border-radius: 10px; margin-bottom: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.05); }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-top: 20px; }
        .stat-card { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px;
                     border-radius: 8px; text-align: center; }
        .stat-number { font-size: 2.5em; font-weight: bold; margin-bottom: 5px; }
        .stat-label { opacity: 0.9; font-size: 0.9em; }
        .file-review { background: white; padding: 25px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 10px rgba(0,0,0,0.05); }
        .file-header { border-bottom: 2px solid #e0e0e0; padding-bottom: 15px; margin-bottom: 20px; }
        .file-path { font-size: 1.2em; font-weight: bold; color: #667eea; font-family: 'Courier New', monospace; }
        .agent-section { margin: 20px 0; padding: 20px; background: #f8f9fa; border-radius: 8px; border-left: 4px solid #667eea; }
        .agent-title { font-size: 1.1em; font-weight: bold; color: #667eea; margin-bottom: 15px; }
        .issue { padding: 15px; margin: 10px 0; border-radius: 6px; border-left: 4px solid; }
        .issue.HIGH { background: #fee; border-color: #e53e3e; }
        .issue.MEDIUM { background: #fef5e7; border-color: #f39c12; }
        .issue.LOW { background: #e8f4fd; border-color: #3498db; }
        .severity { display: inline-block; padding: 4px 12px; border-radius: 4px; font-size: 0.85em; font-weight: bold;
                    margin-right: 10px; color: white; }
        .severity.HIGH { background: #e53e3e; }
        .severity.MEDIUM { background: #f39c12; }
        .severity.LOW { background: #3498db; }
        .issue-title { font-weight: 600; margin: 5px 0; }
        .issue-description { color: #555; margin: 5px 0; }
        .issue-fix { background: white; padding: 10px; border-radius: 4px; margin-top: 10px; font-size: 0.9em;
                     border: 1px solid #ddd; }
        .score-badge { display: inline-block; padding: 8px 16px; border-radius: 20px; font-weight: bold;
                       background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        footer { text-align: center; margin-top: 40px; padding: 20px; color: #7f8c8d; }
        .no-issues { text-align: center; padding: 20px; color: #27ae60; font-weight: 500; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🤖 AI Code Review Report</h1>
            <p class="timestamp">Generated on """ + datetime.now().strftime("%B %d, %Y at %H:%M:%S") + """</p>
        </header>

        <div class="summary">
            <h2>📊 Summary</h2>
            <div class="stats">
"""

        # Calculate statistics
        total_files = len(results)
        total_issues = 0
        high_severity = 0
        medium_severity = 0
        low_severity = 0

        for result in results:
            for agent_name, agent_result in result.get('reviews', {}).items():
                issues = agent_result.get('issues', [])
                total_issues += len(issues)
                for issue in issues:
                    severity = issue.get('severity', 'LOW')
                    if severity == 'HIGH':
                        high_severity += 1
                    elif severity == 'MEDIUM':
                        medium_severity += 1
                    else:
                        low_severity += 1

        html += f"""
                <div class="stat-card">
                    <div class="stat-number">{total_files}</div>
                    <div class="stat-label">Files Reviewed</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{total_issues}</div>
                    <div class="stat-label">Total Issues</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{high_severity}</div>
                    <div class="stat-label">High Severity</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{medium_severity + low_severity}</div>
                    <div class="stat-label">Medium/Low</div>
                </div>
            </div>
        </div>
"""

        # File reviews
        for result in results:
            file_path = result.get('file', 'Unknown')
            html += f"""
        <div class="file-review">
            <div class="file-header">
                <div class="file-path">📄 {file_path}</div>
            </div>
"""

            for agent_name, agent_result in result.get('reviews', {}).items():
                html += f"""
            <div class="agent-section">
                <div class="agent-title">🔍 {agent_name.replace('_', ' ').title()} Analysis</div>
"""

                issues = agent_result.get('issues', [])
                if issues:
                    for issue in issues:
                        severity = issue.get('severity', 'LOW')
                        line = issue.get('line', 'N/A')
                        description = issue.get('description', 'No description')
                        fix = issue.get('fix') or issue.get('recommendation') or issue.get('optimization', '')

                        html += f"""
                <div class="issue {severity}">
                    <div>
                        <span class="severity {severity}">{severity}</span>
                        <span style="color: #666;">Line {line}</span>
                    </div>
                    <div class="issue-title">{issue.get('type', issue.get('category', 'Issue'))}</div>
                    <div class="issue-description">{description}</div>
"""
                        if fix:
                            html += f"""
                    <div class="issue-fix"><strong>💡 Recommendation:</strong> {fix}</div>
"""
                        html += """
                </div>
"""
                else:
                    html += """
                <div class="no-issues">✅ No issues found</div>
"""

                # Add scores if available
                scores = []
                for key in ['overall_security_score', 'overall_performance_score', 'code_quality_score', 'maintainability_score', 'documentation_score']:
                    if key in agent_result:
                        label = key.replace('_', ' ').title().replace('Overall ', '')
                        scores.append(f"{label}: <span class='score-badge'>{agent_result[key]}/100</span>")

                if scores:
                    html += "<div style='margin-top: 15px;'>" + " &nbsp; ".join(scores) + "</div>"

                html += """
            </div>
"""

            html += """
        </div>
"""

        html += """
        <footer>
            <p>🚀 Generated by AI Code Review Agent System</p>
            <p style="font-size: 0.9em; margin-top: 10px;">Powered by Claude AI</p>
        </footer>
    </div>
</body>
</html>
"""

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

    @staticmethod
    def _generate_markdown_report(results: List[Dict[str, Any]], output_path: str):
        """Generate Markdown report"""
        md = f"""# 🤖 AI Code Review Report

**Generated:** {datetime.now().strftime("%B %d, %Y at %H:%M:%S")}

---

## 📊 Summary

"""

        total_files = len(results)
        total_issues = sum(
            len(agent_result.get('issues', []))
            for result in results
            for agent_result in result.get('reviews', {}).values()
        )

        md += f"- **Files Reviewed:** {total_files}\n"
        md += f"- **Total Issues:** {total_issues}\n\n"
        md += "---\n\n"

        for result in results:
            file_path = result.get('file', 'Unknown')
            md += f"## 📄 {file_path}\n\n"

            for agent_name, agent_result in result.get('reviews', {}).items():
                md += f"### 🔍 {agent_name.replace('_', ' ').title()}\n\n"

                issues = agent_result.get('issues', [])
                if issues:
                    for issue in issues:
                        severity = issue.get('severity', 'LOW')
                        line = issue.get('line', 'N/A')
                        description = issue.get('description', 'No description')
                        fix = issue.get('fix') or issue.get('recommendation', '')

                        md += f"**[{severity}]** Line {line}: {description}\n"
                        if fix:
                            md += f"  - 💡 {fix}\n"
                        md += "\n"
                else:
                    md += "✅ No issues found\n\n"

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md)

    @staticmethod
    def _generate_json_report(results: List[Dict[str, Any]], output_path: str):
        """Generate JSON report"""
        report = {
            'generated_at': datetime.now().isoformat(),
            'total_files': len(results),
            'results': results
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)

    @staticmethod
    def generate_security_report(vulnerabilities: List[Dict[str, Any]], output_path: str):
        """Generate focused security report"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Security Scan Report</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; background: #f5f5f5; }
        h1 { color: #c0392b; }
        .vuln { background: white; padding: 20px; margin: 15px 0; border-left: 4px solid #e74c3c; border-radius: 5px; }
        .HIGH { border-color: #e74c3c; }
        .MEDIUM { border-color: #f39c12; }
        .LOW { border-color: #3498db; }
    </style>
</head>
<body>
    <h1>🔒 Security Scan Report</h1>
    <p><strong>Generated:</strong> """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
"""

        for vuln_file in vulnerabilities:
            file_path = vuln_file['file']
            html += f"<h2>📄 {file_path}</h2>"

            for issue in vuln_file['issues']:
                severity = issue.get('severity', 'LOW')
                html += f"""<div class="vuln {severity}">
    <h3>[{severity}] {issue.get('type', 'Security Issue')}</h3>
    <p><strong>Line:</strong> {issue.get('line', 'N/A')}</p>
    <p>{issue.get('description', '')}</p>
    <p><strong>Impact:</strong> {issue.get('impact', '')}</p>
    <p><strong>Fix:</strong> {issue.get('fix', '')}</p>
</div>"""

        html += "</body></html>"

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

    @staticmethod
    def generate_documentation_site(docs: List[Dict[str, Any]], output_dir: Path):
        """Generate documentation site"""
        output_dir.mkdir(parents=True, exist_ok=True)

        # Create index
        index_html = """<!DOCTYPE html>
<html><head><title>Code Documentation</title></head>
<body><h1>📚 Code Documentation</h1><ul>"""

        for i, doc in enumerate(docs):
            file_name = f"doc_{i}.html"
            index_html += f"<li><a href='{file_name}'>{doc['file']}</a></li>"

            # Create individual doc page
            doc_html = f"""<!DOCTYPE html>
<html><head><title>{doc['file']}</title></head>
<body><h1>{doc['file']}</h1>
<div>{doc['documentation']}</div>
<p><a href='index.html'>Back to Index</a></p>
</body></html>"""

            with open(output_dir / file_name, 'w', encoding='utf-8') as f:
                f.write(doc_html)

        index_html += "</ul></body></html>"

        with open(output_dir / 'index.html', 'w', encoding='utf-8') as f:
            f.write(index_html)

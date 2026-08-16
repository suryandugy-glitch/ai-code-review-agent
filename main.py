#!/usr/bin/env python3
"""
AI Code Review Agent System
Multi-agent system for intelligent code review and analysis
"""

import os
import sys
import argparse
from pathlib import Path
from typing import List, Dict, Any
import anthropic
from agents.orchestrator import OrchestratorAgent
from agents.security_agent import SecurityAgent
from agents.performance_agent import PerformanceAgent
from agents.bestpractice_agent import BestPracticeAgent
from agents.documentation_agent import DocumentationAgent
from utils.file_analyzer import FileAnalyzer
from utils.report_generator import ReportGenerator


class CodeReviewSystem:
    """Main system orchestrating all AI agents"""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment")

        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.orchestrator = OrchestratorAgent(self.client)
        self.agents = {
            'security': SecurityAgent(self.client),
            'performance': PerformanceAgent(self.client),
            'bestpractice': BestPracticeAgent(self.client),
            'documentation': DocumentationAgent(self.client)
        }

    def review_file(self, file_path: str) -> Dict[str, Any]:
        """Review a single file"""
        print(f"🔍 Analyzing {file_path}...")

        with open(file_path, 'r', encoding='utf-8') as f:
            code_content = f.read()

        # Get file metadata
        file_info = FileAnalyzer.analyze_file(file_path, code_content)

        # Orchestrator decides which agents to use
        agent_plan = self.orchestrator.create_review_plan(file_info)

        results = {
            'file': file_path,
            'file_info': file_info,
            'reviews': {}
        }

        # Execute each agent
        for agent_name in agent_plan['agents']:
            if agent_name in self.agents:
                print(f"  ⚙️  Running {agent_name} agent...")
                agent_result = self.agents[agent_name].analyze(code_content, file_info)
                results['reviews'][agent_name] = agent_result

        return results

    def review_directory(self, directory: str, recursive: bool = True) -> List[Dict[str, Any]]:
        """Review all code files in a directory"""
        print(f"📂 Scanning directory: {directory}")

        path = Path(directory)
        code_files = FileAnalyzer.find_code_files(path, recursive)

        print(f"Found {len(code_files)} code files")

        all_results = []
        for file_path in code_files:
            try:
                result = self.review_file(str(file_path))
                all_results.append(result)
            except Exception as e:
                print(f"❌ Error analyzing {file_path}: {e}")

        return all_results

    def generate_documentation(self, directory: str, output_dir: str):
        """Generate documentation for a codebase"""
        print(f"📚 Generating documentation for {directory}")

        path = Path(directory)
        code_files = FileAnalyzer.find_code_files(path, recursive=True)

        doc_agent = self.agents['documentation']
        docs = []

        for file_path in code_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                code_content = f.read()

            file_info = FileAnalyzer.analyze_file(str(file_path), code_content)
            doc = doc_agent.generate_documentation(code_content, file_info)
            docs.append({
                'file': str(file_path),
                'documentation': doc
            })

        # Save documentation
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        ReportGenerator.generate_documentation_site(docs, output_path)
        print(f"✅ Documentation generated in {output_dir}")

    def security_scan(self, directory: str) -> List[Dict[str, Any]]:
        """Run focused security scan"""
        print(f"🔒 Running security scan on {directory}")

        path = Path(directory)
        code_files = FileAnalyzer.find_code_files(path, recursive=True)

        security_agent = self.agents['security']
        vulnerabilities = []

        for file_path in code_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                code_content = f.read()

            file_info = FileAnalyzer.analyze_file(str(file_path), code_content)
            result = security_agent.analyze(code_content, file_info)

            if result.get('issues'):
                vulnerabilities.append({
                    'file': str(file_path),
                    'issues': result['issues']
                })

        return vulnerabilities


def main():
    parser = argparse.ArgumentParser(
        description='AI Code Review Agent System',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Review command
    review_parser = subparsers.add_parser('review', help='Review code')
    review_parser.add_argument('--file', help='Single file to review')
    review_parser.add_argument('--directory', help='Directory to review')
    review_parser.add_argument('--output', default='report.html', help='Output report file')
    review_parser.add_argument('--format', choices=['html', 'markdown', 'json'], default='html')

    # Document command
    doc_parser = subparsers.add_parser('document', help='Generate documentation')
    doc_parser.add_argument('--directory', required=True, help='Directory to document')
    doc_parser.add_argument('--output', default='./docs', help='Output directory')

    # Security command
    security_parser = subparsers.add_parser('security', help='Run security scan')
    security_parser.add_argument('--directory', required=True, help='Directory to scan')
    security_parser.add_argument('--output', default='security-report.html', help='Output file')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        system = CodeReviewSystem()

        if args.command == 'review':
            if args.file:
                results = [system.review_file(args.file)]
            elif args.directory:
                results = system.review_directory(args.directory)
            else:
                print("❌ Please specify --file or --directory")
                return

            # Generate report
            ReportGenerator.generate_report(results, args.output, args.format)
            print(f"\n✅ Review complete! Report saved to {args.output}")

        elif args.command == 'document':
            system.generate_documentation(args.directory, args.output)

        elif args.command == 'security':
            vulnerabilities = system.security_scan(args.directory)
            ReportGenerator.generate_security_report(vulnerabilities, args.output)
            print(f"\n✅ Security scan complete! Report saved to {args.output}")

            # Print summary
            total_issues = sum(len(v['issues']) for v in vulnerabilities)
            print(f"\n📊 Found {total_issues} security issues across {len(vulnerabilities)} files")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()

"""Orchestrator Agent - Coordinates other agents"""

from typing import Dict, Any, List
from .base_agent import BaseAgent


class OrchestratorAgent(BaseAgent):
    """Orchestrates the review process across multiple agents"""

    def get_system_prompt(self) -> str:
        return """You are an orchestrator agent that analyzes code files and determines which
specialized agents should review them. You have access to:

- Security Agent: Identifies security vulnerabilities, injection risks, auth issues
- Performance Agent: Analyzes algorithmic complexity, memory usage, optimization opportunities
- Best Practice Agent: Checks code quality, design patterns, maintainability
- Documentation Agent: Generates and reviews documentation

Based on the file type, size, and initial analysis, recommend which agents should review the code.
Return your analysis in a structured format."""

    def create_review_plan(self, file_info: Dict[str, Any]) -> Dict[str, List[str]]:
        """Determine which agents should review this file"""

        language = file_info.get('language', '').lower()
        loc = file_info.get('loc', 0)

        # Default plan - all agents for thorough review
        agents = ['security', 'performance', 'bestpractice', 'documentation']

        # Adjust based on file characteristics
        if loc < 50:
            # Small files might not need performance analysis
            if 'performance' in agents and language in ['json', 'yaml', 'markdown']:
                agents.remove('performance')

        if language in ['markdown', 'txt', 'json', 'yaml']:
            # Config/doc files need less analysis
            agents = ['bestpractice', 'documentation']

        if language in ['python', 'javascript', 'java', 'go', 'php']:
            # Code files get full review
            agents = ['security', 'performance', 'bestpractice', 'documentation']

        return {
            'agents': agents,
            'priority': 'high' if 'security' in agents else 'medium'
        }

    def analyze(self, code: str, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Not directly used - orchestrator uses create_review_plan instead"""
        return self.create_review_plan(file_info)

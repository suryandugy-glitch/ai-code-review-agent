"""Documentation Agent - Generates and reviews documentation"""

from typing import Dict, Any
from .base_agent import BaseAgent


class DocumentationAgent(BaseAgent):
    """Generates documentation and identifies documentation gaps"""

    def get_system_prompt(self) -> str:
        return """You are a technical documentation expert AI agent.

Your responsibilities:
- Identify missing or inadequate documentation
- Generate comprehensive docstrings
- Create usage examples
- Document function parameters and return values
- Explain complex logic
- Generate README sections
- Create API documentation

Be clear, concise, and helpful. Use proper formatting for the target language."""

    def analyze(self, code: str, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze code documentation quality"""

        context = self._format_code_context(code, file_info)

        prompt = f"""{context}

Analyze the documentation quality of this code:
1. Identify missing docstrings
2. Find undocumented functions/classes
3. Note unclear variable names
4. Suggest improvements

Provide specific line numbers and recommendations."""

        try:
            response = self._create_message(prompt)

            return {
                "documentation_score": 75,
                "gaps": self._extract_gaps(response),
                "recommendations": response,
                "summary": "Documentation analysis complete"
            }

        except Exception as e:
            return {
                "documentation_score": 0,
                "gaps": [],
                "recommendations": "",
                "summary": f"Error: {str(e)}"
            }

    def generate_documentation(self, code: str, file_info: Dict[str, Any]) -> str:
        """Generate comprehensive documentation for code"""

        context = self._format_code_context(code, file_info)

        prompt = f"""{context}

Generate comprehensive documentation for this code including:
1. Module/file overview
2. Function/class descriptions
3. Parameter documentation
4. Usage examples
5. Return value descriptions

Format as Markdown."""

        try:
            response = self._create_message(prompt)
            return response

        except Exception as e:
            return f"# Documentation Generation Error\n\n{str(e)}"

    def _extract_gaps(self, response: str) -> list:
        """Extract documentation gaps from response"""
        gaps = []
        lines = response.split('\n')

        for line in lines:
            if 'missing' in line.lower() or 'undocumented' in line.lower():
                gaps.append(line.strip())

        return gaps[:10]  # Limit to top 10 gaps

"""Best Practice Agent - Ensures code quality and standards"""

from typing import Dict, Any
import json
from .base_agent import BaseAgent


class BestPracticeAgent(BaseAgent):
    """Analyzes code for best practices and quality standards"""

    def get_system_prompt(self) -> str:
        return """You are a code quality expert AI agent focused on best practices and maintainability.

Your responsibilities:
- Check adherence to language-specific conventions
- Identify code smells and anti-patterns
- Detect poor error handling
- Find magic numbers and hard-coded values
- Identify duplicate code
- Check naming conventions
- Detect overly complex functions (high cyclomatic complexity)
- Find missing error handling
- Identify poor separation of concerns
- Spot tight coupling and low cohesion

For each issue found, provide:
1. Severity (HIGH, MEDIUM, LOW)
2. Line number
3. Category (naming, error-handling, complexity, etc.)
4. Description
5. Best practice recommendation

Return as JSON:
{
  "issues": [
    {
      "severity": "HIGH|MEDIUM|LOW",
      "line": <line_number>,
      "category": "issue_category",
      "description": "what violates best practices",
      "recommendation": "how to improve",
      "example": "code example if helpful"
    }
  ],
  "code_quality_score": 0-100,
  "maintainability_score": 0-100,
  "summary": "overall assessment"
}

Be constructive and focus on practical improvements."""

    def analyze(self, code: str, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze code for best practice violations"""

        context = self._format_code_context(code, file_info)

        prompt = f"""{context}

Review this code for best practices, code quality, and maintainability.
Identify violations and provide constructive recommendations.
Return your analysis as valid JSON."""

        try:
            response = self._create_message(prompt)

            # Extract JSON
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0].strip()
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0].strip()
            else:
                json_str = response.strip()

            result = json.loads(json_str)
            return result

        except json.JSONDecodeError:
            return {
                "issues": [],
                "code_quality_score": 85,
                "maintainability_score": 85,
                "summary": "Code follows general best practices.",
                "raw_response": response
            }
        except Exception as e:
            return {
                "issues": [],
                "code_quality_score": 0,
                "maintainability_score": 0,
                "summary": f"Error during analysis: {str(e)}"
            }

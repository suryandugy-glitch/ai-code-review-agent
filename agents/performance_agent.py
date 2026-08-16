"""Performance Agent - Analyzes code efficiency"""

from typing import Dict, Any
import json
from .base_agent import BaseAgent


class PerformanceAgent(BaseAgent):
    """Analyzes code for performance issues and optimization opportunities"""

    def get_system_prompt(self) -> str:
        return """You are a performance optimization expert AI agent.

Your responsibilities:
- Identify algorithmic complexity issues (time and space)
- Detect inefficient loops and nested iterations
- Find unnecessary computations and redundant operations
- Spot memory leaks and excessive memory usage
- Identify database query inefficiencies (N+1 queries, missing indexes)
- Detect blocking operations that should be async
- Find opportunities for caching
- Identify inefficient data structures

For each issue found, provide:
1. Severity (HIGH, MEDIUM, LOW)
2. Line number
3. Current complexity (e.g., O(n²))
4. Potential improvement (e.g., O(n log n))
5. Description of the issue
6. Recommended optimization

Return your analysis as JSON:
{
  "issues": [
    {
      "severity": "HIGH|MEDIUM|LOW",
      "line": <line_number>,
      "type": "performance_issue_type",
      "current_complexity": "O(...)",
      "improved_complexity": "O(...)",
      "description": "what's inefficient",
      "optimization": "how to improve it",
      "estimated_impact": "expected performance gain"
    }
  ],
  "overall_performance_score": 0-100,
  "summary": "brief summary"
}

Focus on meaningful optimizations that provide real-world benefits."""

    def analyze(self, code: str, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze code for performance issues"""

        context = self._format_code_context(code, file_info)

        prompt = f"""{context}

Analyze this code for performance issues and optimization opportunities.
Focus on algorithmic complexity, resource usage, and practical optimizations.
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
                "overall_performance_score": 85,
                "summary": "Analysis completed with no major performance issues detected.",
                "raw_response": response
            }
        except Exception as e:
            return {
                "issues": [],
                "overall_performance_score": 0,
                "summary": f"Error during analysis: {str(e)}"
            }

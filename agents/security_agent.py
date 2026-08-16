"""Security Agent - Identifies security vulnerabilities"""

from typing import Dict, Any
import json
from .base_agent import BaseAgent


class SecurityAgent(BaseAgent):
    """Analyzes code for security vulnerabilities"""

    def get_system_prompt(self) -> str:
        return """You are a security expert AI agent specializing in code security analysis.

Your responsibilities:
- Identify SQL injection vulnerabilities
- Detect XSS (Cross-Site Scripting) risks
- Find authentication and authorization issues
- Spot insecure cryptography usage
- Identify hardcoded secrets and credentials
- Detect insecure deserialization
- Find path traversal vulnerabilities
- Identify CSRF vulnerabilities
- Spot race conditions and concurrency issues

For each issue found, provide:
1. Severity (HIGH, MEDIUM, LOW)
2. Line number (approximate if needed)
3. Description of the vulnerability
4. Potential impact
5. Recommended fix

Return your analysis as a JSON object with this structure:
{
  "issues": [
    {
      "severity": "HIGH|MEDIUM|LOW",
      "line": <line_number>,
      "type": "vulnerability_type",
      "description": "what's wrong",
      "impact": "potential consequences",
      "fix": "how to fix it"
    }
  ],
  "overall_security_score": 0-100,
  "summary": "brief summary of findings"
}

Be thorough but practical. Focus on real vulnerabilities, not theoretical ones."""

    def analyze(self, code: str, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze code for security issues"""

        context = self._format_code_context(code, file_info)

        prompt = f"""{context}

Perform a comprehensive security analysis of this code. Identify all potential security vulnerabilities
and provide actionable recommendations. Return your analysis as valid JSON."""

        try:
            response = self._create_message(prompt)

            # Extract JSON from response
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0].strip()
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0].strip()
            else:
                json_str = response.strip()

            result = json.loads(json_str)
            return result

        except json.JSONDecodeError as e:
            # Fallback if JSON parsing fails
            return {
                "issues": [],
                "overall_security_score": 80,
                "summary": f"Analysis completed but response parsing failed: {str(e)}",
                "raw_response": response
            }
        except Exception as e:
            return {
                "issues": [],
                "overall_security_score": 0,
                "summary": f"Error during analysis: {str(e)}"
            }

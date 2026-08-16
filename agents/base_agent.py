"""Base Agent class for all specialized agents"""

from abc import ABC, abstractmethod
from typing import Dict, Any
import anthropic


class BaseAgent(ABC):
    """Abstract base class for all AI agents"""

    def __init__(self, client: anthropic.Anthropic, model: str = "claude-sonnet-4-20250514"):
        self.client = client
        self.model = model

    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent"""
        pass

    @abstractmethod
    def analyze(self, code: str, file_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze code and return results"""
        pass

    def _create_message(self, user_prompt: str, system_prompt: str = None) -> str:
        """Create a message to Claude API"""
        if system_prompt is None:
            system_prompt = self.get_system_prompt()

        message = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=system_prompt,
            messages=[
                {"role": "user", "content": user_prompt}
            ]
        )

        return message.content[0].text

    def _format_code_context(self, code: str, file_info: Dict[str, Any]) -> str:
        """Format code and metadata for analysis"""
        context = f"""
File: {file_info.get('name', 'unknown')}
Language: {file_info.get('language', 'unknown')}
Lines of Code: {file_info.get('loc', 0)}

Code:
```{file_info.get('language', '')}
{code}
```
"""
        return context

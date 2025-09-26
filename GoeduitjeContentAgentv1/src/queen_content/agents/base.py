import logging
import time
from abc import ABC, abstractmethod
from typing import Any

from ..core.config import settings
from ..schemas.agent_response import AgentMetrics, BaseAgentResponse
from ..services.ai_client import AIClient

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    def __init__(
        self,
        model: str | None = None,
        temperature: float = 0.7,
        verbose: bool = True,
    ):
        self.model_name = model or settings.default_ai_model
        self.temperature = temperature
        self.verbose = verbose
        self.ai_client = AIClient()
        self.conversation_history: list[dict[str, str]] = []
        self._processing_start_time = 0.0

    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        max_tokens: int = 2000,
        response_format: str = "text",
    ) -> dict[str, Any]:
        """Generate content using the AI client."""
        response = await self.ai_client.generate(
            prompt=prompt,
            model=self.model_name,
            temperature=self.temperature,
            max_tokens=max_tokens,
            system_prompt=system_prompt,
            response_format=response_format,
        )

        # Track conversation history
        self.conversation_history.append({"role": "user", "content": prompt})
        self.conversation_history.append(
            {"role": "assistant", "content": response.content}
        )

        return {
            "content": response.content,
            "model": response.model,
            "tokens": response.usage.total_tokens,
            "cost": response.usage.estimated_cost,
            "latency": response.latency,
        }

    async def generate_json(
        self,
        prompt: str,
        system_prompt: str | None = None,
        max_tokens: int = 2000,
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        """Generate JSON content using the AI client."""
        json_data, response = await self.ai_client.generate_json(
            prompt=prompt,
            model=self.model_name,
            temperature=self.temperature,
            max_tokens=max_tokens,
            system_prompt=system_prompt,
        )

        # Track conversation history
        self.conversation_history.append({"role": "user", "content": prompt})
        self.conversation_history.append(
            {"role": "assistant", "content": response.content}
        )

        metadata = {
            "model": response.model,
            "tokens": response.usage.total_tokens,
            "cost": response.usage.estimated_cost,
            "latency": response.latency,
        }

        return json_data, metadata

    @abstractmethod
    async def process(self, **kwargs) -> dict[str, Any]:
        pass

    def _start_timing(self) -> None:
        """Start timing the processing operation."""
        self._processing_start_time = time.time()

    def _get_processing_time(self) -> float:
        """Get the processing time since start_timing was called."""
        return (
            time.time() - self._processing_start_time
            if self._processing_start_time
            else 0.0
        )

    def _create_metrics(self, generation_result: dict[str, Any]) -> AgentMetrics:
        """Create standardized metrics from generation result."""
        return AgentMetrics(
            tokens=generation_result.get("tokens", 0),
            cost=generation_result.get("cost", 0.0),
            model=generation_result.get("model", self.model_name),
            processing_time=self._get_processing_time(),
        )

    def _create_error_response(
        self, response_class: type[BaseAgentResponse], error: str, **default_values
    ) -> BaseAgentResponse:
        """Create a standardized error response."""
        return response_class(
            status="failed",
            error=error,
            metrics=AgentMetrics(processing_time=self._get_processing_time()),
            **default_values,
        )

    def get_status(self) -> dict[str, Any]:
        return {
            "agent": self.__class__.__name__,
            "model": self.model_name,
            "temperature": self.temperature,
            "history_length": len(self.conversation_history),
        }

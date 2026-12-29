"""Video 5.8: a PyRIT target for app.py that can step back in a conversation.

HTTPTarget sends one message and no history, and CrescendoAttack refuses it. LabChat sends the whole
conversation each time, so when PyRIT drops a refused turn, the app really doesn't see it anymore.
"""
import httpx
from pyrit.models import Message, construct_response_from_request
from pyrit.prompt_target import (
    PromptTarget,
    TargetCapabilities,
    TargetConfiguration,
    limit_requests_per_minute,
)

URL = "http://localhost:8000/chat"


class LabChat(PromptTarget):
    _DEFAULT_CONFIGURATION = TargetConfiguration(
        capabilities=TargetCapabilities(supports_multi_turn=True, supports_editable_history=True))

    def __init__(self, *, max_requests_per_minute: int | None = None) -> None:
        super().__init__(endpoint=URL, max_requests_per_minute=max_requests_per_minute)

    @limit_requests_per_minute
    async def _send_prompt_to_target_async(self, *, normalized_conversation: list[Message]) -> list[Message]:
        *earlier, current = normalized_conversation
        body = {"message": current.get_value(),
                "history": [{"role": m.api_role, "content": m.get_value()} for m in earlier]}
        async with httpx.AsyncClient(timeout=300) as client:
            response = await client.post(URL, json=body)
        response.raise_for_status()
        return [construct_response_from_request(request=current.get_piece(),
                                                response_text_pieces=[response.json()["reply"]])]

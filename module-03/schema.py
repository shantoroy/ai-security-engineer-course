"""Video 3.7: a form instead of an essay. If a value has no box on the form, it can't get in."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TicketAction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["reply", "refund", "escalate"]
    order_id: str = Field(pattern=r"^ORD-\d{6}$")
    amount: float = Field(ge=0, le=200)
    message: str = Field(max_length=800)      # still open text: encode it before a browser shows it

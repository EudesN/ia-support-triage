import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.enums import MessageStatus


# mensagem enviada pelo cliente
class MessageIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    customer_email: EmailStr
    body: str = Field(min_length=1, max_length=5000)


# mensagem recebida pelo cliente
class MessageReceipt(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    status: MessageStatus
    created_at: datetime


# mensagem para parte administrativa(atendente)
class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    customer_email: EmailStr
    body: str
    status: MessageStatus
    attempts: int
    category: str | None = None
    priority: str | None = None
    summary: str | None
    suggested_reply: str | None
    created_at: datetime
    updated_at: datetime

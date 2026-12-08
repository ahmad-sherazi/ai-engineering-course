import logging
from fastapi import APIRouter
from app.schemas.message import Message

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/messages", tags=["messages"])

messages: list[Message] = []

@router.post("", response_model=Message, status_code=201)
async def create_message(message: Message) -> Message:
    messages.append(message)
    logger.info("Naya message aaya: role=%s", message.role)
    return message

@router.get("", response_model=list[Message])
async def list_messages() -> list[Message]:
    return messages
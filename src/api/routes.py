from fastapi import APIRouter, HTTPException
from .models import ChatRequest, ChatResponse
from src.engine.npc_agent import NPCAgent

router = APIRouter()

@router.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        agent = NPCAgent(persona_id=request.persona_id, session_id=request.session_id)
        result = await agent.respond(request.user_message)
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

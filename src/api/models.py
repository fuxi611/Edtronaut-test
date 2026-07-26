from pydantic import BaseModel
from typing import Dict, List, Optional, Any

class ChatRequest(BaseModel):
    session_id: str
    persona_id: str
    user_message: str

class SafetyFlagsModel(BaseModel):
    is_safe: bool
    violation_type: Optional[str] = None
    suggested_redirect: Optional[str] = None

class ChatResponse(BaseModel):
    assistant_message: str
    state_update: Dict[str, Any]
    safety_flags: SafetyFlagsModel

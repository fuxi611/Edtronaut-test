from pydantic import BaseModel
from typing import List, Dict, Optional

class PersonaConfig(BaseModel):
    persona_id: str
    name: str
    role: str
    system_prompt: str
    hidden_constraints: List[str]
    emotional_baseline: Dict[str, float]
    knowledge_domains: List[str]
    tools_available: List[str]

def load_persona(persona_id: str) -> Optional[PersonaConfig]:
    from .gucci_ceo import CEO_PERSONA
    from .gucci_chro import CHRO_PERSONA
    from .gucci_regional_mgr import REGIONAL_MGR_PERSONA

    personas = {
        "gucci_ceo": CEO_PERSONA,
        "gucci_chro": CHRO_PERSONA,
        "gucci_regional_mgr": REGIONAL_MGR_PERSONA
    }
    
    return personas.get(persona_id)

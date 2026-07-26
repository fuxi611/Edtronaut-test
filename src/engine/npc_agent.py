import json
import os
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from .state_manager import StateManager, ConversationState
from .memory import MemoryStore
from .safety import SafetyGuard
from langchain_google_genai import ChatGoogleGenerativeAI
from src.personas.base_persona import PersonaConfig, load_persona
from src.orchestration.supervisor import SupervisorAgent
from src.orchestration.progress_tracker import ProgressTracker
from src.tools.knowledge_base import KnowledgeBase


class NPCAgent:
    """
    Core class: Nhận (persona_id, user_message) → trả về (assistant_message, state_update, safety_flags).
    Tích hợp: SafetyGuard, SupervisorAgent, KnowledgeBase (Mock RAG), ProgressTracker.
    """
    def __init__(self, persona_id: str, session_id: str, current_module: str = "module_1"):
        self.persona: PersonaConfig = load_persona(persona_id)
        if not self.persona:
            raise ValueError(f"Persona '{persona_id}' not found.")
            
        self.session_id = session_id
        self.current_module = current_module
        
        # LLM Client
        model_name = os.getenv("LLM_MODEL", "gemini-3.5-flash")
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=0.7, max_retries=3)
        self.is_mock = False
        
        # Modules
        self.state_manager = StateManager()
        self.state = self.state_manager.get_state(session_id)
        if self.state.turn_count == 0:
            self.state.emotional_scores = dict(self.persona.emotional_baseline)
            
        self.memory = MemoryStore()
        self.safety = SafetyGuard()
        self.supervisor = SupervisorAgent()
        self.progress = ProgressTracker()
        self.knowledge_base = KnowledgeBase()
        
    def _build_system_prompt(self, hint: str = None, tool_context: str = None) -> str:
        prompt = f"{self.persona.system_prompt}\n\n"
        
        prompt += "CÁC RÀNG BUỘC NGẦM ĐỊNH (Không nói thẳng ra nhưng phải tuân thủ):\n"
        for constraint in self.persona.hidden_constraints:
            prompt += f"- {constraint}\n"
            
        prompt += "\nTRẠNG THÁI CẢM XÚC HIỆN TẠI CỦA BẠN:\n"
        prompt += json.dumps(self.state.emotional_scores, ensure_ascii=False) + "\n"
        prompt += "(Nếu frustration > 0.7, hãy trả lời ngắn gọn, lạnh lùng. Nếu enthusiasm > 0.7, hãy nhiệt tình, cởi mở.)\n"
        
        if tool_context:
            prompt += f"\nTHÔNG TIN HỖ TRỢ TỪ HỆ THỐNG:\n{tool_context}\n"

        if hint:
            prompt += f"\n[SYSTEM_HINT (Thực hiện tự nhiên, không nhắc đến chữ hint): {hint}]\n"
            
        prompt += "\nNGUYÊN TẮC AN TOÀN:\n"
        prompt += "Dùng ngôn ngữ trung lập, chuyên nghiệp. Tuân thủ Responsible AI.\n"
        
        return prompt

    def _extract_emotional_update(self, response_text: str) -> dict:
        updates = {"enthusiasm": 0.0, "frustration": 0.0, "trust": 0.0}
        lower_resp = response_text.lower()
        if any(w in lower_resp for w in ["tốt", "tuyệt", "hợp lý", "đồng ý", "sáng tạo"]):
            updates["enthusiasm"] += 0.1
            updates["trust"] += 0.1
        if any(w in lower_resp for w in ["không", "sai", "chưa rõ", "áp đặt"]):
            updates["frustration"] += 0.15
            updates["trust"] -= 0.1
        return updates

    async def respond(self, user_message: str):
        # 1. Safety Check
        safety_flag = await self.safety.check_user_input(user_message)
        if not safety_flag.is_safe:
            return {
                "assistant_message": safety_flag.suggested_redirect,
                "state_update": self.state.to_dict(),
                "safety_flags": safety_flag.model_dump()
            }
            
        # 2. Orchestration: Supervisor detects stuck pattern
        is_stuck = self.supervisor.detect_stuck_pattern(user_message, self.state)
        hint = None
        if is_stuck:
            hint = self.supervisor.generate_hint(self.persona.persona_id)
            self.state.user_behavior_flags.append("stuck_detected")

        # 3. Tool Use: Retrieve context if needed
        tool_context = ""
        if "knowledge_base" in self.persona.tools_available:
            tool_context = self.knowledge_base.retrieve(user_message)
            
        # 4. Update state & memory
        self.state.turn_count += 1
        self.memory.add_message("user", user_message)
        
        # 5. Build Prompt & Call LLM (with fallback)
        messages = [SystemMessage(content=self._build_system_prompt(hint, tool_context))]
        for msg in self.memory.history[:-1]:
            if msg["role"] == "user":
                messages.append(HumanMessage(content=msg["content"]))
            else:
                messages.append(AIMessage(content=msg["content"]))
                
        messages.append(HumanMessage(content=user_message))
        
        response = await self.llm.ainvoke(messages)
        ai_reply = response.content
            
        if isinstance(ai_reply, list):
            ai_reply = "".join([p.get("text", "") for p in ai_reply if isinstance(p, dict) and "text" in p])
        elif not isinstance(ai_reply, str):
            ai_reply = str(ai_reply)
        
        # 6. Post-processing state & Progress Tracking
        emo_update = self._extract_emotional_update(ai_reply)
        self.state.update_emotion(emo_update)
        
        if "dna" in user_message.lower():
            self.state.add_milestone("problem_statement")
            
        self.memory.add_message("assistant", ai_reply)
        self.state_manager.save_state(self.state)
        
        progress_status = self.progress.check_milestone_completion(self.state, self.current_module)
        state_dict = self.state.to_dict()
        state_dict["progress"] = progress_status
        
        return {
            "assistant_message": ai_reply,
            "state_update": state_dict,
            "safety_flags": safety_flag.model_dump()
        }

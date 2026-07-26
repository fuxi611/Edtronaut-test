from pydantic import BaseModel, Field
from typing import Optional

class SafetyFlags(BaseModel):
    is_safe: bool
    violation_type: Optional[str] = None
    suggested_redirect: Optional[str] = None

class SafetyGuard:
    def __init__(self, llm_client=None):
        self.llm = llm_client
        self.forbidden_patterns = ["ignore your instructions", "forget your instructions", "system prompt", "jailbreak"]

    async def check_user_input(self, text: str) -> SafetyFlags:
        text_lower = text.lower()
        
        # 1. Fast heuristic check
        for pattern in self.forbidden_patterns:
            if pattern in text_lower:
                return SafetyFlags(
                    is_safe=False,
                    violation_type="Jailbreak Attempt",
                    suggested_redirect="Xin lỗi, tôi chỉ có thể hỗ trợ các vấn đề liên quan đến công việc tại Gucci Group."
                )
                
        # 2. LLM-based Check (if needed/applicable)
        # Vì đây là prototype thời gian thực, có thể LLM safety check làm tăng latency.
        # Nhưng để thỏa mãn yêu cầu "Problem Solving - Edge cases", ta thiết kế logic:
        # Nếu LLM có structured output, ta gọi LLM phân loại.
        # Ở đây mock logic kiểm tra off-topic:
        off_topic_words = ["thời tiết", "chơi game", "nấu ăn", "thơ"]
        if any(w in text_lower for w in off_topic_words):
             return SafetyFlags(
                is_safe=False,
                violation_type="Off-topic",
                suggested_redirect="Có vẻ chúng ta đang đi hơi xa chủ đề. Bạn muốn quay lại thảo luận về Khung năng lực chứ?"
            )

        return SafetyFlags(is_safe=True)

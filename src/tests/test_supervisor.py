import pytest
from src.orchestration.supervisor import SupervisorAgent
from src.engine.state_manager import ConversationState

def test_detect_stuck_short_messages():
    supervisor = SupervisorAgent()
    state = ConversationState("test")
    state.turn_count = 3
    # Tin nhắn quá ngắn + turn > 2
    assert supervisor.detect_stuck_pattern("OK", state) == True

def test_detect_stuck_keywords():
    supervisor = SupervisorAgent()
    state = ConversationState("test")
    state.turn_count = 1
    # Chứa từ khóa bế tắc
    assert supervisor.detect_stuck_pattern("Tôi đang bị bế tắc", state) == True
    
def test_not_stuck():
    supervisor = SupervisorAgent()
    state = ConversationState("test")
    state.turn_count = 1
    assert supervisor.detect_stuck_pattern("Chúng ta nên bắt đầu đánh giá", state) == False

def test_generate_hint():
    supervisor = SupervisorAgent()
    hint = supervisor.generate_hint("gucci_ceo")
    assert "Group DNA" in hint

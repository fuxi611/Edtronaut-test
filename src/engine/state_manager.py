import json
import os
from typing import Dict, List, Any

class ConversationState:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.turn_count = 0
        self.emotional_scores = {"enthusiasm": 0.5, "frustration": 0.0, "trust": 0.5}
        self.topics_discussed = set()
        self.milestones_achieved = []
        self.user_behavior_flags = []

    def update_emotion(self, updates: Dict[str, float]):
        for k, v in updates.items():
            if k in self.emotional_scores:
                # Clamp between 0.0 and 1.0
                self.emotional_scores[k] = max(0.0, min(1.0, self.emotional_scores[k] + v))
                
    def add_topic(self, topic: str):
        self.topics_discussed.add(topic)
        
    def add_milestone(self, milestone: str):
        if milestone not in self.milestones_achieved:
            self.milestones_achieved.append(milestone)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "turn_count": self.turn_count,
            "emotional_scores": self.emotional_scores,
            "topics_discussed": list(self.topics_discussed),
            "milestones_achieved": self.milestones_achieved,
            "user_behavior_flags": self.user_behavior_flags
        }

class StateManager:
    def __init__(self, storage_dir: str = None):
        if storage_dir is None:
            storage_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "states")
        self.storage_dir = storage_dir
        if not os.path.exists(storage_dir):
            os.makedirs(storage_dir)
            
    def get_state(self, session_id: str) -> ConversationState:
        filepath = os.path.join(self.storage_dir, f"{session_id}.json")
        state = ConversationState(session_id)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                state.turn_count = data.get("turn_count", 0)
                state.emotional_scores = data.get("emotional_scores", state.emotional_scores)
                state.topics_discussed = set(data.get("topics_discussed", []))
                state.milestones_achieved = data.get("milestones_achieved", [])
                state.user_behavior_flags = data.get("user_behavior_flags", [])
        return state

    def save_state(self, state: ConversationState):
        filepath = os.path.join(self.storage_dir, f"{state.session_id}.json")
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(state.to_dict(), f, ensure_ascii=False, indent=2)

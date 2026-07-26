from typing import List, Dict

class MemoryStore:
    def __init__(self, max_history_turns: int = 10):
        # Short-term memory uses a sliding window of recent messages
        self.max_history_turns = max_history_turns
        self.history: List[Dict[str, str]] = []
        # In a full production system, we would integrate FAISS here for long-term memory.
        # For this prototype, we mock the vector store long-term memory.

    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})
        if len(self.history) > self.max_history_turns * 2: # User + Assistant = 1 turn
            self.history = self.history[-(self.max_history_turns * 2):]

    def get_history_string(self) -> str:
        res = []
        for msg in self.history:
            prefix = "User" if msg["role"] == "user" else "AI"
            res.append(f"{prefix}: {msg['content']}")
        return "\n".join(res)

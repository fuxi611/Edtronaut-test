import json
import os

class KnowledgeBase:
    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "knowledge")
        self.data_dir = data_dir
        self.data = {}
        self._load_data()

    def _load_data(self):
        # Đọc dữ liệu (Mock RAG - trên thực tế sẽ dùng FAISS)
        try:
            with open(os.path.join(self.data_dir, "gucci_context.json"), "r", encoding="utf-8") as f:
                self.data["gucci_context"] = json.load(f)
            with open(os.path.join(self.data_dir, "competency_framework.json"), "r", encoding="utf-8") as f:
                self.data["competency_framework"] = json.load(f)
        except Exception as e:
            print("Warning: Không thể load knowledge base.", e)

    def retrieve(self, query: str) -> str:
        # Giả lập RAG
        if "competency" in query.lower() or "năng lực" in query.lower():
            return json.dumps(self.data.get("competency_framework", {}), ensure_ascii=False)
        return json.dumps(self.data.get("gucci_context", {}), ensure_ascii=False)

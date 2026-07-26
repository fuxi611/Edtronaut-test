class SupervisorAgent:
    def __init__(self):
        # Trạng thái bế tắc được định nghĩa nếu có >= 3 vòng lặp không tạo ra tiến độ
        self.stuck_threshold = 3

    def detect_stuck_pattern(self, user_message: str, state) -> bool:
        """
        Kiểm tra xem người dùng có đang lặp lại câu hỏi hoặc không đi vào trọng tâm.
        """
        # Giả lập logic phát hiện bế tắc:
        # Nếu người dùng gửi tin nhắn quá ngắn liên tục hoặc có từ khóa "không biết"
        if len(user_message.split()) < 3 and state.turn_count > 2:
            return True
        if "không biết" in user_message.lower() or "bế tắc" in user_message.lower():
            return True
        return False

    def generate_hint(self, persona_id: str) -> str:
        """
        Tạo ra một gợi ý (hint) ngầm (inject vào system prompt hoặc nội dung của AI).
        """
        if persona_id == "gucci_ceo":
            return "Gợi ý cho NPC: Hãy chủ động nhắc nhở người học về việc cần định nghĩa 'Group DNA' trước khi đi vào chi tiết."
        elif persona_id == "gucci_chro":
            return "Gợi ý cho NPC: Nhắc nhở người học rằng cần phải tham khảo 4 trụ cột năng lực (Vision, Entrepreneurship, Passion, Trust)."
        else:
            return "Gợi ý cho NPC: Hãy đề xuất người học thảo luận về khó khăn thực tế của các trainers ở khu vực."

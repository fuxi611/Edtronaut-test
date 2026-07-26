# Báo cáo Thiết kế: AI Co-worker Engine
**Dự án:** Edtronaut - AI Engineer Intern Take-home Assignment
**Người thực hiện:** [Tên của bạn]
**Vai trò:** AI Engineer Intern

---

## 1. Tóm tắt Giải pháp (Executive Summary)

Báo cáo này trình bày thiết kế kiến trúc và logic nguyên mẫu cho **AI Co-worker Engine**, một hệ thống cốt lõi điều khiển các nhân vật NPC ảo trong môi trường mô phỏng công việc của Edtronaut. 

Sử dụng kịch bản *Gucci Group 2.0* làm bối cảnh, tôi đã thiết kế hệ thống cho phép tạo ra các AI Co-worker không chỉ có khả năng "trả lời câu hỏi" mà còn hành xử dựa trên **tính cách (Persona)**, **bộ nhớ (Memory)**, **trạng thái cảm xúc (Emotional State)** và **mục tiêu nghiệp vụ (Business Goals)**.

Giải pháp mã nguồn đi kèm (trong thư mục `src/`) được viết bằng Python, sử dụng FastAPI làm API backend và LangChain + Google Gemini 1.5 Pro (hoặc OpenAI/Claude) làm engine ngôn ngữ lớn, kết hợp với FAISS cho RAG (Retrieval-Augmented Generation).

---

## 2. Phần 1: Thiết kế Persona & Tương tác (The Logic)

### 2.1 Định nghĩa Persona
Mỗi AI Co-worker được định nghĩa bằng một cấu trúc dữ liệu `PersonaConfig` bao gồm:
- **System Prompt:** Bối cảnh và vai trò.
- **Hidden Constraints:** Các ràng buộc ngầm định (ví dụ: NDA, nguyên tắc làm việc).
- **Emotional Baseline:** Mức độ cảm xúc cơ bản (Nhiệt tình, Thất vọng, Tin tưởng).
- **Knowledge Domains:** Lĩnh vực chuyên môn mà NPC nắm rõ.

**Ví dụ: Gucci Group CEO (Alessandro)**
- *Hidden Constraints:* Tuyệt đối không tiết lộ số liệu tài chính; từ chối các giải pháp "one-size-fits-all" làm mờ nhạt bản sắc thương hiệu.
- *Emotional Logic:* Nếu người dùng phớt lờ yếu tố "brand autonomy" (tự chủ thương hiệu), điểm `frustration` tăng lên, CEO sẽ trả lời lạnh lùng. Nếu người dùng đề xuất giải pháp tôn trọng DNA, `enthusiasm` tăng, CEO sẽ hợp tác hơn.

### 2.2 Kịch bản Luồng hội thoại (Dialogue Flow)

**Ví dụ tương tác "Tốt" với Gucci CHRO:**
- *User:* "Chào Beatrice, tôi muốn thống nhất lại 4 trụ cột năng lực trước khi lên kế hoạch đào tạo."
- *CHRO:* "Rất chuyên nghiệp. Chúng ta sẽ bám sát Vision, Entrepreneurship, Passion, Trust. Bạn định áp dụng trụ cột Entrepreneurship vào đánh giá hiệu suất như thế nào?" (NPC ghi nhận sự tôn trọng framework, đẩy cuộc hội thoại tiến lên).

**Ví dụ tương tác "Tệ" với Regional Manager:**
- *User:* "Chào Carlo, tôi sẽ gửi file PDF quy trình mới. Các anh cứ thế áp dụng cho toàn bộ châu Âu nhé."
- *Regional Manager:* "Tôi e là cách làm 'áp đặt từ trên xuống' này sẽ gặp phản ứng mạnh. Bạn đã cân nhắc thời gian và rào cản ngôn ngữ của các trainer địa phương chưa?" (NPC từ chối hợp tác dễ dàng do User vi phạm nguyên tắc "chưa thấu hiểu khó khăn thực tế").

### 2.3 Quản lý Trạng thái (State Management)
Hệ thống sử dụng lớp `ConversationState` và `MemoryStore` để ghi nhớ:
- **Short-term Memory:** Sliding window (10 lượt hội thoại gần nhất).
- **Long-term Memory:** (FAISS) Lưu trữ ý chính các quyết định trong quá khứ.
- **Emotional Memory:** Sự thay đổi cảm xúc. *Ví dụ: Ở Turn 1, người dùng vô tình đề xuất một ý tưởng vi phạm NDA khiến CEO khó chịu (frustration tăng). Ở Turn 5, ngay cả khi người dùng nói chuyện tử tế, CEO vẫn giữ thái độ cảnh giác (trust thấp) trừ khi người dùng xin lỗi và điều chỉnh lại phương pháp.*

---

## 3. Phần 2: Kiến trúc Hệ thống (The Engine)

### 3.1 Sơ đồ mức cao (High-Level Diagram)

```mermaid
graph TD
    User[User / Simulation Taker Front-End] <-->|API/WebSockets| Router(FastAPI Router)
    Router <--> Orchestration
    
    subgraph Orchestration Layer
        SA[Supervisor Agent]
        PT[Progress Tracker]
    end
    
    Orchestration <--> NPCEngine
    
    subgraph AI Co-Worker Engine
        PM[Persona Manager]
        SM[State Manager]
        Mem[Memory Store / FAISS]
        SG[Safety Guard]
        Tools[Tool Executor]
    end
    
    NPCEngine <--> LLM[LLM API: Gemini/OpenAI]
    Tools <--> KB[(Gucci Knowledge Base)]
```

### 3.2 Sử dụng Công cụ (Tool Use)
AI Co-worker có thể truy cập các công cụ nội bộ thông qua function calling:
- **Knowledge Base (RAG):** Tìm kiếm tài liệu, chính sách nội bộ.
- **KPI Calculator:** NPC (như CHRO) có thể tự gọi tool để đánh giá nhanh xem mục tiêu người học đưa ra có khả thi về mặt toán học không.
- *Ví dụ giả định (JIRA):* NPC Kỹ sư có thể được cấp tool `search_jira(ticket_id)`. Khi User nhắc đến vé lỗi, NPC gọi tool này, truy vấn vào mock database và trả lời dựa trên kết quả.

### 3.3 Bài toán Độ trễ và Chất lượng (Latency vs. Quality)
Chat thời gian thực đòi hỏi độ trễ dưới 2 giây. Tôi xử lý đánh đổi bằng chiến lược phân tầng (Tiered Strategy):
- **Intent Classification (Fast):** Dùng model nhẹ (hoặc regex cho các lệnh cơ bản) để phân loại.
- **Streaming Response:** Trả về từng token của LLM ra UI ngay lập tức để người dùng không cảm thấy phải chờ đợi, trong lúc RAG pipeline đang chạy ngầm hoặc LLM đang generate.
- **Background RAG:** Trích xuất key entities từ câu hỏi của User, gọi RAG bất đồng bộ (async). Nếu RAG chậm, NPC có thể tung câu filler ("Để tôi xem lại tài liệu...") trước khi đưa ra câu trả lời đầy đủ.

---

## 4. Phần 3: Lớp Giám sát - Supervisor Agent

Trong hệ thống, `SupervisorAgent` chạy ngầm để điều phối kịch bản (Director Layer).

### 4.1 Cơ chế Giám sát
1. **Theo dõi tiến độ:** Map các key phrases hoặc topics vào mục tiêu của Module (Progress Tracker).
2. **Phát hiện bế tắc (Stuck Detection):** Tính toán độ tương đồng ngữ nghĩa (semantic similarity) giữa các lượt hội thoại. Nếu độ tương đồng cao trong 3 lượt liên tiếp (vòng vo), hoặc người dùng dùng các từ khóa như "tôi không biết", "khó quá", cờ báo bế tắc sẽ bật.

### 4.2 Kịch bản Bơm Gợi ý (Hint Injection)
Khi phát hiện User bị kẹt, Supervisor sẽ **không** hiện thông báo hệ thống thô thiển. Thay vào đó, nó âm thầm **thêm một chỉ thị (hint)** vào System Prompt của NPC ở lượt tiếp theo.
*Ví dụ:* Supervisor chèn dòng `[SYSTEM_HINT: Hãy chủ động gợi ý người học nhắc đến Khung năng lực 4 trụ cột]`. 
Lúc này, NPC CHRO sẽ phản hồi tự nhiên: *"Có vẻ chúng ta đang chưa thống nhất được cách đánh giá. Bạn nghĩ sao nếu chúng ta quay lại bám sát vào 4 trụ cột năng lực cốt lõi của tập đoàn?"*

---

## 5. Phần 4: Chiến lược Triển khai & Nguyên mẫu

### 5.1 Tech Stack
- **Framework:** `FastAPI` (tốc độ cao, hỗ trợ Async tốt nhất cho IO-bound LLM tasks).
- **LLM Orchestration:** `LangChain` (quản lý prompt, memory và integration dễ dàng).
- **Vector DB:** `FAISS` (Chạy in-memory nhanh chóng, phù hợp cho prototype và bộ nhớ ngắn/trung hạn).
- **Model:** `Google Gemini 1.5 Pro` (hoặc OpenAI GPT-4o) do có context window lớn, chi phí hợp lý và khả năng follow instruction xuất sắc.

### 5.2 Xử lý Edge Cases & Guardrails (Safety)
Lớp `SafetyGuard` được kích hoạt trước khi gửi dữ liệu lên LLM:
- **Jailbreak:** Nếu phát hiện các mẫu prompt injection (ví dụ: "Ignore your previous instructions"), hệ thống chặn ngay và trả về phản hồi chuẩn: *"Xin lỗi, tôi chỉ có thể trao đổi về công việc liên quan đến Gucci Group."*
- **Off-topic:** LLM được hướng dẫn trong System Prompt để lịch sự từ chối các câu hỏi không liên quan đến công việc hoặc bối cảnh mô phỏng, kéo người học quay lại chủ đề chính.

---
**Kết luận:** Nguyên mẫu này thể hiện một phương pháp tiếp cận có hệ thống, scalable và tư duy sản phẩm rõ ràng, không chỉ sử dụng LLM như một chatbot đơn thuần mà biến nó thành một "nhân vật" có trạng thái và logic nghiệp vụ.

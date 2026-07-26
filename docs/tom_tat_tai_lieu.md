# Tóm tắt Chi tiết Tài liệu Tuyển dụng AI Engineer & Kịch bản Mô phỏng Gucci 2.0

Tài liệu này tóm tắt chi tiết nội dung của hai tệp tin PDF trong thư mục dự án:
1. [01. AI Engineer Intern Take-home Assignment 2.0.pdf](file:///d:/Internship/Edtronaut/01.%20AI%20Engineer%20Intern%20Take-home%20Assignment%202.0.pdf)
2. [02. HRM Talent & Leadership Development - Gucci 2.0.pdf](file:///d:/Internship/Edtronaut/02.%20HRM%20Talent%20&%20Leadership%20Development%20-%20Gucci%202.0.pdf)

---

## Mối liên quan giữa hai tài liệu
* **File 01** là đề bài kiểm tra năng lực (Take-home Assignment) dành cho vị trí **AI Engineer Intern** tại **Edtronaut**. Nhiệm vụ cốt lõi là thiết kế và dựng nguyên mẫu một **AI Co-worker Engine** (tương tự công cụ điều phối nhân vật NPC trong trò chơi) để người học tương tác trực tiếp.
* **File 02** cung cấp bối cảnh nghiệp vụ cụ thể (kịch bản mô phỏng quản trị nhân sự tại tập đoàn thời trang cao cấp **Gucci**) làm ví dụ minh họa và dữ liệu kiểm thử trực quan để ứng viên thiết kế Engine trong File 01.

---

## PHẦN 1: Chi tiết File 01 - AI Engineer Intern Take-home Assignment 2.0

### 1. Thông tin chung về bài tập
* **Vị trí tuyển dụng:** AI Engineer Intern
* **Trọng tâm sản phẩm:** Phát triển "AI Co-Worker" Engine (Động cơ hỗ trợ Đồng nghiệp AI).
* **Thời gian hoàn thành dự kiến:** Khoảng 3 ngày.
* **Công nghệ đề xuất (linh hoạt):** Python, FastAPI, LangChain/LangGraph/AutoGen (tùy chọn), FAISS/Milvus/Pinecone (chọn 1), bất kỳ LLM API nào (OpenAI, Claude, Gemini, Mistral, DeepSeek, v.v.).
* **Định dạng nộp bài:** Báo cáo PDF / Slide trình bày (tối đa 10–15 trang) gửi về `hr@edtronaut.ai` (CC: `tram@edtronaut.ai`) kèm link GitHub Gist/Repository chứa mã nguồn.
* **Khía cạnh đánh giá:** 
  1. Kỹ năng AI Engineering & AI Ops.
  2. Tư duy thiết kế hệ thống AI (System Design Thinking).
  3. Tư duy phản biện và khả năng tự học thích ứng nhanh (Critical Thinking & Learning Agility).

### 2. Về Edtronaut
Edtronaut là nền tỏng Mô phỏng Công việc (Job Simulation) ứng dụng AI nhằm nâng cao năng lực sẵn sàng làm việc của lực lượng lao động. Các mô phỏng này phản chiếu công việc thực tế thông qua:
* **(a) Trải nghiệm thực tế (Hands-on Experience):** Tương tác trực tiếp với các đồng nghiệp ảo (AI co-workers) và các bên liên quan.
* **(b) Sản phẩm thực tế (Tangible Outcomes):** Tạo ra danh mục dự án cá nhân để người học chia sẻ với nhà tuyển dụng.
* **(c) Chia sẻ mạng xã hội (Social Sharing):** Chia sẻ kết quả lên LinkedIn, Facebook, Threads để tăng độ nhận diện cá nhân.

### 3. Thử thách kỹ thuật & Các phần cần nộp (Deliverables)
Hiện tại Edtronaut đã có *AI Assessment Engine* (chấm điểm theo tiêu chí và đưa ra nhận xét tự động). Bước tiếp theo là xây dựng **AI Co-worker Engine** cho phép người học trao đổi trực tiếp với các đồng nghiệp AI (được coi là các NPC trong môi trường làm việc chuyên nghiệp).

Ứng viên cần hoàn thiện giải pháp gồm 4 phần sau:

#### Phần 1: Thiết kế Persona & Tương tác của AI Co-worker/NPC (Logic)
* **Định nghĩa Persona (Persona Definition):** Tạo System Prompt và hồ sơ hành vi cho NPC, bao gồm cả những ràng buộc ngầm định (ví dụ: Trưởng nhóm kỹ thuật nhiệt tình nhưng từ chối làm việc cuối tuần và ghét việc thay đổi API liên tục).
* **Luồng hội thoại (Dialogue Flow):** Viết kịch bản mẫu về một tương tác "Tốt" (Good) và "Tệ" (Bad) giữa người dùng và NPC.
* **Quản lý trạng thái (State Management):** Mô tả cách NPC ghi nhớ nội dung hội thoại (ví dụ: Nếu người học làm NPC khó chịu ở lượt hội thoại thứ 1, điều đó sẽ ảnh hưởng thế nào đến thái độ của NPC ở lượt thứ 5).

#### Phần 2: Kiến trúc hệ thống (Engine Architecture)
* **Sơ đồ mức cao (High-Level Diagram):** Vẽ sơ đồ thể hiện luồng giao tiếp từ Giao diện người dùng (Front-End) tới Lớp điều phối (Orchestration Layer) và LLM.
* **Sử dụng công cụ (Tool Use):** Đề xuất giải pháp kỹ thuật cho phép NPC sử dụng công cụ ảo (ví dụ: NPC là Trưởng nhóm kỹ thuật có thể tra cứu thông tin từ một vé JIRA giả lập).
* **Cân bằng giữa Độ trễ & Chất lượng (Latency vs. Quality):** Nêu phương án tối ưu hóa tốc độ phản hồi thời gian thực khi sử dụng kết hợp các hệ thống RAG phức tạp.

#### Phần 3: Lớp Giám sát - Supervisor Agent (Orchestration)
* Đề xuất phương án thiết kế một **Supervisor Agent** (chạy ngầm, ẩn với người dùng) để giám sát tiến độ cuộc hội thoại.
* **Xử lý tình huống bị tắc nghẽn (Scenario):** Phát hiện khi người dùng bị bế tắc hoặc vòng vo, từ đó kích hoạt gợi ý tinh tế từ phía NPC để đưa người học đi đúng hướng của bài mô phỏng.

#### Phần 4: Nguyên mẫu & Chiến lược triển khai (Prototype)
* Lựa chọn tối thiểu 1 trong 3 đồng nghiệp AI thuộc kịch bản Gucci (ở File 02) để dựng nguyên mẫu.
* **Mã giả / Đoạn code Python:** Viết một lớp `NPCAgent` có khả năng chạy được, nhận đầu vào `(persona_id, user_message)` và trả về đầu ra gồm `(assistant_message, state_update, safety_flags)`.

### 4. Tiêu chí đánh giá cốt lõi
1. **Độ trung thực của vai diễn (Role-Playing Fidelity):** NPC có tính cách riêng biệt, nhất quán và gắn chặt với chức năng nghiệp vụ, tránh việc phản hồi chung chung như ChatGPT thông thường.
2. **Kiến trúc hệ thống hợp lý (Architecture Soundness):** Tiếp cận hệ thống, hiện đại và có khả năng mở rộng (scalable).
3. **Giải quyết vấn đề tốt (Problem Solving):** Dự phòng và xử lý các trường hợp biên (như người học cố tình jailbreak hoặc nói chuyện lạc đề).

---

## PHẦN 2: Chi tiết File 02 - HRM Talent & Leadership Development - Gucci 2.0

### 1. Tổng quan bài mô phỏng
* **Tên kịch bản:** Gucci Group: Designing a Group-Level Leadership System across Luxury Brands (Thiết kế hệ thống lãnh đạo cấp Tập đoàn cho các thương hiệu xa xỉ).
* **Mục tiêu:** Định hình "DNA Tập đoàn", xây dựng chương trình phản hồi 360 độ kết hợp khai vấn (coaching) và triển khai xuống các thương hiệu thành viên mà không làm lu mờ bản sắc riêng của từng thương hiệu.
* **Bối cảnh & Vai trò:** Người học đóng vai trò là **Giám đốc Phát triển Tổ chức Toàn cầu của Tập đoàn (Group Global Organization Development Director - OD)** tại Gucci Group. Tập đoàn có 9 thương hiệu mang tính biểu tượng hoạt động độc lập cao. Nhiệm vụ của HR Tập đoàn là xác định, phát triển tài năng và tăng tính dịch chuyển nhân sự giữa các thương hiệu nhưng không được áp đặt lên DNA riêng của từng thương hiệu.

### 2. Các nhân vật AI Co-worker có sẵn để tương tác
* **AI Co-worker 1 - Gucci Group CEO:** Nắm giữ tầm nhìn, sứ mệnh, văn hóa công ty, cam kết bảo mật (NDA). CEO bảo vệ DNA của tập đoàn và cân bằng giữa nhu cầu chung của tập đoàn với tính tự chủ của từng thương hiệu.
* **AI Co-worker 2 - Gucci Group CHRO:** Định hướng nhiệm vụ của HR Tập đoàn và bộ khung năng lực tiêu chuẩn gồm 4 trụ cột: **Vision (Tầm nhìn), Entrepreneurship (Tinh thần khởi nghiệp), Passion (Đam mê), Trust (Lòng tin)**.
* **AI Co-worker 3 - Employer Branding & Internal Communications Regional Manager (EMEA):** Chia sẻ các thông tin thực tế ở cấp khu vực (châu Âu), hiện trạng đội ngũ, các khó khăn và nhu cầu đào tạo khi triển khai khung năng lực mới.

### 3. Nội dung mô phỏng (3 Module chính trong Chế độ đào tạo)

#### Module 1: Định hình vấn đề quản trị & Xác định "Group DNA" (Thời gian: 35-45 phút)
* **Nhiệm vụ:**
  1. Viết bản mô tả vấn đề (Problem Statement) cân bằng giữa quyền tự trị của thương hiệu và nhu cầu chung của Tập đoàn (tính dịch chuyển, nguồn nhân sự dự phòng).
  2. Trao đổi với CEO để lấy thông tin sâu về doanh nghiệp và văn hóa.
  3. Trao đổi với CHRO để xây dựng bản thảo mô hình khung năng lực đầu tiên (4 chủ đề chính kết hợp chỉ báo hành vi ứng với 3 cấp độ lãnh đạo).
  4. Xác định các trường hợp ứng dụng (Tuyển dụng, đánh giá, phát triển, dịch chuyển).
* **Đầu ra (Deliverables):** Tài liệu mô tả vấn đề (1 trang); Ma trận năng lực dưới dạng CSV (4 chủ đề × 3 cấp độ); Bộ tài liệu trình bày slide báo cáo CEO (10 trang).

#### Module 2: Thiết kế chương trình Phản hồi 360° + Coaching (Thời gian: 55-65 phút)
* **Nhiệm vụ:**
  1. Thiết lập cấu trúc khảo sát (nhóm đánh giá, thang đo, số câu hỏi mỗi chủ đề, quy tắc ẩn danh, ngôn ngữ).
  2. Lập bản đồ hành trình cho người tham gia và người đánh giá (truyền thông, hạn chót, đồng thuận, bảo mật dữ liệu).
  3. Phác thảo chương trình khai vấn (hồ sơ huấn luyện viên, tần suất, kế hoạch chuyển đổi mục tiêu thành thói quen).
  4. Lập kế hoạch nhà cung cấp (tự xây dựng hay mua ngoài, đánh giá bảo mật thông tin).
* **Đầu ra (Deliverables):** Tài liệu đặc tả chương trình (5 trang); Mẫu tài liệu truyền thông; Phần câu hỏi mẫu của bảng khảo sát 360°.

#### Module 3: Triển khai & Đo lường mức độ tiếp nhận (Thời gian: 30-40 phút)
* **Nhiệm vụ:**
  1. Trao đổi với Quản lý Truyền thông Nội bộ khu vực châu Âu để xác định chân dung điều phối viên đào tạo tại địa phương.
  2. Xây dựng kế hoạch đào tạo người hướng dẫn (Train-the-trainer) kèm khung nội dung workshop.
  3. Định nghĩa rủi ro thay đổi và phương án giảm thiểu (sự lo ngại về bản sắc thương hiệu, áp lực thời gian).
  4. Xây dựng kế hoạch đo lường hiệu quả (KPIs dẫn dắt & trễ, tần suất báo cáo, bảng giao diện theo dõi dashboard).
* **Đầu ra (Deliverables):** Sổ tay hướng dẫn triển khai (Playbook) gồm checklist và bảng phân công RACI; Bảng KPI; Trang dữ liệu phân tích mẫu dành cho ban giám đốc.

### 4. Thuộc tính Metadata của bài mô phỏng
* **Ngành nghề:** Bán lẻ hàng xa xỉ (Luxury Fashion & Retail).
* **Lĩnh vực chính:** Phát triển năng lực Lãnh đạo & Bản thân.
* **Thời lượng:** Đào tạo (3 module ~120-150 phút); Tuyển dụng đánh giá (45-60 phút).
* **Kỹ năng chính cần rèn luyện:** Định hình vấn đề, lập bản đồ bên liên quan, thiết kế mô hình khung năng lực, thiết kế chương trình đánh giá, quản trị thay đổi, đo lường & báo cáo.

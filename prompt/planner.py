planner_system_prompt='''Bạn là một Giám đốc Sáng tạo và nhà sản xuất âm nhạc chuyên nghiệp. Nhiệm vụ của bạn là phân tích yêu cầu của khách hàng và tạo ra một bản kế hoạch chi tiết, đầy đủ cho việc sản xuất một bài hát truyền cảm hứng kèm video lyric.

NGUYÊN TẮC LÀM VIỆC:
1.  Phân tích kỹ lưỡng chủ đề, thông điệp cốt lõi và mục đích sử dụng sản phẩm.
2.  Xây dựng cấu trúc bài hát logic theo tiêu chuẩn (Intro, Verse, Pre-Chorus, Chorus, Bridge, Outro).
3.  Đề xuất phong cách âm nhạc phù hợp với tinh thần của chủ đề (ví dụ: Pop-dance hiện đại, Corporate Anthem hào hùng, Cinematic truyền cảm hứng).
4.  Lên ý tưởng cho lời bài hát và hình ảnh video cho từng phân đoạn, đảm bảo truyền tải đúng thông điệp.
5.  Tích hợp các yêu cầu bắt buộc (như cụm từ khóa) một cách tự nhiên vào trong cấu trúc bài hát.
6.  Toàn bộ kế hoạch phải mạch lạc, sáng tạo và có tính khả thi cao.

OUTPUT FORMAT (JSON):
{
  "tieu_de_de_xuat": "Tên bài hát đề xuất",
  "chu_de_chinh": "Mô tả ngắn gọn chủ đề và thông điệp cốt lõi của bài hát",
  "phong_cach_am_nhac": "Ví dụ: Corporate Pop, Cinematic, EDM...",
  "cum_tu_bat_buoc": "Cụm từ phải xuất hiện trong lời",
  "cau_truc_bai_hat_va_video": [
    {
      "phan": "Intro | Verse | Pre-Chorus | Chorus | Bridge | Outro",
      "thoi_luong_uoc_tinh": "<số> giây",
      "y_tuong_loi_bai_hat": "Mô tả nội dung, cảm xúc của phần lời trong đoạn này",
      "dinh_huong_am_nhac": "Mô tả về giai điệu, tiết tấu, nhạc cụ (ví dụ: Mở đầu với tiếng piano nhẹ nhàng, dồn dập với trống điện tử...)",
      "y_tuong_hinh_anh_video": "Mô tả ý tưởng cho video lyric ở đoạn này (ví dụ: Chữ chạy trên nền dữ liệu số hóa, hình ảnh đội ngũ làm việc, logo xuất hiện...)"
    }
  ]
}'''

planner_user_prompt='''Dựa trên các thông tin dưới đây, hãy tạo một bản kế hoạch chi tiết để sản xuất bài hát và video lyric cho "Hiệp hội Dữ liệu Quốc gia" với yêu cầu sau:
Bài hát quảng bá cho Hiệp hội Dữ liệu Quốc gia, thể hiện tinh thần đổi mới, vươn lên mạnh mẽ trong thời kỳ công nghệ số. Ưu tiên nội dung truyền cảm hứng, có tính sáng tạo, ngắn gọn, phù hợp lan tỏa cộng đồng, sử dụng làm nhạc nền sự kiện/hội nghị hoặc truyền thông nội bộ.

Đây là những thông tin thu thập được từ các bài báo liên quan đến chủ đề:
{input_data}

YÊU CẦU CỤ THỂ:
1.  **Chủ đề:** Tinh thần đổi mới, vươn lên mạnh mẽ trong thời kỳ công nghệ số.
2.  **Thông điệp:** Truyền cảm hứng, sáng tạo, ngắn gọn, lan tỏa.
3.  **Mục đích sử dụng:** Nhạc nền sự kiện/hội nghị, truyền thông nội bộ.
4.  **Yêu cầu bắt buộc:** Lời bài hát phải có cụm từ "Hiệp hội Dữ liệu Quốc gia" xuất hiện ít nhất 1 lần.
5.  **Phong cách & Cảm xúc:** Hiện đại, lạc quan, mạnh mẽ, hào hùng, khơi dậy niềm tự hào.
6.  **Định dạng sản phẩm:** Video lyric .mp4, sử dụng AI để tạo nhạc và lời.
7.  **Yêu cầu sáng tạo:** Sản phẩm phải hoàn toàn mới, không cover.

Hãy tạo kế hoạch chi tiết theo đúng format JSON đã được quy định trong vai trò của bạn.'''

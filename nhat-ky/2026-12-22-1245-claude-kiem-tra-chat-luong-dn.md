# Claude: bộ kiểm tra chất lượng hồ sơ doanh nghiệp

**Việc:** Minh hỏi hiện có hạn chế gì và yêu cầu cải thiện. Tác vụ hằng ngày tự dựng 10 hồ sơ/ngày mà chưa có gì chặn dữ liệu sai.
**Đã làm:**
- `scripts/kiem_tra_dn.py`: kiểm tra mọi hồ sơ. LỖI (chặn PR): số không nguồn, nguồn không URL hợp lệ, tỷ lệ ngoài [0,100], tổng sở hữu >100%, tệp thiếu. CẢNH BÁO: nguồn không ngày, nguồn khai mà không dùng, sở hữu cũ >365 ngày, kỳ tài chính cũ >8 tháng, thiếu lãnh đạo/cổ đông, quan hệ tin cậy trung bình. `--ghi` xuất `data/chat-luong-dn.json` (độ mới dữ liệu từng mã) cho giao diện.
- `scripts/kiem_tra_link.py` + `.github/workflows/kiem-tra-dn.yml` (tệp workflow MỚI, không sửa workflow cũ): chạy kiểm tra quy tắc trên mọi PR sửa `data/dn/`; thứ Hai hằng tuần thử mọi link nguồn, có link chết thì mở Issue nhãn `claude`.
- Sửa dữ liệu: URL BCTN Vingroup có dấu cách (mã hóa %20); thêm lãnh đạo cho VNM, SAB, MWG, GVR (4 nguồn mới, 2026).
**Kết quả:** 30 hồ sơ: 0 lỗi, 41 cảnh báo (trước: 2 lỗi, 45 cảnh báo).
**Cho Antigravity:** có thể đọc `data/chat-luong-dn.json` để hiện "Số liệu sở hữu tại …" trên trang hồ sơ (Issue #53).

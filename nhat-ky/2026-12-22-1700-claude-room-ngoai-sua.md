## 2026-12-22 · Claude · Issue #69 (sửa sau PR #70)
Đã làm: lượt Actions 09:34 UTC báo "room ngoại lỗi: không có data/dn/danh-sach.json" vì workflow chỉ lấy `scripts`, `data/live`, `data/von-ngoai`. Chuyển danh sách 101 mã sang `data/von-ngoai/ma-room.json`. Workflow cũng không chép `room-ngoai.json` từ nhánh live về, nên `room_ngoai.py` tự đọc tệp lượt trước bằng `git fetch origin live` để không hỏi HOSE mỗi 30 phút.
Đã kiểm tra: dựng lại đúng bố cục sparse của workflow trong /tmp, chạy `von_ngoai.py live data`: 98/101 mã, phiên 22/12, `ROOM` rời khỏi `chua_co`.
Chưa chắc: vẫn chưa biết HOSE có chặn IP của GitHub Actions không; lượt chạy sau khi gộp sẽ trả lời.

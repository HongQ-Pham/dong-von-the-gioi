## 2026-12-22 · Claude · Issue #69
Đã làm: thêm `scripts/room_ngoai.py` lấy room ngoại theo mã từ HOSE (api.hsx.vn, trang "Nước ngoài" của từng mã) cho 101 công ty HOSE trong `data/dn/danh-sach.json`, ghi `live/room-ngoai.json`. `von_ngoai.py` gọi nó mỗi lượt (không thêm bước workflow) và đưa tóm tắt vào khóa `room` của `von-ngoai.json`; có số thì bỏ `ROOM` khỏi `chua_co`. Chỉ hỏi HOSE sau 15:30 giờ VN, mỗi phiên một lần, cách nhau ít nhất 3 giờ.
Đã kiểm tra: chạy thật 22/12/2026: 98/101 mã, phiên 21/12. Đối chiếu VCB: room tổng 2.506.702.528 = 30% của 8,36 tỷ cổ phiếu; MWG còn 500 cổ phiếu (hết room, khớp thông tin công khai). GVR, PET, HNA: HOSE trả room tổng 0 và room còn âm, nên bỏ qua và ghi lý do trong `bo_qua`. Lượt có tệp phiên trước thì không hỏi mạng.
Chưa chắc / để lại cho người sau:
- Ngân hàng Nhà nước: sbv.gov.vn trả 403 (tường lửa F5) cho truy cập không phải trình duyệt; chưa có bước lấy tỷ giá trung tâm, liên ngân hàng, OMO. Lý do ghi lại trong `chua_co`.
- VSDC: vsd.vn chuyển sang vsdc.vn; chưa tìm thấy tệp room công khai đọc được bằng máy. HOSE là nguồn thay thế cho mã sàn HOSE; HNX/UPCoM chưa có.
- Chưa chạy thử trên máy GitHub Actions (đặt ở Mỹ): nếu HOSE chặn IP nước ngoài thì `room` = null và `ROOM` vẫn ở `chua_co`.
- Phản hồi của HOSE có cả giá trị mua bán khối ngoại theo mã (dữ liệu có phí): script không lưu phần đó.

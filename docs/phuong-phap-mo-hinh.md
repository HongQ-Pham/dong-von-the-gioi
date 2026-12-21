# Phương pháp và độ chính xác của ba mô hình

Trang này dành cho người dùng chuyên môn: mỗi mô hình làm gì, học từ số nào, chấm ngoài mẫu ra sao, và **nên tin đến mức nào**. Số liệu lấy từ `data/model_risk.json` (cập nhật 18/12/2026). Đây không phải khuyến nghị đầu tư.

## Kết luận nhanh

| Mô hình | Câu hỏi | Độ chính xác ngoài mẫu | Nên dùng để |
|---|---|---|---|
| 1. Sốc rút vốn qua mạng lưới ngân hàng | Khi ngân hàng nước A rút vốn ở nơi khác, nước vay nhiều của A có bị rút theo không? | Có tác động thật (hệ số 0,31, t = 3,6 theo cụm nước), nhưng chỉ giải thích rất ít biến động (r = 0,065) | Xem **mức phơi nhiễm**, không dùng để dự báo con số |
| 2. Xác suất ngân hàng nước ngoài rút vốn | Năm tới dư nợ ngân hàng nước ngoài vào một nước có giảm hơn 15% không? | AUC 0,64 (khoảng 80%: 0,61–0,68); nhóm 20% rủi ro cao nhất thực tế bị rút 17,8%, nhóm thấp nhất 5,2% | **Xếp hạng tương đối** giữa các nước; không đọc xác suất từng nước như con số chính xác |
| 3. Dòng tiền khối ngoại trên HOSE theo tuần | Tuần tới khối ngoại mua hay bán ròng, bao nhiêu? | Đoán đúng chiều 71,3% so với 70,9% nếu luôn đoán "bán ròng"; R² 0,21 | **Thử nghiệm**. Gần như không hơn cách đoán đơn giản nhất |

## 1. Sốc rút vốn qua mạng lưới ngân hàng

- **Dữ liệu:** dư nợ ngân hàng theo từng cặp nước cho vay – nước vay, BIS Locational Banking Statistics (`data/cap_bank.json`), 1990–2025.
- **Cách làm:** với mỗi nước vay *i* và năm *t*, đo xem các ngân hàng cho vay *i* đã rút hay tăng vốn ở **mọi nước khác trừ i** (để tránh đo vòng), có trọng số theo phần của từng bên cho vay trong dư nợ của *i*. So với thay đổi dư nợ thực tế vào *i*, sau khi trừ trung bình từng năm (loại cú sốc chung toàn cầu).
- **Kết quả:** 4.104 quan sát, 161 nước. Hệ số 0,31, t = 3,6 với sai số chuẩn theo cụm nước: có lan truyền thật. Nhưng r = 0,065: phần lớn biến động dư nợ của một nước do yếu tố khác.
- **Giới hạn:** BIS giữ kín tên một phần nước cho vay; nước không báo cáo thì không vào mô hình. Script: `scripts/mo-hinh-rui-ro/m1t.py`.

## 2. Xác suất ngân hàng nước ngoài rút vốn năm tới

- **Sự kiện:** dư nợ ngân hàng nước ngoài vào một nước năm sau thấp hơn 85% năm nay. Tỷ lệ nền 11,1% (5.654 quan sát nước–năm, từ 1983).
- **Biến:** tăng dư nợ 1 năm và 3 năm, dư nợ trên GDP, GDP đầu người, tăng trưởng, lạm phát, nợ công, cán cân ngân sách, cán cân vãng lai, quy mô GDP. Số vĩ mô trong `data/macro.json`.
- **Mô hình:** hồi quy logistic có điều chuẩn (C = 0,3), chặn giá trị cực đoan ở phân vị 2% và 98%.
- **Chấm ngoài mẫu:** với mỗi năm 2003–2024 chỉ học từ các năm trước đó rồi dự báo năm đó. AUC 0,642; khoảng 80% bằng bootstrap theo nước: 0,605–0,677. Brier 0,0964 so với 0,0985 nếu luôn đoán tỷ lệ nền.
- **Hiệu chỉnh** (dự báo trung bình → thực tế, theo năm nhóm): 3,7% → 5,2%; 6,6% → 7,3%; 9,5% → 9,8%; 13,0% → 15,4%; 20,4% → 17,8%.
- **Đọc thế nào:** mô hình xếp hạng được (nhóm cao nhất bị rút nhiều gấp khoảng 3,4 lần nhóm thấp nhất), nhưng sức phân biệt chỉ ở mức trung bình. Việt Nam năm 2026: 5,2%, thấp hơn tỷ lệ nền.
- Script: `scripts/mo-hinh-rui-ro/m2.py`, `m2b.py`.

## 3. Dòng tiền khối ngoại trên HOSE theo tuần

- **Dữ liệu:** giá trị mua bán ròng của khối ngoại theo tuần (nhánh `lich-su`), cùng VIX, chỉ số USD, lợi suất Mỹ 10 năm, S&P 500, USD/VND.
- **Mô hình:** hồi quy tuyến tính trên quán tính (tuần trước, trung bình 4 tuần), thử thêm các yếu tố toàn cầu.
- **Chấm ngoài mẫu:** học tối thiểu 104 tuần, mỗi tuần chỉ dùng số đến tuần trước; dự báo được ghi trước khi có kết quả và không sửa lại (`du-bao.csv`). 296 tuần đã chấm, đến 18/12/2026.
- **Kết quả:** R² 0,208; thêm yếu tố toàn cầu không cải thiện (0,203), không yếu tố nào có ý nghĩa thống kê (|t| ≤ 1,53). Đoán đúng chiều 71,3%, trong khi luôn đoán "bán ròng" đã đúng 70,9%. Khoảng dự báo 80% chứa đúng 83,2% kết quả thực tế, tức hiệu chỉnh được. Brier 0,179 so với 0,202 nền.
- **Đọc thế nào:** khoảng dự báo dùng được để biết biên độ hợp lý; còn dự báo chiều gần như không có giá trị. Nên ghi "thử nghiệm" trên giao diện.
- Script: `scripts/mohinh.py`, `scripts/yeuto.py`.

## Còn thiếu

- Ghi rõ nguồn gốc từng chuỗi trong `data/macro.json`. Hiện chưa có script dựng tệp này trong kho, cần bổ sung.
- Kiểm định mô hình 2 riêng cho nhóm nước mới nổi châu Á.

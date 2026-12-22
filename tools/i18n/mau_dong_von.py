"""Mẫu dịch cho bảng Dòng vốn (index.html: Dòng vốn, Địa phương, Ai đầu tư, Ngành, Vĩ mô).
Dựng vào i18n/en-dong-von.json cùng tools/i18n/dong-von.tsv. Thứ tự quan trọng: mẫu neo (^...$) trước, mẫu thay một phần sau."""
N = r'(-?[\d.,]+)'
# Tên ngành: thay trong chuỗi, dài trước ngắn sau, để danh sách "A, B, C" dịch đúng từng ngành.
NGANH = [
 ('Giáo dục, xã hội, hành chính', 'Education, social, public administration'),
 ('Trung tâm dữ liệu, công nghệ số', 'Data centres, digital tech'),
 ('Ô tô, xe điện, linh kiện', 'Autos, EVs, components'),
 ('Thương mại, dịch vụ khác', 'Trade, other services'),
 ('Công nghiệp chế tạo khác', 'Other manufacturing'),
 ('Kim loại, khai khoáng', 'Metals, mining'),
 ('Giao thông, kho vận', 'Transport, logistics'),
 ('Tài chính, ngân hàng', 'Finance, banking'),
 ('Bất động sản, xây dựng', 'Real estate, construction'),
 ('Nông nghiệp, thực phẩm', 'Agriculture, food'),
 ('Hóa chất, vật liệu', 'Chemicals, materials'),
 ('Bán dẫn, điện tử', 'Semiconductors, electronics'),
 ('Ngân sách, xử lý nợ', 'Budget support, debt relief'),
 ('Điện nước đô thị', 'Urban utilities'),
 ('Y tế, dược', 'Health, pharma'),
 ('Năng lượng', 'Energy'),
]
PAT_DV = [
 # câu cố định có số
 [rf'^Thứ (\d+) từ cao xuống trong (\d+) nước(\.?)$', 'Rank $1 of $2 countries, highest first$3'],
 [rf'^{N} tháng$', '$1 months'],
 [r'^Xem thêm ([\d.,]+) trong ([\d.,]+) còn lại$', 'Show $1 more of $2 remaining'],
 [r'^([\d.,]+) dự án$', '$1 projects'],
 [r'^Vốn từ (.+) \((\d+) nơi\)$', 'Capital from $1 ($2 places)'],
 [r'^Đầu tư trực tiếp \(FDI\), đang nắm giữ cuối năm (\d{4}) \(tổng theo UNCTAD\)\. ([\d.,]+) nơi gửi vốn có số liệu\.$',
  'Foreign direct investment (FDI), stock at end-$1 (UNCTAD total). $2 source economies with data.'],
 [r'^Đầu tư trực tiếp \(FDI\), đang nắm giữ cuối năm (\d{4}),? cộng từ các cặp nước\. ([\d.,]+) nơi nhận vốn có số liệu\.$',
  'Foreign direct investment (FDI), stock at end-$1, summed from country pairs. $2 destination economies with data.'],
 [r'^Đầu tư trực tiếp \(FDI\), đang nắm giữ cuối năm (\d{4}),? cộng từ các cặp nước\. ([\d.,]+) nơi gửi vốn có số liệu\.$',
  'Foreign direct investment (FDI), stock at end-$1, summed from country pairs. $2 source economies with data.'],
 [r'^Không có số liệu đầu tư trực tiếp \(fdi\) (vào|ra) của (.+) năm (\d{4})\.$', lambda: None],
 [r'^Không có số liệu đầu tư trực tiếp \(fdi\) vào của (.+) năm (\d{4})\.$', 'No inward direct investment (FDI) data for $1 in $2.'],
 [r'^Không có số liệu đầu tư trực tiếp \(fdi\) ra của (.+) năm (\d{4})\.$', 'No outward direct investment (FDI) data for $1 in $2.'],
 [r'^IMF và World Bank không có số vĩ mô của (.+?)\.?\.$', 'The IMF and World Bank have no macro data for $1.'],
 [r'^Đầu tư trực tiếp \(FDI\), đang nắm giữ cuối năm (\d{4}), cộng mọi cặp nước có số liệu\. Dưới đây là (\d+) cặp lớn nhất; bấm một nước trên địa cầu để xem chi tiết\.$',
  'Foreign direct investment (FDI), stock at end-$1, summed over all country pairs with data. Below are the $2 largest pairs; click a country on the globe for details.'],
 [r'^Vốn nhà nước Trung Quốc cho vay, viện trợ, (\d{4})–(\d{4}), đã định vị được tới ([\d.,]+) tỉnh, bang của (\d+) nước\. Bấm một nước để xem riêng\. Chỉ có Trung Quốc vì chưa nguồn mở nào theo dõi nước khác tới từng tỉnh\.$',
  'Chinese state lending and aid, $1–$2, geolocated to $3 provinces/states in $4 countries. Click a country to see it alone. Only China is shown because no open source tracks other lenders down to province level.'],
 [r'^Vốn nhà nước Trung Quốc cho vay, viện trợ, (\d{4})–(\d{4}), đã định vị được tới ([\d.,]+) tỉnh, bang\. Chỉ có Trung Quốc vì chưa nguồn mở nào theo dõi nước khác tới từng tỉnh\.$',
  'Chinese state lending and aid, $1–$2, geolocated to $3 provinces/states. Only China is shown because no open source tracks other lenders down to province level.'],
 [r'^Chưa có số theo địa phương cho (.+)\. Nguồn toàn cầu duy nhất có tọa độ từng dự án mà tôi dùng được là AidData: vốn nhà nước Trung Quốc vào 137 nước thu nhập thấp và trung bình\. Bấm Việt Nam để xem vốn từ nhiều nước\.$',
  'No sub-national data for $1. The only global source with project-level coordinates available here is AidData: Chinese state finance in 137 low- and middle-income countries. Click Vietnam to see capital from many countries.'],
 [r'^(.+) không có số FDI theo ngành trong bảng OECD\. Dưới đây là ngành của$', '$1 has no FDI-by-sector data in the OECD table. Below are the sectors of'],
 [rf'^(tăng|giảm) {N}% so với cùng kỳ$', lambda: None],  # thay bằng 2 mẫu dưới (giữ chỗ)
 [rf'^tăng {N}% so với cùng kỳ\. Biết vốn từ: (.+)$', 'up $1% year on year. Known sources: $2'],
 [rf'^giảm {N}% so với cùng kỳ\. Biết vốn từ: (.+)$', 'down $1% year on year. Known sources: $2'],
 [rf'^tăng {N}% so với cùng kỳ\. Chưa có chi tiết theo nước$', 'up $1% year on year. No breakdown by country yet'],
 [rf'^giảm {N}% so với cùng kỳ\. Chưa có chi tiết theo nước$', 'down $1% year on year. No breakdown by country yet'],
 [rf'^tăng {N}% so với cùng kỳ$', 'up $1% year on year'],
 [rf'^giảm {N}% so với cùng kỳ$', 'down $1% year on year'],
 [rf'^Tổng cả nước (\d+) tháng (\d{{4}}): {N} tỷ USD\. Đây là vốn đăng ký, không phải tiền đã giải ngân\. Nguồn bảng tỉnh:$',
  'National total, first $1 months of $2: USD $3 billion. This is registered capital, not money disbursed. Provincial table source:'],
 [r'^; báo chỉ nêu riêng (\d+) nơi đầu\.$', '; the press names only the top $1.'],
 [r'^(\d+) dòng chi tiết:$', '$1 detail rows:'],
 [r'^(\d+)\. Trước khi trích dẫn, mở bài gốc và tìm bản công bố của cơ quan\.$', '$1. Before citing, open the original article and find the agency release.'],
 [r'^(.+), (\d{1,2}/\d{1,2}/\d{4}), theo Cục Đầu tư nước ngoài$', '$1, $2, citing the Foreign Investment Agency'],
 [rf'^\${N}B lũy kế$', '$$1B cumulative'],
 [rf'^\${N}B, năm (\d{{4}}) và (\d+) tháng đầu (\d{{4}})\. Chỉ các dự án lớn nhất, không phải toàn bộ\.$',
  '$$1B, $2 and the first $3 months of $4. Largest projects only, not the full total.'],
 [r'^UNCTAD, năm (\d{4}) và (\d+) tháng đầu (\d{4})\. Là số công bố, chưa phải tiền đã chuyển\.$',
  'UNCTAD, $1 and the first $2 months of $3. Announced figures, not money transferred.'],
 [r'^UNCTAD, năm (\d{4})$', 'UNCTAD, $1'],
 [r'^AEI, (\d{4}) đến (\d{1,2}/\d{4})\.$', 'AEI, $1 to $2.'],
 [r'^AEI, (\d{4}) đến (\d{1,2}/\d{4})\. Đây là hợp đồng xây dựng, không phải vốn đổ vào\.$', 'AEI, $1 to $2. These are construction contracts, not capital inflows.'],
 [r'^AidData, (\d{4})–(\d{4})\. Gồm ngân hàng và cơ quan nhà nước\.$', 'AidData, $1–$2. Includes state banks and agencies.'],
 [r'^(\d+) nền kinh tế, (\d{4}), IMF dự báo\. Cột trên địa cầu:$', '$1 economies, $2, IMF forecast. Bars on the globe:'],
 [r'^Số (\d{4}) là IMF dự báo, công bố tháng (\d{1,2}/\d{4})$', '$1 figures are IMF forecasts, published $2'],
 [r'^Số mới nhất là năm (\d{4})$', 'Latest figure is for $1'],
 [r'^([\d.,]+) giao dịch có tên vào (.+), (\d{4})–(\d{4}), xếp theo số tiền\. Không đổi theo cột thời gian\. Đây chỉ là phần công khai\.$',
  '$1 named deals into $2, $3–$4, ranked by value. Not tied to the timeline. Public deals only.'],
 [r'^Không có giao dịch nào có tên vào (.+) trong các nguồn công khai đang dùng\.$', 'No named deals into $1 in the public sources used.'],
 [r'^Dự án lớn báo chí nêu tên, (\d{4})$', 'Major projects named in the press, $1'],
 [r'^FDI đã giải ngân, (\d+) tháng (\d{4})$', 'FDI disbursed, first $1 months of $2'],
 [r'^FDI đăng ký mới và tăng thêm, (\d+) tháng (\d{4})$', 'FDI newly registered and added, first $1 months of $2'],
 [r'^FDI đăng ký lũy kế đến (\d{1,2}/\d{1,2}/\d{4})$', 'Cumulative registered FDI to $1'],
 [rf'^, chưa gồm {N} tỷ góp vốn, mua cổ phần\. Đăng ký là lời hứa, không phải tiền đã vào\.$', ', excluding $1 billion of capital contributions and share purchases. Registration is a pledge, not money received.'],
 [rf'^Riêng vận tải, kho bãi có {N} tỷ cấp mới, trong đó báo chí gắn {N} tỷ với cảng Cần Giờ$', 'Transport and warehousing alone had $1 billion in new licences, of which the press ties $2 billion to Can Gio port'],
 [rf'^, đã thực hiện khoảng {N} tỷ\.$', ', of which about $1 billion has been realised.'],
 [r'^Vốn ODA giải ngân cho Việt Nam năm (\d{4}), sáu nước tài trợ\. Số sau mỗi ngành là triệu USD\.$', 'ODA disbursed to Vietnam in $1, six donor countries. The number after each sector is USD million.'],
 [r'^Nền kinh tế sống bằng ngành nào, (\d{4})$', 'What the economy lives on, $1'],
 [r'^Vốn FDI đang nằm ở ngành nào, cuối (\d{4})$', 'Where the FDI stock sits by sector, end-$1'],
 [r'^Vốn ngoại đăng ký (\d+) tháng (\d{4}) theo địa phương\. Không cơ quan nào công bố bảng nước gửi × tỉnh × ngành, nên phần chi tiết ghép từ báo cáo của từng tỉnh và báo chí, mỗi dòng có ngày và nguồn\. Bấm một nơi để xem\.$',
  'Registered foreign capital, first $1 months of $2, by province. No agency publishes a source country × province × sector table, so details are pieced together from provincial reports and the press, each row dated and sourced. Click a place to see it.'],
 [r'^Không có số liệu đầu tư trực tiếp \(fdi\) ra của (.+) năm (\d{4})\. Nhiều nước, trong đó có Việt Nam, không báo cáo vốn ra theo từng nước\.$',
  'No outward direct investment (FDI) data for $1 in $2. Many countries, Vietnam included, do not report outflows by destination.'],
 [r'^Các nước đầu tư báo cáo tổng \$([\d.,]+)T, cao hơn \$([\d.,]+)T theo UNCTAD, do khác cách định giá và vốn đi vòng\.$',
  'Investor countries report a total of $$1T, above the $$2T from UNCTAD, because of valuation differences and round-tripping.'],
 [r'^Chính phủ (.+) → (.+)$', 'Government of $1 → $2'],
 # hàng giao dịch: "từ X · ngành · năm", "nhiều nước → X · …"
 [r'^từ (.+)$', 'from $1'],
 [r'^nhiều nước$', 'multiple countries'],
 [r'^vốn nhiều nước$', 'capital from multiple countries'],
 # dự án AidData: mô tả tiếng Anh của nguồn + trạng thái tiếng Việt
 [r'(\S) cho vay, viện trợ$', '$1 loan, aid'],
 [r'(\S) cho vay, đã xong$', '$1 loan, completed'],
 [r'(\S) cho vay, đang làm$', '$1 loan, in progress'],
 [r'(\S) cho vay, mới cam kết$', '$1 loan, pledged'],
 [r'(\S) viện trợ, đã xong$', '$1 grant, completed'],
 [r'(\S) viện trợ, đang làm$', '$1 grant, in progress'],
 [r'(\S) viện trợ, mới cam kết$', '$1 grant, pledged'],
 # "Đối tác: X. <ngành>, nắm N%"
 [rf', nắm {N}%$', ', $1% stake'],
 [rf'\. nắm {N}%$', '. $1% stake'],
]
# tên ngành trong chuỗi (danh sách, sau "·"...)
for vi, en in NGANH:
    PAT_DV.append([rf'(?<![\p{{L}}]){vi}(?![\p{{L}}])', en])
PAT_DV = [p for p in PAT_DV if isinstance(p[1], str)]
PAT_DV += [
 [r'^Các nước đầu tư báo cáo tổng \$([\d.,]+)([TBM]), cao hơn \$([\d.,]+)([TBM]) theo UNCTAD, do khác cách định giá và vốn đi vòng\.$',
  'Investor countries report a total of $$1$2, above the $$3$4 from UNCTAD, because of valuation differences and round-tripping.'],
 [r'^([\d.,]+) giao dịch có tên trên toàn cầu\. Bấm một nước trên địa cầu để xem riêng\. Đây chỉ là phần công khai\.$', '$1 named deals worldwide. Click a country on the globe to see it alone. Public deals only.'],
 [r'^(.+) không có số FDI theo ngành trong bảng OECD\. Cũng không có dự án công ty nào có tên trong các nguồn đang dùng\.$', '$1 has no FDI-by-sector data in the OECD table, and no named company projects in the sources used.'],
 [r'^dự án công ty có tên, (\d{4})–(\d{4})\. Phần lớn là công ty Trung Quốc vì chỉ họ được theo dõi từng giao dịch\.$', 'named company projects, $1–$2. Mostly Chinese companies, as only they are tracked deal by deal.'],
 [r'^\. Mỗi vạch mờ là một nước, vạch sáng là (.+)\. Bấm một chỉ số để dựng cột trên địa cầu\. Cột trên địa cầu:$', '. Each faint tick is a country; the bright tick is $1. Click an indicator to raise bars on the globe. Bars on the globe:'],
 [r'^, do cơ quan thống kê nước này báo cáo cho OECD\. Phần lớn "tài chính" ở đây là công ty vỏ giữ vốn cho nước khác\.$', ', as reported to the OECD by this country\'s statistics office. Most "finance" here is shell companies holding capital for other countries.'],
 [r'^, do cơ quan thống kê nước này báo cáo cho OECD\. Giữ kín số của: (.+)\.$', ', as reported to the OECD by this country\'s statistics office. Figures withheld for: $1.'],
]
# Nhãn ngắn sau tên đối tác ("Aramco. khí", "LG. ô tô, lốp, pin, nắm 20%") và danh sách ngành ODA ("giao thông 180, y tế 15")
NHAN = [('ô tô, lốp, pin','autos, tyres, batteries'),('cảng, vận tải biển','ports, shipping'),('trung tâm dữ liệu','data centres'),
 ('điện tái tạo','renewable power'),('thủy điện','hydropower'),('bất động sản','real estate'),('xây dựng','construction'),('dệt may','textiles'),
 ('ngân hàng','banking'),('viễn thông','telecoms'),('hàng không','aviation'),('đường sắt','railways'),('nhôm','aluminium'),('thép','steel'),
 ('khí','gas'),('dầu','oil'),('than','coal'),('gỗ','timber')]
ODA = [('quản trị nhà nước, xã hội','governance, social'),('cấp nước, vệ sinh','water, sanitation'),('nông, lâm, ngư nghiệp','agriculture, forestry, fishing'),
 ('ngân hàng, tài chính','banking, finance'),('giao thông','transport'),('giáo dục','education'),('y tế','health'),('năng lượng','energy'),
 ('đa ngành','multi-sector'),('môi trường','environment')]
for vi, en in NHAN:
    PAT_DV.append([rf'(?<=\. |, |^){vi}(?=, |$)', en])
for vi, en in ODA:
    PAT_DV.append([rf'(?<=, |^){vi}(?= \d)', en])
PAT_DV.append([r'(?<=\. |, |^)nắm ([\d.,]+%(?:, [\d.,]+%)*)$', '$1 stake'])
# Mẫu neo (^...$) chạy TRƯỚC mẫu chung của en.json (khóa "pat_dau"), mẫu thay một phần chạy sau.
# Báo cáo 60 giây (dn.js): số đã được định dạng kiểu Anh trước khi ghép câu, nên giữ nguyên nhóm số ($=1)
PAT_DV += [
    [r'^Cổ đông công ty mẹ: ([\d.,]+) tỷ đồng$', 'Parent shareholders: VND $=1 billion'],
    [r'^Tiền cuối kỳ: ([\d.,]+) tỷ đồng$', 'Ending cash: VND $=1 billion'],
    [r'^(.+), (\d+)T/(\d{4})$', '$1, $2M/$3'],   # nhãn mảng kinh doanh: "<tên mảng>, 9T/2026"
]
PAT_DAU = [p for p in PAT_DV if p[0].startswith('^')]
PAT_DV = [p for p in PAT_DV if not p[0].startswith('^')]

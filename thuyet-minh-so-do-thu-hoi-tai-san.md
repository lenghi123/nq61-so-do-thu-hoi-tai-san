# Quy trình thu hồi tài sản không qua kết tội: sơ đồ và thuyết minh

Căn cứ: Nghị quyết số 61/2026/QH16 (NQ) và dự thảo Thông tư liên tịch bản chốt 12h ngày 23.12.2026 (TT). Mã C là ô cam, mã Đ là ô đỏ trên sơ đồ. Số mẫu từ 17 trở đi là số đề xuất, chưa có trong dự thảo.

```mermaid
---
title: QUY TRÌNH THU HỒI TÀI SẢN KHÔNG QUA KẾT TỘI (NQ 61/2026/QH16 và dự thảo TTLT ngày 23.12.2026)
config:
  theme: base
  themeVariables:
    fontFamily: "Arial, sans-serif"
    fontSize: "15px"
    lineColor: "#475569"
    edgeLabelBackground: "#FFFFFF"
  flowchart:
    htmlLabels: true
    wrappingWidth: 520
    nodeSpacing: 48
    rankSpacing: 64
    curve: step
---
flowchart TD

%% ===== CHÚ GIẢI =====
subgraph CG["CHÚ GIẢI"]
  direction LR
  G1["Bước đã có biểu mẫu<br/>TSKKT trong dự thảo"]:::mau
  G2["Bước có quy định,<br/>không có biểu mẫu riêng"]:::buoc
  G3["Bước theo BLTTDS,<br/>BLTTHS, Luật THADS"]:::luat
  G4["CAM (C): thiếu bước hoặc thiếu<br/>biểu mẫu, đề xuất bổ sung"]:::cam
  G5["ĐỎ (Đ): quy định<br/>chưa phù hợp"]:::do
  G1 ~~~ G2 ~~~ G3 ~~~ G4 ~~~ G5
end

%% ===== GIAI ĐOẠN 1 =====
subgraph S1["GIAI ĐOẠN 1. ĐỀ NGHỊ THU HỒI TỪ VỤ ÁN HÌNH SỰ (Điều 5 đến Điều 10)"]
  A0(["Vụ án về rửa tiền, kinh tế, tham nhũng, chức vụ<br/>Hành vi phạm tội từ 01/3/2027 (Đ.5)"]):::buoc
  A1["<b>Cơ quan THTT hình sự</b><br/>Xác minh, lập danh mục tài sản không phải vật chứng;<br/>kê biên, phong tỏa khi có căn cứ (Đ.8 k1)"]:::buoc
  A2["<b>Cơ quan THTT hình sự</b> ra một trong các quyết định:<br/>hủy bỏ QĐ khởi tố, tạm đình chỉ, đình chỉ<br/>(NQ Đ.7, Đ.8 k1; TT Đ.8 k2)"]:::buoc
  C1["<b>C1. Bổ sung</b> nội dung bắt buộc của quyết định:<br/>duy trì kê biên, phong tỏa theo NQ Đ.16 k2<br/>(BLTTHS 2026 Đ.142 buộc hủy bỏ khi đình chỉ)"]:::cam
  A3{"Có tài sản thuộc<br/>phạm vi NQ Đ.6?"}:::qd
  A4["<b>Cơ quan THTT hình sự</b> gửi văn bản đề nghị kèm hồ sơ<br/>trong 30 ngày kể từ ngày ra quyết định (Đ.9 k1)<br/><b>Mẫu 01/TSKKT</b><br/>Danh mục tài liệu chuyển giao: đề xuất Mẫu 18"]:::mau
  A5["<b>VKS THQCT, KSĐT</b> lập văn bản đề nghị,<br/>báo cáo đánh giá nguồn gốc, dòng tiền<br/>khi VKS là cơ quan ra quyết định (Đ.10)<br/><b>Mẫu 01/TSKKT</b>"]:::mau
  A6["<b>VKS THQCT</b> yêu cầu cơ quan THTT gửi đề nghị;<br/>cơ quan THTT thực hiện hoặc trả lời<br/>trong 05 ngày làm việc (Đ.9 k6)<br/><b>Chưa có mẫu: đề xuất Mẫu 17</b>"]:::cam
  A7{"Cơ quan THTT<br/>phản hồi?"}:::qd
  D2["<b>Đ2. VKS THQCT tự gửi đề nghị thay</b> (Đ.9 k6)<br/>Vướng NQ Đ.8 k2, Đ.15 k1 và TT Đ.3 k1:<br/>chủ thể đề nghị là cơ quan đã ra quyết định"]:::do
  C2["<b>C2. Bổ sung</b> xử lý đề nghị gửi quá 30 ngày:<br/>VKS vẫn tiếp nhận, yêu cầu nêu lý do chậm"]:::cam
  E1(["KẾT THÚC<br/>Không áp dụng NQ 61;<br/>xử lý tài sản theo BLTTHS"]):::ket
end

A0 --> A1 --> A2 --> C1 --> A3
A3 -->|"Có"| A4
A3 -->|"Có, VKS là cơ quan ra QĐ"| A5
A3 -->|"Có, nhưng không gửi đề nghị"| A6
A6 --> A7
A7 -->|"Gửi đề nghị"| A4
A7 -->|"Từ chối không có căn cứ"| D2
A4 -.->|"Quá 30 ngày"| C2

%% ===== GIAI ĐOẠN 2 =====
subgraph S2["GIAI ĐOẠN 2. BIỆN PHÁP KHẨN CẤP TẠM THỜI (Điều 17, Điều 18) - có thể tiến hành trước hoặc song song với thụ lý"]
  B1["<b>Cơ quan THTT hình sự</b> đề nghị VKS ngay sau khi ra quyết định,<br/>nếu tài sản đang bị kê biên, phong tỏa (Đ.17 k1)<br/><b>Mẫu 07/TSKKT</b>"]:::mau
  D1["<b>Đ1. Duy trì cả tạm ngừng giao dịch</b> (Đ.17 k1, k4)<br/>NQ Đ.16 k2 chỉ cho duy trì kê biên, phong tỏa;<br/>BLTTHS 2026 Đ.117 giới hạn 02 tháng, gia hạn 02 tháng"]:::do
  B2{"<b>VKS</b> xem xét<br/>trong 48 giờ<br/>(Đ.17 k2)"}:::qd
  B3["<b>VKS</b> trả lời ngay, nêu rõ lý do (Đ.17 k2b)<br/><b>Chưa có mẫu: đề xuất Mẫu 20</b>"]:::cam
  B4["<b>VKS</b> đề nghị Tòa án áp dụng BPKCTT<br/>(Đ.17 k2a, Đ.18 k1)<br/><b>Mẫu 08/TSKKT</b>"]:::mau
  B5{"<b>Tòa án</b> quyết định<br/>trong 48 giờ<br/>(Đ.17 k3)"}:::qd
  B6["<b>Tòa án</b> ra QĐ áp dụng BPKCTT;<br/>cơ quan THTT hình sự hủy bỏ<br/>kê biên, phong tỏa (nếu có) (Đ.17 k3, k5)"]:::buoc
  C5["<b>C5. Bổ sung</b> BPKCTT ngay trong giai đoạn xem xét<br/>đối với tài sản <b>chưa</b> bị kê biên,<br/>trước khi thông báo thụ lý (NQ Đ.16 k1)<br/>Dùng Mẫu 08/TSKKT"]:::cam
  C6["<b>C6. Bổ sung</b> gửi QĐ cho cơ quan THADS;<br/>cơ quan THADS ra QĐ thi hành ngay<br/>(BLTTDS Đ.139; Luật THADS 2025 Đ.33 k3b)"]:::cam
  C7["<b>C7. Bổ sung</b> khi Tòa án không chấp nhận:<br/>VKS kiến nghị trong 03 ngày làm việc (BLTTDS Đ.140);<br/>ghi rõ đến khi nào thì hết duy trì kê biên"]:::cam
  C8["<b>C8. Bổ sung</b> thời hạn của BPKCTT trước khởi kiện<br/>và thủ tục hủy bỏ khi ra Mẫu 03, đình chỉ xem xét<br/>hoặc hết hạn mà không khởi kiện<br/>(Đ.18 k2 mới có: không khởi kiện, rút, không còn cần thiết)<br/>Dùng Mẫu 08/TSKKT (hủy bỏ)"]:::cam
  E2(["KẾT THÚC BPKCTT<br/>Tài sản kê biên, phong tỏa<br/>xử lý theo BLTTHS"]):::ket
end

A3 -->|"Tài sản đang bị kê biên, phong tỏa"| B1
B1 --> B2
B1 -.- D1
B2 -->|"Không đề nghị"| B3
B2 -->|"Có căn cứ, cần thiết"| B4
B4 --> B5
B5 -->|"Chấp nhận"| B6
B5 -->|"Không chấp nhận"| C7
C5 --> B4
B6 --> C6 --> C8
C7 -.->|"Kiến nghị được chấp nhận"| B6

%% ===== GIAI ĐOẠN 3 =====
subgraph S3["GIAI ĐOẠN 3. TIẾP NHẬN, THỤ LÝ ĐỀ NGHỊ TẠI VIỆN KIỂM SÁT (Điều 7, 11, 12, 13)"]
  T1["<b>VKS có thẩm quyền</b> ghi Sổ tiếp nhận trong ngày;<br/>kiểm tra hồ sơ trong 05 ngày làm việc (Đ.12 k1, k2)"]:::buoc
  T2{"Kết quả<br/>kiểm tra?"}:::qd
  D3["<b>Đ3. Chuyển hồ sơ cho VKS có thẩm quyền</b><br/>Đ.11 k4: 03 ngày làm việc, trong khi Đ.12 k2: 05 ngày làm việc;<br/>Đ.11 k4 ghi 'phải chuyển', NQ Đ.10 ghi 'có thể'<br/><b>Chưa có mẫu: đề xuất Mẫu 19</b>"]:::do
  T4["<b>VKS</b> yêu cầu bổ sung hồ sơ;<br/>cơ quan đề nghị bổ sung trong 10 ngày (Đ.12 k2b)<br/><b>Mẫu 02/TSKKT</b>"]:::mau
  C3["<b>C3. Bổ sung</b> hậu quả khi quá 10 ngày không bổ sung<br/>và cách tính thời hạn 03 tháng khi hồ sơ phải bổ sung<br/>(NQ Đ.17 k1 tính từ ngày nhận văn bản đề nghị)"]:::cam
  T5["<b>VKS</b> thông báo không đủ căn cứ,<br/>nêu rõ lý do (Đ.12 k3)<br/><b>Mẫu 03/TSKKT</b>"]:::mau
  T6["<b>VKS thụ lý</b> đề nghị (Đ.12 k2a)"]:::buoc
  T7["<b>Viện trưởng VKS</b> phân công KSV, KTV<br/>ngay sau khi thụ lý (Đ.13 k1)<br/><b>Mẫu 05/TSKKT</b>"]:::mau
  D4["<b>Đ4. Thông báo và đăng tải việc thụ lý</b><br/>trong 05 ngày làm việc (Đ.12 k4) - <b>Mẫu 04/TSKKT</b><br/>Tài sản chưa bị kê biên thì có nguy cơ bị tẩu tán,<br/>vì Đ.18 k1 chỉ cho đề nghị BPKCTT từ khi khởi kiện"]:::do
  C4["<b>C4. Bổ sung</b> thủ tục xem xét lại Mẫu 03, Mẫu 12<br/>theo đề nghị của cơ quan đã đề nghị<br/>(Đ.34 mới có khiếu nại, tố cáo)<br/><b>Đề xuất Mẫu 25</b>"]:::cam
end

A4 --> T1
A5 --> T1
C2 --> T1
D2 --> T1
T1 --> T2
T2 -->|"Không thuộc thẩm quyền"| D3
D3 -->|"VKS nhận hồ sơ kiểm tra lại"| T1
T2 -->|"Hồ sơ chưa đủ"| T4
T4 -->|"Đã bổ sung"| T1
T4 -.->|"Quá hạn"| C3
C3 -.-> T5
T2 -->|"Không đủ căn cứ"| T5
T5 -.-> C4
C4 -.->|"Chấp nhận"| T6
T2 -->|"Đủ căn cứ, đúng thẩm quyền"| T6
T6 --> T7
T6 -->|"Tài sản chưa bị kê biên"| C5
T6 --> D4

%% ===== GIAI ĐOẠN 4 =====
subgraph S4["GIAI ĐOẠN 4. KIỂM TRA, XÁC MINH, QUYẾT ĐỊNH KHỞI KIỆN (Điều 14 đến Điều 21) - 03 tháng, gia hạn 01 lần không quá 02 tháng"]
  X1["<b>Đơn vị kiểm sát dân sự</b> chủ trì,<br/>đơn vị THQCT phối hợp xác minh (Đ.13, Đ.14)"]:::buoc
  X2["<b>VKS</b> yêu cầu cung cấp thông tin, tài liệu;<br/>cơ quan, tổ chức: 10 ngày; Công an: 07 ngày làm việc<br/>(Đ.15, Đ.16) - <b>Mẫu 06/TSKKT</b>"]:::mau
  D5["<b>Đ5. Giám định, định giá, lấy lời khai, đối chất,<br/>thẩm định tại chỗ, ủy thác</b> (Đ.14 k2)<br/>Dự thảo dẫn 'mẫu kèm theo TTLT' nhưng danh mục không có<br/><b>Đề xuất bộ Mẫu 22</b>"]:::do
  C9["<b>C9. Bổ sung</b> trình tự với tài sản ở nước ngoài:<br/>VKS đề nghị Bộ Tư pháp tương trợ dân sự, Bộ Công an truy tìm<br/>(Đ.36 k3, Đ.38 k3 mới nêu trách nhiệm)"]:::cam
  C10["<b>C10. Bổ sung</b> bước kết thúc xác minh:<br/>báo cáo kết quả, đề xuất hướng giải quyết<br/><b>Đề xuất Mẫu 21</b>"]:::cam
  C11["<b>C11. Bổ sung</b> thời hạn báo cáo, trả lời của VKS cấp trên<br/>khi giá trị tài sản thay đổi làm đổi thẩm quyền (Đ.7 k2)<br/>Dùng Mẫu 19 đề xuất"]:::cam
  X5["<b>Viện trưởng VKS</b> gia hạn 01 lần,<br/>không quá 02 tháng (Đ.20 k1)<br/><b>Mẫu 11/TSKKT</b>"]:::mau
  D7["<b>Đ7. 'Tạm dừng việc xem xét'</b><br/>chỉ có ở tên Đ.21, không có căn cứ, thủ tục, mẫu;<br/>NQ 61 không quy định tạm dừng"]:::do
  C12["<b>C12. Bổ sung</b> nghĩa vụ báo cho VKS đang thụ lý<br/>khi vụ án phục hồi hoặc QĐ đình chỉ bị hủy<br/><b>trước</b> khi khởi kiện (Đ.28 k1 chỉ nói đã khởi kiện)<br/><b>Đề xuất Mẫu 23</b>"]:::cam
  X7["<b>VKS</b> đình chỉ việc xem xét, chuyển trả hồ sơ (Đ.21 k2)<br/>gửi trong 03 ngày làm việc - <b>Mẫu 12/TSKKT</b>"]:::mau
  X8{"Kết luận<br/>xác minh?"}:::qd
  X9["<b>VKS</b> ra QĐ không khởi kiện (Đ.21 k1)<br/>gửi trong 03 ngày làm việc - <b>Mẫu 12/TSKKT</b>"]:::mau
  K1["<b>VKS cấp trên</b> phân công VKS khu vực khởi kiện,<br/>chuyển hồ sơ trong 15 ngày (Đ.19 k1)<br/><b>Mẫu 13/TSKKT</b>"]:::mau
  D6["<b>Đ6. Còn dưới 15 ngày thì kéo dài đủ 15 ngày</b> (Đ.19 k2)<br/>Có thể vượt trần 03 + 02 tháng của NQ Đ.17 k1;<br/>dẫn sai 'khoản 1 Điều 19', đúng là khoản 1 Điều 20"]:::do
  K3{"Xác định được<br/>bị đơn?<br/>(NQ Đ.17 k2)"}:::qd
  K4["<b>Viện trưởng VKS</b> ra QĐ khởi kiện<br/>vụ án dân sự (Đ.20 k1, k2)<br/><b>Mẫu 09/TSKKT</b>"]:::mau
  K5["<b>Viện trưởng VKS</b> ra văn bản yêu cầu<br/>giải quyết việc dân sự (Đ.20 k1, k2)<br/><b>Mẫu 10/TSKKT</b>"]:::mau
  K6["<b>VKS</b> gửi Tòa án khu vực có thẩm quyền kèm chứng cứ<br/>trong 03 ngày làm việc; gửi bản sao cho các bên<br/>(Đ.20 k3, Đ.22)"]:::buoc
end

T7 --> X1
D4 --> X1
X1 --> X2 --> C10
X1 --> D5 --> C10
X1 -->|"Tài sản ở nước ngoài"| C9 --> C10
X1 -.->|"Giá trị thay đổi"| C11
C11 -.->|"Chuyển vụ việc"| D3
X1 -.->|"Phức tạp, bất khả kháng"| X5
X5 -.-> C10
X1 -.- D7
X1 -.->|"Vụ án hình sự phục hồi"| C12
C12 --> X7
C10 --> X8
X8 --->|"Không có căn cứ"| X9
X9 -.-> C4
X9 -->|"Nếu đã có BPKCTT"| C8
X7 -->|"Nếu đã có BPKCTT"| C8
T5 -->|"Nếu đã có BPKCTT"| C8
X8 -->|"Có căn cứ, VKS cấp trên<br/>phân công cấp khu vực"| K1
K1 --> D6 --> K3
X8 -->|"Có căn cứ, tự khởi kiện"| K3
K3 -->|"Có"| K4 --> K6
K3 -->|"Không"| K5 --> K6

%% ===== GIAI ĐOẠN 5 =====
subgraph S5["GIAI ĐOẠN 5. THỤ LÝ, GIẢI QUYẾT TẠI TÒA ÁN KHU VỰC (Điều 22 đến Điều 29)"]
  L1{"<b>Tòa án</b> xử lý trong<br/>05 ngày làm việc<br/>(Đ.23 k1)"}:::qd
  L2["<b>VKS</b> bổ sung, làm rõ<br/>trong 10 ngày (Đ.23 k1b)"]:::buoc
  L3["<b>Tòa án</b> chuyển hồ sơ đúng thẩm quyền, báo VKS (Đ.23 k1c)<br/>Không thống nhất: VKS cấp trên có ý kiến<br/>trong 15 ngày (Đ.22 k4)"]:::buoc
  C13["<b>C13. Bổ sung</b> trường hợp Tòa án trả lại hồ sơ<br/>vì lý do khác lý do chứng cứ (Đ.23 k2)<br/>và quyền kiến nghị của VKS (BLTTDS Đ.194)"]:::cam
  L4["<b>Tòa án</b> thụ lý; trong 03 ngày làm việc thông báo và<br/>đăng tải trên Cổng TTĐT TANDTC (Đ.24)"]:::buoc
  L5["<b>VKS</b> gửi QĐ phân công KSV tham gia phiên tòa, phiên họp<br/>trong 05 ngày làm việc từ khi nhận thông báo (Đ.27 k1)<br/><b>Mẫu 14/TSKKT</b>"]:::mau
  D8["<b>Đ8. Cấm bị đơn phản tố đòi Nhà nước thanh toán,<br/>bồi thường</b> (Đ.26 k1); ấn định 30 ngày gửi<br/>yêu cầu độc lập (Đ.24 k2)<br/>Thông tư hạn chế quyền do luật định<br/>(BLTTDS Đ.200, 201; NQ Đ.4 k3, Đ.18 k3)"]:::do
  L6["<b>Tòa án</b> chuẩn bị xét xử, xét đơn; kiểm tra việc<br/>giao nộp chứng cứ; không hòa giải (Đ.25, Đ.26 k1)<br/>Thời hạn theo BLTTDS Đ.203, Đ.366"]:::luat
  C14["<b>C14. Bổ sung</b> khi việc dân sự xác định được bị đơn:<br/>Tòa án đình chỉ, chuyển hồ sơ để VKS khởi kiện (NQ Đ.17 k2)<br/>Cần quy định thời hạn ra Mẫu 09 và giữ nguyên BPKCTT"]:::cam
  D9["<b>Đ9. 'Công nhận' tự nguyện giao nộp</b> (Đ.26 k2)<br/>BLTTDS Đ.212 công nhận trên cơ sở hòa giải,<br/>mà Đ.26 k1 loại trừ hòa giải: chưa rõ thủ tục<br/><b>Đề xuất Mẫu 24</b>"]:::do
  D10["<b>Đ10. Thay đổi, rút yêu cầu phải do Viện trưởng quyết định</b><br/>(Đ.27 k3) - <b>Mẫu 15/TSKKT</b><br/>NQ Đ.19 k4 giao quyền này cho KSV tại phiên tòa"]:::do
  L7["<b>Tòa án</b> mở phiên tòa, phiên họp<br/>KSV công bố, trình bày chứng cứ, tranh luận<br/>(NQ Đ.19; TT Đ.27 k2)"]:::buoc
  L8["<b>Tòa án</b> ra bản án, quyết định sơ thẩm: tài sản thu hồi,<br/>BPKCTT, quyền của người thứ ba ngay tình (Đ.29)"]:::buoc
end

subgraph S5B["KHI VỤ ÁN HÌNH SỰ ĐƯỢC PHỤC HỒI SAU KHỞI KIỆN (Điều 28)"]
  H1["<b>Cơ quan ra QĐ phục hồi</b> thông báo VKS, Tòa án<br/>trong 03 ngày làm việc (Đ.28 k1)<br/><b>Chưa có mẫu: đề xuất Mẫu 23</b>"]:::cam
  H2["<b>Tòa án</b> tạm đình chỉ vụ việc dân sự;<br/>duy trì BPKCTT đến khi có biện pháp hình sự (Đ.28 k2)"]:::buoc
  H3{"Kết quả vụ án<br/>hình sự?"}:::qd
  H4["<b>Tòa án</b> đình chỉ giải quyết<br/>vụ việc dân sự (Đ.28 k3)"]:::buoc
  C15["<b>C15. Bổ sung</b> cơ quan phải báo Tòa án, VKS kết quả hình sự<br/>và thời hạn Tòa án ra QĐ tiếp tục giải quyết (Đ.28 k3, k4)<br/><b>Dùng Mẫu 23 đề xuất</b>"]:::cam
  E3(["KẾT THÚC<br/>vụ việc dân sự"]):::ket
end

K6 --> L1
L1 -->|"Cần làm rõ"| L2 --> L1
L1 -->|"Không thuộc thẩm quyền"| L3
L3 -->|"Tòa án có thẩm quyền"| L1
L1 -.->|"Trả lại"| C13
C13 -.->|"Kiến nghị được chấp nhận"| L4
L1 -->|"Đủ điều kiện"| L4
L4 --> L5 --> L6
L4 -.- D8
D8 -.-> L6
L6 --> L7 --> L8
L6 -->|"Việc dân sự có bị đơn"| C14
C14 -->|"Khởi kiện lại"| K4
L6 -->|"Tự nguyện giao nộp"| D9
L6 -->|"Thay đổi, rút"| D10
D10 -->|"Thay đổi, rút một phần"| L7
D10 -->|"Rút toàn bộ"| H4
L6 -->|"Vụ án hình sự phục hồi"| H1
H1 --> H2 --> H3
H3 -->|"Đã giải quyết toàn bộ tài sản"| H4
H3 -->|"Còn tài sản hoặc lại đình chỉ"| C15
C15 --> L6

%% ===== GIAI ĐOẠN 6 =====
subgraph S6["GIAI ĐOẠN 6. PHÚC THẨM, THI HÀNH ÁN, XỬ LÝ TÀI SẢN (Điều 29 đến Điều 34)"]
  C16["<b>C16. Bổ sung</b> phân định kháng cáo, kháng nghị<br/>khi VKS cấp tỉnh, VKSNDTC khởi kiện tại Tòa án khu vực<br/>và xử lý khi vụ án phục hồi ở cấp phúc thẩm<br/>(Đ.29 k3 chỉ dẫn chiếu BLTTDS)"]:::cam
  P1["<b>Tòa án cấp tỉnh</b> xét xử phúc thẩm<br/>(BLTTDS)"]:::luat
  P2{"Thu hồi tài sản?"}:::qd
  U1["<b>Cơ quan THADS</b> chủ động ra QĐ thi hành án<br/>trong 05 ngày làm việc (Đ.30)"]:::buoc
  U2["<b>Cơ quan đang quản lý tài sản</b> chuyển tiền,<br/>bàn giao trong 10 ngày làm việc (Đ.31)<br/><b>Mẫu 16/TSKKT</b>"]:::mau
  D11["<b>Đ11. Tài sản số theo BLTTHS Đ.111 k3đ</b> (Đ.31 k3)<br/>Điều này áp dụng cho vật chứng, trong khi<br/>TT Đ.6 k2 loại trừ vật chứng"]:::do
  C17["<b>C17. Bổ sung</b> khi tài sản không còn, hư hỏng, giảm giá trị<br/>ở giai đoạn thi hành án: thu giá trị tương đương<br/>(NQ Đ.6 k2; TT Đ.29 k1a)"]:::cam
  U3["<b>Cơ quan THADS</b> nộp ngân sách, bàn giao cho cơ quan<br/>nhà nước hoặc bán đấu giá (Đ.32)"]:::buoc
  U4["<b>VKS cùng cấp</b> kiểm sát thi hành án;<br/><b>VKS đã khởi kiện</b> theo dõi kết quả (Đ.33)"]:::buoc
  C18["<b>C18. Bổ sung</b> hoàn trả tài sản khi bản án, quyết định<br/>bị hủy, sửa sau thi hành; nối với bồi thường nhà nước (Đ.34 k2)"]:::cam
  E4(["KẾT THÚC<br/>Tài sản đã thu hồi không xử lý lại<br/>khi vụ án hình sự phục hồi (NQ Đ.4 k4)"]):::ket
  E5(["KẾT THÚC<br/>Trả lại tài sản"]):::ket
end

L8 --> C16
C16 -->|"Có kháng cáo, kháng nghị"| P1 --> P2
C16 -->|"Không có, đã có hiệu lực"| P2
D9 -->|"QĐ có hiệu lực"| U1
P2 -->|"Có"| U1
U1 --> U2 --> U3 --> U4
U2 -->|"Tài sản số"| D11 --> U3
U2 -->|"Không còn tài sản"| C17 --> U3
U4 -.->|"Bản án bị hủy, sửa"| C18

U4 --> E4
P2 -->|"Không, hủy bỏ BPKCTT"| E5
A3 -->|"Không"| E1
A7 -->|"Từ chối có căn cứ"| E1
B3 --> E2
C8 -->|"Đã hủy bỏ"| E2
H4 --> E3

CG ~~~ A0

classDef buoc fill:#FFFFFF,stroke:#475569,stroke-width:1.5px,color:#0F172A
classDef mau fill:#DBEAFE,stroke:#1D4ED8,stroke-width:1.5px,color:#0F172A
classDef luat fill:#E5E7EB,stroke:#6B7280,stroke-width:1.5px,color:#0F172A
classDef qd fill:#F8FAFC,stroke:#334155,stroke-width:2px,color:#0F172A
classDef cam fill:#FDBA74,stroke:#C2410C,stroke-width:2.5px,color:#0F172A
classDef do fill:#FCA5A5,stroke:#B91C1C,stroke-width:3px,color:#0F172A
classDef ket fill:#0F172A,stroke:#0F172A,color:#FFFFFF
style CG fill:#FFFFFF,stroke:#94A3B8
style S1 fill:#F8FAFC,stroke:#94A3B8
style S2 fill:#F8FAFC,stroke:#94A3B8
style S3 fill:#F8FAFC,stroke:#94A3B8
style S4 fill:#F8FAFC,stroke:#94A3B8
style S5 fill:#F8FAFC,stroke:#94A3B8
style S5B fill:#F8FAFC,stroke:#94A3B8
style S6 fill:#F8FAFC,stroke:#94A3B8
```

## 1. Quy định chưa phù hợp (đỏ)

| Mã | Quy định của dự thảo | Vì sao chưa phù hợp | Hướng sửa |
|---|---|---|---|
| Đ1 | Đ.17 k1, k4: tiếp tục duy trì cả biện pháp tạm ngừng giao dịch; mọi tài sản đang bị kê biên đều phải gửi đề nghị | NQ Đ.16 k2 chỉ cho duy trì kê biên, phong tỏa và chỉ gửi đề nghị khi "xét thấy cần". BLTTHS 2026 Đ.117 giới hạn tạm ngừng giao dịch 02 tháng, gia hạn một lần không quá 02 tháng | Chuyển sang kê biên hoặc phong tỏa trước khi ra quyết định; thêm điều kiện "xét thấy cần" |
| Đ2 | Đ.9 k6: VKS THQCT tự gửi đề nghị khi cơ quan tố tụng từ chối | NQ Đ.8 k2, Đ.15 k1 coi đề nghị của cơ quan có thẩm quyền tố tụng là điều kiện áp dụng; TT Đ.3 k1 lại giới hạn đó là cơ quan **đã ra quyết định**. Với Tòa án, VKS dùng "kiến nghị", không dùng "yêu cầu" | Sửa Đ.3 k1 để bao gồm VKS THQCT, hoặc quy định kiến nghị lên cấp trên của cơ quan từ chối; tách riêng trường hợp Tòa án |
| Đ3 | Đ.11 k4: chuyển hồ sơ trong 03 ngày làm việc; Đ.12 k2: kiểm tra, chuyển trong 05 ngày làm việc | Hai thời hạn cho cùng một việc. NQ Đ.10 k2, k3 ghi VKS cấp trên "có thể" khởi kiện, TT ghi cấp dưới "phải" chuyển | Thống nhất một thời hạn; quy định cấp dưới báo cáo để cấp trên quyết định nhận hay giao lại |
| Đ4 | Đ.12 k4: thông báo cho người có tài sản và đăng tải trong 05 ngày làm việc | Đ.18 k1 chỉ cho đề nghị BPKCTT từ lúc khởi kiện với tài sản chưa bị kê biên, nên có thể trống 03 đến 05 tháng sau khi chủ tài sản đã biết | Áp dụng BPKCTT trước (C5), thông báo sau; cho phép hoãn thông báo đến khi Tòa án quyết định |
| Đ5 | Đ.14 k2: giám định, định giá, lấy lời khai... "sử dụng các mẫu ban hành kèm theo" | Danh mục 16 mẫu không có mẫu nào cho các hoạt động này | Ban hành bộ Mẫu 22, hoặc sửa thành dẫn chiếu mẫu nghiệp vụ của VKSNDTC |
| Đ6 | Đ.19 k2: thời hạn còn dưới 15 ngày thì kéo dài đến đủ 15 ngày | Có thể vượt trần 03 + 02 tháng của NQ Đ.17 k1. Dẫn chiếu sai: "khoản 1 Điều 19" phải là khoản 1 Điều 20 | Buộc VKS cấp trên chuyển hồ sơ khi còn ít nhất 15 ngày; sửa dẫn chiếu |
| Đ7 | Tên Đ.21 có "tạm dừng" | Nội dung điều không có căn cứ, thủ tục, mẫu; NQ không quy định | Bỏ "tạm dừng" khỏi tên điều |
| Đ8 | Đ.26 k1: cấm phản tố đòi Nhà nước thanh toán, bồi thường; Đ.24 k2: 30 ngày gửi yêu cầu độc lập | Thông tư hạn chế quyền do BLTTDS Đ.200, Đ.201 quy định; NQ Đ.18 k3 dẫn về BLTTDS | Bỏ câu cấm; ghi thời điểm phản tố, yêu cầu độc lập theo BLTTDS |
| Đ9 | Đ.26 k2: Tòa án "công nhận" việc tự nguyện giao nộp | BLTTDS Đ.212 công nhận trên cơ sở biên bản hòa giải thành, trong khi Đ.26 k1 không cho hòa giải | Quy định thủ tục riêng: lập biên bản (Mẫu 24), Tòa án ra quyết định, nêu hiệu lực và quyền của người thứ ba |
| Đ10 | Đ.27 k3: thay đổi, rút yêu cầu do Viện trưởng quyết định | NQ Đ.19 k4 giao quyền này cho KSV tại phiên tòa, phiên họp | Tách hai trường hợp: trước phiên tòa do Viện trưởng (Mẫu 15); tại phiên tòa do KSV, ghi biên bản và báo cáo Viện trưởng |
| Đ11 | Đ.31 k3: tài sản số theo điểm đ k3 Đ.111 BLTTHS | Số điều đúng với BLTTHS 2026, nhưng điểm này chỉ áp dụng cho **vật chứng** là tài sản số, còn TT Đ.6 k2 loại trừ vật chứng | Ghi "áp dụng tương tự" hoặc quy định cách chuyển đổi, bàn giao ở giai đoạn thi hành án |

## 2. Nội dung còn thiếu, đề xuất bổ sung (cam)

| Mã | Nội dung bổ sung | Lý do | Vị trí |
|---|---|---|---|
| C1 | Quyết định đình chỉ phải ghi rõ tiếp tục duy trì kê biên, phong tỏa theo NQ Đ.16 k2 | BLTTHS 2026 Đ.142 buộc hủy bỏ khi đình chỉ và không có ngoại lệ; không ghi rõ thì tài sản bị giải tỏa ngay | Đ.8 k2, Đ.17 k4 |
| C2 | Xử lý đề nghị gửi sau 30 ngày | Dự thảo không nói VKS nhận hay từ chối | Đ.9 k1 |
| C3 | Hậu quả khi quá 10 ngày không bổ sung hồ sơ; cách tính thời hạn 03 tháng | NQ Đ.17 k1 tính từ ngày nhận văn bản đề nghị, TT Đ.20 k1 tính từ ngày nhận văn bản "kèm theo hồ sơ" | Đ.12 k2, Đ.20 k1 |
| C4 | Cơ quan đề nghị được đề nghị xem xét lại Mẫu 03, Mẫu 12; thời hạn trả lời | Đ.34 mới có khiếu nại, tố cáo | Đ.12, Đ.21 |
| C5 | Đề nghị BPKCTT ngay trong giai đoạn xem xét với tài sản chưa bị kê biên | NQ Đ.16 k1 cho phép trong quá trình xem xét khởi kiện, nhưng k3 dẫn về BLTTDS nên cần hướng dẫn rõ | Đ.18 k1 |
| C6 | Gửi QĐ áp dụng BPKCTT cho cơ quan THADS, thi hành ngay | BLTTDS Đ.139; Luật THADS 2025 Đ.33 k3b. TT Đ.17 k3 không liệt kê cơ quan THADS | Đ.17 k3, Đ.30 |
| C7 | Khi Tòa án không chấp nhận BPKCTT: quyền kiến nghị; thời điểm hết duy trì kê biên | BLTTDS Đ.140: 03 ngày làm việc. Đ.17 k4 không dự liệu trường hợp này | Đ.17 k3, k4 |
| C8 | Thời hạn của BPKCTT trước khởi kiện; hủy bỏ khi ra Mẫu 03, đình chỉ xem xét, hết hạn không khởi kiện | Đ.18 k2 mới nêu: không khởi kiện, rút toàn bộ, không còn cần thiết | Đ.18 k2 |
| C9 | Trình tự với tài sản ở nước ngoài và ảnh hưởng đến thời hạn 03 + 02 tháng | Đ.36 k3, Đ.38 k3 mới nêu trách nhiệm | Thêm điều mới, Chương III |
| C10 | Báo cáo kết quả xác minh, đề xuất khởi kiện hoặc không | Chưa có bước chuyển từ xác minh sang quyết định | Đ.14, Đ.20 |
| C11 | Thời hạn báo cáo và trả lời khi giá trị tài sản thay đổi | Đ.7 k2 không có thời hạn, trong khi thời hạn khởi kiện vẫn chạy | Đ.7 k2 |
| C12 | Báo cho VKS đang thụ lý khi vụ án phục hồi hoặc quyết định đình chỉ bị hủy **trước** khởi kiện; sau này lại đình chỉ thì đề nghị lại bằng Mẫu 01 | Đ.28 k1 chỉ yêu cầu báo VKS **đã khởi kiện** | Đ.21 k2, Đ.28 k1 |
| C13 | Tòa án trả lại hồ sơ vì lý do khác chứng cứ; VKS kiến nghị | Đ.23 k2 chỉ loại trừ lý do chưa đủ chứng cứ | Đ.23 |
| C14 | Việc dân sự xác định được bị đơn thì đình chỉ, chuyển hồ sơ để VKS khởi kiện; thời hạn; giữ BPKCTT | NQ Đ.17 k2 đã quy định, TT chưa hướng dẫn | Đ.20 hoặc Đ.28 |
| C15 | Báo kết quả vụ án hình sự cho Tòa án, VKS; thời hạn ra QĐ tiếp tục giải quyết | Đ.28 k3, k4 không nêu ai báo, trong bao lâu | Đ.28 |
| C16 | VKS nào kháng nghị, tham gia phúc thẩm khi VKS cấp tỉnh hoặc VKSNDTC khởi kiện tại Tòa án khu vực; vụ án phục hồi ở cấp phúc thẩm | Đ.29 k3 chỉ dẫn chiếu BLTTDS, vốn không dự liệu VKS vừa là bên khởi kiện vừa kiểm sát | Đ.29 k3 |
| C17 | Tài sản không còn hoặc giảm giá trị khi thi hành án | NQ Đ.6 k2 có thu hồi giá trị tương đương, TT chưa có thủ tục ở giai đoạn này | Đ.31, Đ.32 |
| C18 | Hoàn trả tài sản khi bản án bị hủy, sửa sau thi hành | Đ.34 k2 mới có bồi thường | Đ.32 hoặc Đ.34 |

## 3. Biểu mẫu

### 3.1. Đề xuất thêm

| Số đề xuất | Tên mẫu | Cơ quan sử dụng | Dùng tại |
|---|---|---|---|
| 17/TSKKT | Văn bản yêu cầu (kiến nghị) cơ quan có thẩm quyền tố tụng đề nghị thu hồi tài sản | VKS THQCT, KSĐT | Đ.9 k6 |
| 18/TSKKT | Danh mục tài sản, tài liệu chuyển giao kèm biên bản giao nhận hồ sơ | Cơ quan THTT hình sự, VKS | Đ.9 k2c, k3c |
| 19/TSKKT | Văn bản chuyển hồ sơ theo thẩm quyền | VKS | Đ.7 k2, Đ.11 k4, Đ.12 k2c |
| 20/TSKKT | Văn bản trả lời không đề nghị áp dụng BPKCTT | VKS | Đ.17 k2b |
| 21/TSKKT | Báo cáo kết quả kiểm tra, xác minh và đề xuất | VKS | C10 |
| 22/TSKKT | Bộ mẫu xác minh: a) QĐ trưng cầu giám định; b) yêu cầu định giá, thẩm định giá; c) biên bản lấy lời khai; d) biên bản đối chất; đ) biên bản xem xét, thẩm định tại chỗ; e) QĐ ủy thác | VKS | Đ.14 k2 |
| 23/TSKKT | Thông báo phục hồi, kết quả giải quyết vụ án hình sự có tài sản đang xem xét thu hồi | Cơ quan THTT hình sự | Đ.28 k1, k3, k4; C12 |
| 24/TSKKT | Biên bản ghi nhận việc tự nguyện giao nộp tài sản | VKS, Tòa án | Đ.26 k2 |
| 25/TSKKT | Văn bản đề nghị xem xét lại và văn bản trả lời | Cơ quan đề nghị, VKS | C4 |

### 3.2. Đề nghị chỉnh sửa mẫu đã có

| Mẫu | Vấn đề | Đề nghị |
|---|---|---|
| 08 | Gộp áp dụng, thay đổi, hủy bỏ; Đ.18 không dẫn mẫu | Tách 08a (áp dụng), 08b (thay đổi, hủy bỏ); dẫn mẫu tại Đ.18 |
| 12 | Gộp không khởi kiện và đình chỉ việc xem xét; Đ.21 k2 không dẫn mẫu | Tách 12a, 12b vì căn cứ và hậu quả khác nhau; dẫn mẫu tại Đ.21 k2 |
| 13 | Tên ghi "VKS cấp dưới", trong khi NQ Đ.10 chỉ cho phân công VKS khu vực | Đổi thành "phân công VKS khu vực khởi kiện, yêu cầu" |
| 14 | Chưa có phương án VKS khu vực cử KSV theo phân công của cấp trên (Đ.27 k2) | Thêm phương án này vào mẫu |

## 4. Lỗi kỹ thuật cần sửa trong dự thảo

- Đ.17 k4: lặp chữ "ra quyết định ra quyết định".
- Đ.6 k3: còn ghi chú soạn thảo "(làm rõ thời điểm, căn cứ...)". Giá trị tương đương tính tại thời điểm khởi kiện, nhưng thẩm quyền phải xác định từ khi nhận hồ sơ (Đ.7), nên cần nối hai điều này.
- Đ.16 k1a: 07 ngày làm việc có thể dài hơn 10 ngày của NQ Đ.14 k2 khi vướng ngày nghỉ; nên ghi thêm "nhưng không quá 10 ngày".
- Đ.2: đoạn cuối chưa đánh số khoản. Đ.2 k1: "Công an nhân nhân".
- Thứ tự cơ quan trong ký hiệu văn bản ở phần đầu và ở phụ lục không thống nhất (BCA-TANDTC và TANDTC-BCA).

## 5. Nguồn đối chiếu và điểm cần kiểm tra lại

- BLTTHS số 50/2026/QH16 (Đ.111, 117, 142): đọc qua bản đăng trên [LuatVietnam](https://luatvietnam.vn/hinh-su/bo-luat-to-tung-hinh-su-2026-so-50-2026-qh16-459226-d1.html). Nên đối chiếu bản Công báo trước khi trích vào văn bản góp ý.
- Luật THADS số 106/2025/QH15 (Đ.33): [bản trên cổng Bộ Tư pháp](https://portalmedia.moj.gov.vn/api/v1/files/luat-thi-hanh-an-dan-su-so-106-2025-qh15-1769667209770-docx-019c26b626da7eab9ea9d20c6a965f6d.pdf).
- BLTTDS 2015: Đ.139, 140 theo [Chương VIII](https://hethongphapluat.com/bo-luat-to-tung-dan-su-2015/phan-1/chuong-8); Đ.200, 201, 203, 212, 366 theo [bản Công báo](https://vbpl.vn/FileData/TW/Lists/vbpq/Attachments/96115/VanBanGoc_92.2015.QH13.P2.pdf). Đây là bản gốc 2015, chưa đối chiếu với Văn bản hợp nhất 21/VBHN-VPQH năm 2026. Đ.194 dẫn theo hiểu biết chung, chưa mở lại nguyên văn.

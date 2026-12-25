# -*- coding: utf-8 -*-
"""Sinh BPMN tổng thể và HTML xem sơ đồ từ quy trình thu hồi tài sản."""
from __future__ import annotations

import html
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
BPMN_PATH = ROOT / "BPMN-14-quy-trinh-tong-the-thu-hoi-tai-san.bpmn"
HTML_PATH = ROOT / "Xem-BPMN-quy-trinh-tong-the.html"
BUILD = ROOT / "_bpmn_build" / "node_modules" / "bpmn-js" / "dist"

COL_W = 270
ROW_H = 158
TASK_W = 228
TASK_H = 120
GW = 50
EV = 36
NOTE_W = 228
NOTE_H = 84
LANE_H = 530
POOL_X = 70
POOL_Y = 78
LANE_PAD_X = 36
ORIGIN_X = POOL_X + LANE_PAD_X + 28

LANES = [
    ("L1", "Giai đoạn 1. Đề nghị thu hồi từ vụ án hình sự"),
    ("L2", "Giai đoạn 2. Biện pháp khẩn cấp tạm thời"),
    ("L3", "Giai đoạn 3. Tiếp nhận, thụ lý tại Viện kiểm sát"),
    ("L4", "Giai đoạn 4. Kiểm tra, xác minh, quyết định khởi kiện"),
    ("L5", "Giai đoạn 5. Thụ lý, giải quyết tại Tòa án"),
    ("L6", "Giai đoạn 6. Phúc thẩm, thi hành án, xử lý tài sản"),
]

COLORS = {
    "buoc": ("#FFFFFF", "#475569"),
    "mau": ("#DBEAFE", "#1D4ED8"),
    "luat": ("#E5E7EB", "#6B7280"),
    "qd": ("#F8FAFC", "#334155"),
    "cam": ("#FED7AA", "#C2410C"),
    "do": ("#FECACA", "#B91C1C"),
    "ket": ("#0F172A", "#0F172A"),
    "start": ("#ECFDF5", "#047857"),
}


def N(id_, lane, col, row, kind, name, color, doc=""):
    return {
        "id": id_,
        "lane": lane,
        "col": col,
        "row": row,
        "kind": kind,
        "name": name,
        "color": color,
        "doc": doc,
    }


NODES = [
    N("A0", "L1", 0, 0, "start", "Vụ án thuộc NQ Đ.5", "start",
      "Vụ án về rửa tiền, kinh tế, tham nhũng, chức vụ. Hành vi phạm tội từ 01/3/2027 (Đ.5)."),
    N("A1", "L1", 1, 0, "task", "Cơ quan THTT xác minh tài sản; kê biên, phong tỏa khi có căn cứ", "buoc",
      "Xác minh, lập danh mục tài sản không phải vật chứng; kê biên, phong tỏa khi có căn cứ (Đ.8 k1)."),
    N("A2", "L1", 2, 0, "task", "Ra QĐ hủy khởi tố, tạm đình chỉ hoặc đình chỉ", "buoc",
      "Ra một trong các quyết định: hủy bỏ QĐ khởi tố, tạm đình chỉ, đình chỉ."),
    N("C1", "L1", 3, 0, "task", "C1. Ghi duy trì kê biên, phong tỏa trong quyết định", "cam",
      "C1. BLTTHS 2026 Đ.142 buộc hủy bỏ khi đình chỉ. Cần quy định quyết định phải ghi rõ việc tiếp tục duy trì kê biên, phong tỏa theo NQ Đ.16 k2."),
    N("GKB", "L1", 4, 0, "xor", "Tài sản đang bị kê biên, phong tỏa?", "qd",
      "Nếu tài sản đang bị kê biên, phong tỏa thì BPKCTT được tiến hành song song với đề nghị thu hồi."),
    N("PGKB", "L1", 5, 0, "and", "", "qd", "Tách nhánh song song: đề nghị thu hồi và đề nghị BPKCTT."),
    N("A3", "L1", 6, 0, "xor", "Có tài sản thuộc phạm vi NQ Đ.6?", "qd",
      "Xác định tài sản thuộc phạm vi thu hồi không qua kết tội."),
    N("A4", "L1", 7, 0, "task", "Gửi đề nghị kèm hồ sơ trong 30 ngày. Mẫu 01/TSKKT", "mau",
      "Gửi văn bản đề nghị kèm hồ sơ trong 30 ngày kể từ ngày ra quyết định (Đ.9 k1). Mẫu 01/TSKKT. Danh mục tài liệu chuyển giao: đề xuất Mẫu 18."),
    N("GA4", "L1", 8, 0, "xor", "Gửi trong 30 ngày?", "qd", "Phân biệt đề nghị đúng hạn và đề nghị gửi quá 30 ngày."),
    N("C2", "L1", 8, 1, "task", "C2. Xử lý đề nghị gửi quá 30 ngày", "cam",
      "C2. VKS vẫn tiếp nhận đề nghị gửi quá 30 ngày và yêu cầu nêu lý do chậm."),
    N("A5", "L1", 7, 1, "task", "VKS THQCT lập đề nghị khi VKS ra QĐ. Mẫu 01/TSKKT", "mau",
      "Lập văn bản đề nghị, báo cáo đánh giá nguồn gốc, dòng tiền khi VKS là cơ quan ra quyết định (Đ.10). Mẫu 01/TSKKT."),
    N("A6", "L1", 7, 2, "task", "VKS THQCT yêu cầu gửi đề nghị. Đề xuất Mẫu 17", "cam",
      "VKS THQCT yêu cầu cơ quan THTT gửi đề nghị; cơ quan THTT thực hiện hoặc trả lời trong 05 ngày làm việc. Chưa có mẫu: đề xuất Mẫu 17."),
    N("A7", "L1", 8, 2, "xor", "Cơ quan THTT phản hồi?", "qd", "Kết quả phản hồi của cơ quan THTT hình sự."),
    N("D2", "L1", 9, 2, "task", "Đ2. VKS THQCT tự gửi đề nghị thay (Đ.9 k6)", "do",
      "Đ2. Vướng NQ Đ.8 k2, Đ.15 k1 và TT Đ.3 k1: chủ thể đề nghị là cơ quan đã ra quyết định."),
    N("E1", "L1", 9, 1, "end", "Không áp dụng NQ 61; xử lý theo BLTTHS", "ket",
      "Kết thúc. Không áp dụng NQ 61; xử lý tài sản theo BLTTHS."),

    N("B1", "L2", 5, 0, "task", "Đề nghị VKS áp dụng BPKCTT. Mẫu 07/TSKKT", "mau",
      "Đề nghị VKS ngay sau khi ra quyết định, nếu tài sản đang bị kê biên, phong tỏa (Đ.17 k1). Mẫu 07/TSKKT."),
    N("D1", "L2", 5, 1, "note", "Đ1. Duy trì cả tạm ngừng giao dịch (Đ.17 k1, k4)", "do",
      "Đ1. NQ Đ.16 k2 chỉ cho duy trì kê biên, phong tỏa; BLTTHS 2026 Đ.117 giới hạn 02 tháng, gia hạn 02 tháng."),
    N("B2", "L2", 6, 0, "xor", "VKS xem xét trong 48 giờ (Đ.17 k2)", "qd", "VKS xem xét đề nghị BPKCTT trong 48 giờ."),
    N("B3", "L2", 6, 1, "task", "VKS trả lời không đề nghị, nêu lý do. Đề xuất Mẫu 20", "cam",
      "VKS trả lời ngay, nêu rõ lý do (Đ.17 k2b). Chưa có mẫu: đề xuất Mẫu 20."),
    N("B4", "L2", 7, 0, "task", "VKS đề nghị Tòa án áp dụng BPKCTT. Mẫu 08/TSKKT", "mau",
      "VKS đề nghị Tòa án áp dụng BPKCTT (Đ.17 k2a, Đ.18 k1). Mẫu 08/TSKKT."),
    N("B5", "L2", 8, 0, "xor", "Tòa án quyết định trong 48 giờ (Đ.17 k3)", "qd", "Tòa án quyết định áp dụng BPKCTT trong 48 giờ."),
    N("C7", "L2", 8, 1, "task", "C7. Kiến nghị khi Tòa án không chấp nhận BPKCTT", "cam",
      "C7. VKS kiến nghị trong 03 ngày làm việc (BLTTDS Đ.140); ghi rõ đến khi nào thì hết duy trì kê biên."),
    N("GC7", "L2", 9, 1, "xor", "Kiến nghị được chấp nhận?", "qd", "Kết quả kiến nghị của VKS khi Tòa án không chấp nhận BPKCTT."),
    N("B6", "L2", 9, 0, "task", "Tòa án áp dụng BPKCTT; hủy kê biên hình sự nếu có", "buoc",
      "Tòa án ra QĐ áp dụng BPKCTT; cơ quan THTT hình sự hủy bỏ kê biên, phong tỏa nếu có."),
    N("C6", "L2", 10, 0, "task", "C6. Bổ sung: gửi QĐ BPKCTT cho cơ quan THADS thi hành ngay", "cam",
      "C6. BLTTDS Đ.139; Luật THADS 2025 Đ.33 k3b."),
    N("C8", "L2", 11, 0, "task", "C8. Bổ sung: thời hạn và thủ tục hủy bỏ BPKCTT trước khởi kiện", "cam",
      "C8. Bổ sung thời hạn BPKCTT trước khởi kiện và thủ tục hủy bỏ khi ra Mẫu 03, đình chỉ xem xét hoặc hết hạn mà không khởi kiện. Dùng Mẫu 08/TSKKT."),
    N("E2", "L2", 12, 1, "end", "Kết thúc BPKCTT; tài sản xử lý theo BLTTHS", "ket",
      "Kết thúc BPKCTT. Tài sản kê biên, phong tỏa xử lý theo BLTTHS."),
    N("C5", "L2", 7, 2, "task", "C5. Bổ sung: BPKCTT với tài sản chưa bị kê biên trước khi thông báo thụ lý", "cam",
      "C5. BPKCTT ngay trong giai đoạn xem xét đối với tài sản chưa bị kê biên, trước khi thông báo thụ lý (NQ Đ.16 k1). Dùng Mẫu 08/TSKKT."),

    N("T1", "L3", 9, 0, "task", "VKS tiếp nhận, kiểm tra hồ sơ trong 05 ngày làm việc", "buoc",
      "VKS có thẩm quyền ghi Sổ tiếp nhận trong ngày; kiểm tra hồ sơ trong 05 ngày làm việc (Đ.12 k1, k2)."),
    N("T2", "L3", 10, 0, "xor", "Kết quả kiểm tra hồ sơ?", "qd", "Kết quả kiểm tra hồ sơ đề nghị."),
    N("D3", "L3", 10, 2, "task", "Đ3. Chuyển hồ sơ cho VKS có thẩm quyền. Đề xuất Mẫu 19", "do",
      "Đ3. Đ.11 k4: 03 ngày làm việc, trong khi Đ.12 k2: 05 ngày làm việc; Đ.11 k4 ghi phải chuyển, NQ Đ.10 ghi có thể. Đề xuất Mẫu 19."),
    N("T4", "L3", 11, 1, "task", "VKS yêu cầu bổ sung hồ sơ trong 10 ngày. Mẫu 02/TSKKT", "mau",
      "VKS yêu cầu bổ sung hồ sơ; cơ quan đề nghị bổ sung trong 10 ngày (Đ.12 k2b). Mẫu 02/TSKKT."),
    N("C3", "L3", 12, 1, "task", "C3. Bổ sung: hậu quả quá hạn bổ sung và cách tính thời hạn 03 tháng", "cam",
      "C3. Hậu quả khi quá 10 ngày không bổ sung và cách tính thời hạn 03 tháng khi hồ sơ phải bổ sung."),
    N("T5", "L3", 11, 2, "task", "VKS thông báo không đủ căn cứ. Mẫu 03/TSKKT", "mau",
      "VKS thông báo không đủ căn cứ, nêu rõ lý do (Đ.12 k3). Mẫu 03/TSKKT."),
    N("C4", "L3", 12, 2, "task", "C4. Bổ sung: xem xét lại Mẫu 03, Mẫu 12. Đề xuất Mẫu 25", "cam",
      "C4. Thủ tục xem xét lại Mẫu 03, Mẫu 12 theo đề nghị của cơ quan đã đề nghị. Đề xuất Mẫu 25."),
    N("T6", "L3", 12, 0, "task", "VKS thụ lý đề nghị (Đ.12 k2a)", "buoc", "VKS thụ lý đề nghị."),
    N("T7", "L3", 13, 0, "task", "Viện trưởng phân công KSV, KTV. Mẫu 05/TSKKT", "mau",
      "Viện trưởng VKS phân công KSV, KTV ngay sau khi thụ lý (Đ.13 k1). Mẫu 05/TSKKT."),
    N("D4", "L3", 13, 1, "task", "Đ4. Thông báo và đăng tải thụ lý. Mẫu 04/TSKKT", "do",
      "Đ4. Thông báo và đăng tải trong 05 ngày làm việc. Tài sản chưa bị kê biên thì có nguy cơ bị tẩu tán vì Đ.18 k1 chỉ cho đề nghị BPKCTT từ khi khởi kiện."),

    N("X1", "L4", 14, 0, "task", "Kiểm sát dân sự chủ trì xác minh, THQCT phối hợp", "buoc",
      "Đơn vị kiểm sát dân sự chủ trì, đơn vị THQCT phối hợp xác minh."),
    N("D7", "L4", 14, 2, "note", "Đ7. Tạm dừng việc xem xét chỉ có ở tên Đ.21", "do",
      "Đ7. Chỉ có ở tên Đ.21, không có căn cứ, thủ tục, mẫu; NQ 61 không quy định tạm dừng."),
    N("X5", "L4", 14, 1, "task", "Viện trưởng gia hạn 01 lần, không quá 02 tháng. Mẫu 11/TSKKT", "mau",
      "Gia hạn 01 lần, không quá 02 tháng (Đ.20 k1). Mẫu 11/TSKKT."),
    N("X2", "L4", 15, 0, "task", "VKS yêu cầu cung cấp thông tin, tài liệu. Mẫu 06/TSKKT", "mau",
      "Cơ quan, tổ chức: 10 ngày; Công an: 07 ngày làm việc (Đ.15, Đ.16). Mẫu 06/TSKKT."),
    N("D5", "L4", 15, 1, "task", "Đ5. Giám định, định giá, lấy lời khai... Đề xuất bộ Mẫu 22", "do",
      "Đ5. Dự thảo dẫn mẫu kèm theo TTLT nhưng danh mục không có. Đề xuất bộ Mẫu 22."),
    N("C9", "L4", 15, 2, "task", "C9. Bổ sung: trình tự với tài sản ở nước ngoài", "cam",
      "C9. VKS đề nghị Bộ Tư pháp tương trợ dân sự, Bộ Công an truy tìm (Đ.36 k3, Đ.38 k3)."),
    N("C11", "L4", 16, 1, "task", "C11. Bổ sung: thời hạn khi giá trị tài sản làm đổi thẩm quyền", "cam",
      "C11. Thời hạn báo cáo, trả lời của VKS cấp trên khi giá trị tài sản thay đổi làm đổi thẩm quyền (Đ.7 k2). Dùng Mẫu 19 đề xuất."),
    N("C12", "L4", 16, 2, "task", "C12. Bổ sung: báo VKS khi vụ án phục hồi trước khởi kiện. Đề xuất Mẫu 23", "cam",
      "C12. Nghĩa vụ báo cho VKS đang thụ lý khi vụ án phục hồi hoặc QĐ đình chỉ bị hủy trước khi khởi kiện. Đề xuất Mẫu 23."),
    N("C10", "L4", 16, 0, "task", "C10. Bổ sung: báo cáo kết quả xác minh. Đề xuất Mẫu 21", "cam",
      "C10. Bước kết thúc xác minh: báo cáo kết quả, đề xuất hướng giải quyết. Đề xuất Mẫu 21."),
    N("X8", "L4", 17, 0, "xor", "Kết luận xác minh?", "qd", "Kết luận sau kiểm tra, xác minh."),
    N("X9", "L4", 17, 1, "task", "VKS ra QĐ không khởi kiện. Mẫu 12/TSKKT", "mau",
      "VKS ra QĐ không khởi kiện (Đ.21 k1), gửi trong 03 ngày làm việc. Mẫu 12/TSKKT."),
    N("X7", "L4", 17, 2, "task", "VKS đình chỉ việc xem xét, chuyển trả hồ sơ. Mẫu 12/TSKKT", "mau",
      "Đình chỉ việc xem xét, chuyển trả hồ sơ (Đ.21 k2), gửi trong 03 ngày làm việc. Mẫu 12/TSKKT."),
    N("K1", "L4", 18, 1, "task", "VKS cấp trên phân công VKS khu vực khởi kiện. Mẫu 13/TSKKT", "mau",
      "Phân công VKS khu vực khởi kiện, chuyển hồ sơ trong 15 ngày (Đ.19 k1). Mẫu 13/TSKKT."),
    N("D6", "L4", 19, 1, "task", "Đ6. Còn dưới 15 ngày thì kéo dài đủ 15 ngày (Đ.19 k2)", "do",
      "Đ6. Có thể vượt trần 03 + 02 tháng của NQ Đ.17 k1; dẫn sai khoản 1 Điều 19, đúng là khoản 1 Điều 20."),
    N("K3", "L4", 18, 0, "xor", "Xác định được bị đơn? (NQ Đ.17 k2)", "qd", "Nếu xác định được bị đơn thì khởi kiện vụ án dân sự; nếu không thì yêu cầu giải quyết việc dân sự."),
    N("K4", "L4", 19, 0, "task", "Viện trưởng ra QĐ khởi kiện vụ án dân sự. Mẫu 09/TSKKT", "mau",
      "Viện trưởng VKS ra QĐ khởi kiện vụ án dân sự (Đ.20 k1, k2). Mẫu 09/TSKKT."),
    N("K5", "L4", 19, 2, "task", "Viện trưởng yêu cầu giải quyết việc dân sự. Mẫu 10/TSKKT", "mau",
      "Viện trưởng VKS ra văn bản yêu cầu giải quyết việc dân sự (Đ.20 k1, k2). Mẫu 10/TSKKT."),
    N("K6", "L4", 20, 0, "task", "Gửi Tòa án khu vực kèm chứng cứ trong 03 ngày", "buoc",
      "Gửi Tòa án khu vực có thẩm quyền kèm chứng cứ trong 03 ngày làm việc; gửi bản sao cho các bên."),

    N("L1", "L5", 21, 0, "xor", "Tòa án xử lý trong 05 ngày làm việc (Đ.23 k1)", "qd", "Tòa án kiểm tra hồ sơ khởi kiện, yêu cầu."),
    N("L2", "L5", 21, 1, "task", "VKS bổ sung, làm rõ trong 10 ngày (Đ.23 k1b)", "buoc", "VKS bổ sung, làm rõ trong 10 ngày."),
    N("L3", "L5", 22, 1, "task", "Tòa án chuyển hồ sơ đúng thẩm quyền, báo VKS (Đ.23 k1c)", "buoc",
      "Không thống nhất: VKS cấp trên có ý kiến trong 15 ngày (Đ.22 k4)."),
    N("C13", "L5", 21, 2, "task", "C13. Bổ sung: Tòa án trả lại hồ sơ vì lý do khác chứng cứ", "cam",
      "C13. Trường hợp Tòa án trả lại hồ sơ vì lý do khác lý do chứng cứ (Đ.23 k2) và quyền kiến nghị của VKS (BLTTDS Đ.194)."),
    N("L4", "L5", 22, 0, "task", "Tòa án thụ lý, thông báo và đăng tải", "buoc",
      "Tòa án thụ lý; trong 03 ngày làm việc thông báo và đăng tải trên Cổng TTĐT TANDTC."),
    N("D8", "L5", 22, 2, "note", "Đ8. Cấm bị đơn phản tố đòi Nhà nước thanh toán, bồi thường", "do",
      "Đ8. Đ.26 k1 cấm phản tố; Đ.24 k2 ấn định 30 ngày gửi yêu cầu độc lập. Thông tư hạn chế quyền do luật định."),
    N("L5", "L5", 23, 0, "task", "VKS gửi QĐ phân công KSV tham gia phiên tòa. Mẫu 14/TSKKT", "mau",
      "Gửi trong 05 ngày làm việc từ khi nhận thông báo (Đ.27 k1). Mẫu 14/TSKKT."),
    N("L6", "L5", 24, 0, "task", "Chuẩn bị xét xử, xét đơn; không hòa giải", "luat",
      "Chuẩn bị xét xử, xét đơn; kiểm tra việc giao nộp chứng cứ; không hòa giải. Thời hạn theo BLTTDS Đ.203, Đ.366."),
    N("GL6", "L5", 25, 0, "xor", "Diễn biến khi giải quyết?", "qd", "Các hướng xử lý trong quá trình giải quyết."),
    N("C14", "L5", 25, 1, "task", "C14. Bổ sung: việc dân sự xác định được bị đơn thì chuyển khởi kiện", "cam",
      "C14. Tòa án đình chỉ, chuyển hồ sơ để VKS khởi kiện (NQ Đ.17 k2). Cần thời hạn ra Mẫu 09 và giữ nguyên BPKCTT."),
    N("D9", "L5", 26, 1, "task", "Đ9. Công nhận tự nguyện giao nộp (Đ.26 k2). Đề xuất Mẫu 24", "do",
      "Đ9. BLTTDS Đ.212 công nhận trên cơ sở hòa giải, mà Đ.26 k1 loại trừ hòa giải. Đề xuất Mẫu 24."),
    N("D10", "L5", 25, 2, "task", "Đ10. Thay đổi, rút yêu cầu. Mẫu 15/TSKKT", "do",
      "Đ10. Đ.27 k3 giao Viện trưởng quyết định, trong khi NQ Đ.19 k4 giao quyền này cho KSV tại phiên tòa."),
    N("GD10", "L5", 26, 2, "xor", "Rút toàn bộ hay một phần?", "qd", "Phạm vi thay đổi, rút yêu cầu."),
    N("L7", "L5", 26, 0, "task", "Tòa án mở phiên tòa, phiên họp; KSV trình bày chứng cứ, tranh luận", "buoc",
      "KSV công bố, trình bày chứng cứ, tranh luận (NQ Đ.19; TT Đ.27 k2)."),
    N("L8", "L5", 27, 0, "task", "Tòa án ra bản án, quyết định sơ thẩm (Đ.29)", "buoc",
      "Bản án, quyết định sơ thẩm: tài sản thu hồi, BPKCTT, quyền của người thứ ba ngay tình."),
    N("H1", "L5", 27, 2, "task", "Cơ quan ra QĐ phục hồi thông báo VKS, Tòa án. Đề xuất Mẫu 23", "cam",
      "Thông báo trong 03 ngày làm việc (Đ.28 k1). Chưa có mẫu: đề xuất Mẫu 23."),
    N("H2", "L5", 28, 2, "task", "Tòa án tạm đình chỉ vụ việc dân sự; duy trì BPKCTT (Đ.28 k2)", "buoc",
      "Tạm đình chỉ vụ việc dân sự; duy trì BPKCTT đến khi có biện pháp hình sự."),
    N("H3", "L5", 29, 2, "xor", "Kết quả vụ án hình sự?", "qd", "Kết quả giải quyết vụ án hình sự được phục hồi."),
    N("H4", "L5", 29, 1, "task", "Tòa án đình chỉ giải quyết vụ việc dân sự (Đ.28 k3)", "buoc",
      "Đình chỉ giải quyết vụ việc dân sự khi vụ án hình sự đã giải quyết toàn bộ tài sản hoặc VKS rút toàn bộ yêu cầu."),
    N("C15", "L5", 30, 2, "task", "C15. Bổ sung: báo kết quả hình sự và thời hạn tiếp tục giải quyết", "cam",
      "C15. Cơ quan phải báo Tòa án, VKS kết quả hình sự và thời hạn Tòa án ra QĐ tiếp tục giải quyết. Dùng Mẫu 23 đề xuất."),
    N("E3", "L5", 30, 1, "end", "Kết thúc vụ việc dân sự", "ket", "Kết thúc vụ việc dân sự."),

    N("C16", "L6", 27, 0, "task", "C16. Bổ sung: phân định kháng cáo, kháng nghị và phục hồi ở phúc thẩm", "cam",
      "C16. Phân định kháng cáo, kháng nghị khi VKS cấp tỉnh, VKSNDTC khởi kiện tại Tòa án khu vực; xử lý khi vụ án phục hồi ở cấp phúc thẩm."),
    N("GC16", "L6", 28, 0, "xor", "Có kháng cáo, kháng nghị?", "qd", "Bản án, quyết định bị kháng cáo, kháng nghị hay đã có hiệu lực."),
    N("P1", "L6", 28, 1, "task", "Tòa án cấp tỉnh xét xử phúc thẩm (BLTTDS)", "luat", "Xét xử phúc thẩm theo BLTTDS."),
    N("P2", "L6", 29, 0, "xor", "Thu hồi tài sản?", "qd", "Kết quả có thu hồi tài sản hay không."),
    N("U1", "L6", 30, 0, "task", "THADS ra QĐ thi hành án trong 05 ngày làm việc", "buoc",
      "Cơ quan THADS chủ động ra QĐ thi hành án trong 05 ngày làm việc."),
    N("U2", "L6", 31, 0, "task", "Chuyển tiền, bàn giao tài sản. Mẫu 16/TSKKT", "mau",
      "Chuyển tiền, bàn giao trong 10 ngày làm việc (Đ.31). Mẫu 16/TSKKT."),
    N("GU2", "L6", 32, 0, "xor", "Tình trạng tài sản khi bàn giao?", "qd", "Tài sản bàn giao bình thường, là tài sản số, hoặc không còn."),
    N("D11", "L6", 32, 1, "task", "Đ11. Tài sản số theo BLTTHS Đ.111 k3đ (Đ.31 k3)", "do",
      "Đ11. Điều này áp dụng cho vật chứng, trong khi TT Đ.6 k2 loại trừ vật chứng."),
    N("C17", "L6", 32, 2, "task", "C17. Bổ sung: thu giá trị tương đương khi tài sản không còn, hư hỏng", "cam",
      "C17. Tài sản không còn, hư hỏng, giảm giá trị ở giai đoạn thi hành án: thu giá trị tương đương (NQ Đ.6 k2; TT Đ.29 k1a)."),
    N("U3", "L6", 33, 0, "task", "Cơ quan THADS nộp ngân sách, bàn giao hoặc bán đấu giá (Đ.32)", "buoc",
      "Nộp ngân sách, bàn giao cho cơ quan nhà nước hoặc bán đấu giá."),
    N("U4", "L6", 34, 0, "task", "VKS kiểm sát thi hành án và theo dõi kết quả", "buoc",
      "VKS cùng cấp kiểm sát thi hành án; VKS đã khởi kiện theo dõi kết quả."),
    N("GU4", "L6", 35, 0, "xor", "Bản án bị hủy, sửa?", "qd", "Sau thi hành, bản án giữ nguyên hay bị hủy, sửa."),
    N("C18", "L6", 35, 1, "task", "C18. Hoàn trả tài sản khi bản án bị hủy, sửa", "cam",
      "C18. Hoàn trả tài sản khi bản án, quyết định bị hủy, sửa sau thi hành; nối với bồi thường nhà nước (Đ.34 k2)."),
    N("E4", "L6", 36, 0, "end", "Tài sản đã thu hồi; không xử lý lại khi phục hồi hình sự", "ket",
      "Kết thúc. Tài sản đã thu hồi không xử lý lại khi vụ án hình sự phục hồi (NQ Đ.4 k4)."),
    N("E5", "L6", 30, 1, "end", "Trả lại tài sản", "ket", "Kết thúc. Trả lại tài sản, hủy bỏ BPKCTT."),
]


FLOWS = [
    ("A0", "A1", ""),
    ("A1", "A2", ""),
    ("A2", "C1", ""),
    ("C1", "GKB", ""),
    ("GKB", "PGKB", "Có"),
    ("GKB", "A3", "Không"),
    ("PGKB", "A3", ""),
    ("PGKB", "B1", "Song song"),
    ("A3", "A4", "Có"),
    ("A3", "A5", "Có, VKS ra QĐ"),
    ("A3", "A6", "Có, không gửi đề nghị"),
    ("A3", "E1", "Không"),
    ("A6", "A7", ""),
    ("A7", "A4", "Gửi đề nghị"),
    ("A7", "D2", "Từ chối không căn cứ"),
    ("A7", "E1", "Từ chối có căn cứ"),
    ("A4", "GA4", ""),
    ("GA4", "C2", "Quá 30 ngày"),
    ("GA4", "T1", "Đúng hạn"),
    ("A5", "T1", ""),
    ("C2", "T1", ""),
    ("D2", "T1", ""),
    ("B1", "B2", ""),
    ("B2", "B3", "Không đề nghị"),
    ("B2", "B4", "Có căn cứ, cần thiết"),
    ("B3", "E2", ""),
    ("C5", "B4", ""),
    ("B4", "B5", ""),
    ("B5", "B6", "Chấp nhận"),
    ("B5", "C7", "Không chấp nhận"),
    ("C7", "GC7", ""),
    ("GC7", "B6", "Chấp nhận"),
    ("GC7", "E2", "Không chấp nhận"),
    ("B6", "C6", ""),
    ("C6", "C8", ""),
    ("C8", "E2", "Đã hủy bỏ"),
    ("T1", "T2", ""),
    ("T2", "D3", "Không thuộc thẩm quyền"),
    ("T2", "T4", "Hồ sơ chưa đủ"),
    ("T2", "T5", "Không đủ căn cứ"),
    ("T2", "T6", "Đủ căn cứ, đúng thẩm quyền"),
    ("D3", "T1", "VKS nhận hồ sơ kiểm tra lại"),
    ("T4", "T1", "Đã bổ sung"),
    ("T4", "C3", "Quá hạn"),
    ("C3", "T5", ""),
    ("T5", "C4", ""),
    ("T5", "C8", "Nếu đã có BPKCTT"),
    ("C4", "T6", "Chấp nhận"),
    ("C4", "E2", "Không chấp nhận"),
    ("T6", "T7", ""),
    ("T6", "D4", ""),
    ("T6", "C5", "Tài sản chưa bị kê biên"),
    ("T7", "X1", ""),
    ("D4", "X1", ""),
    ("X1", "X2", ""),
    ("X1", "D5", ""),
    ("X1", "C9", "Tài sản ở nước ngoài"),
    ("X1", "C11", "Giá trị thay đổi"),
    ("X1", "X5", "Phức tạp, bất khả kháng"),
    ("X1", "C12", "Vụ án hình sự phục hồi"),
    ("X2", "C10", ""),
    ("D5", "C10", ""),
    ("C9", "C10", ""),
    ("X5", "C10", ""),
    ("C11", "D3", "Chuyển vụ việc"),
    ("C12", "X7", ""),
    ("C10", "X8", ""),
    ("X8", "X9", "Không có căn cứ"),
    ("X8", "K1", "Có căn cứ, cấp trên phân công"),
    ("X8", "K3", "Có căn cứ, tự khởi kiện"),
    ("X9", "C4", ""),
    ("X9", "C8", "Nếu đã có BPKCTT"),
    ("X7", "C8", "Nếu đã có BPKCTT"),
    ("K1", "D6", ""),
    ("D6", "K3", ""),
    ("K3", "K4", "Có"),
    ("K3", "K5", "Không"),
    ("K4", "K6", ""),
    ("K5", "K6", ""),
    ("K6", "L1", ""),
    ("L1", "L2", "Cần làm rõ"),
    ("L2", "L1", "Đã làm rõ"),
    ("L1", "L3", "Không thuộc thẩm quyền"),
    ("L3", "L1", "Tòa án có thẩm quyền"),
    ("L1", "C13", "Trả lại"),
    ("C13", "L4", "Kiến nghị được chấp nhận"),
    ("L1", "L4", "Đủ điều kiện"),
    ("L4", "L5", ""),
    ("L5", "L6", ""),
    ("L6", "GL6", ""),
    ("GL6", "L7", "Xét xử, xét đơn"),
    ("GL6", "C14", "Việc dân sự có bị đơn"),
    ("GL6", "D9", "Tự nguyện giao nộp"),
    ("GL6", "D10", "Thay đổi, rút"),
    ("GL6", "H1", "Vụ án hình sự phục hồi"),
    ("C14", "K4", "Khởi kiện lại"),
    ("D9", "U1", "QĐ có hiệu lực"),
    ("D10", "GD10", ""),
    ("GD10", "L7", "Thay đổi, rút một phần"),
    ("GD10", "H4", "Rút toàn bộ"),
    ("L7", "L8", ""),
    ("H1", "H2", ""),
    ("H2", "H3", ""),
    ("H3", "H4", "Đã giải quyết toàn bộ tài sản"),
    ("H3", "C15", "Còn tài sản hoặc lại đình chỉ"),
    ("C15", "L6", "Tiếp tục giải quyết"),
    ("H4", "E3", ""),
    ("L8", "C16", ""),
    ("C16", "GC16", ""),
    ("GC16", "P1", "Có kháng cáo, kháng nghị"),
    ("GC16", "P2", "Không có, đã có hiệu lực"),
    ("P1", "P2", ""),
    ("P2", "U1", "Có"),
    ("P2", "E5", "Không, hủy bỏ BPKCTT"),
    ("U1", "U2", ""),
    ("U2", "GU2", ""),
    ("GU2", "U3", "Bình thường"),
    ("GU2", "D11", "Tài sản số"),
    ("GU2", "C17", "Không còn tài sản"),
    ("D11", "U3", ""),
    ("C17", "U3", ""),
    ("U3", "U4", ""),
    ("U4", "GU4", ""),
    ("GU4", "C18", "Có"),
    ("GU4", "E4", "Không"),
    ("C18", "E4", ""),
]

ASSOCS = [
    ("B1", "D1"),
    ("X1", "D7"),
    ("L4", "D8"),
]

# Manual waypoints for backward / long cross-lane flows.
# Coordinates filled after bounds are computed.


def lane_index(lane_id: str) -> int:
    return [x[0] for x in LANES].index(lane_id)


def size_of(kind: str) -> tuple[int, int]:
    if kind in ("start", "end"):
        return EV, EV
    if kind in ("xor", "and"):
        return GW, GW
    if kind == "note":
        return NOTE_W, NOTE_H
    return TASK_W, TASK_H


def bounds_of(node: dict) -> tuple[int, int, int, int]:
    w, h = size_of(node["kind"])
    cell_x = ORIGIN_X + node["col"] * COL_W
    lane_y = POOL_Y + lane_index(node["lane"]) * LANE_H
    cell_y = lane_y + 46 + node["row"] * ROW_H
    x = cell_x + (TASK_W - w) // 2
    y = cell_y + (TASK_H - h) // 2
    return x, y, w, h


def center(b):
    x, y, w, h = b
    return x + w / 2, y + h / 2


def _norm(points):
    out = []
    for p in points:
        q = (round(p[0]), round(p[1]))
        if not out or out[-1] != q:
            out.append(q)
    # drop colinear middle points
    cleaned = []
    for p in out:
        cleaned.append(p)
        while len(cleaned) >= 3:
            a, b, c = cleaned[-3], cleaned[-2], cleaned[-1]
            if (a[0] == b[0] == c[0]) or (a[1] == b[1] == c[1]):
                cleaned.pop(-2)
            else:
                break
    return cleaned


def _inside(px, py, box, pad=0):
    x, y, w, h = box
    return (x - pad) < px < (x + w + pad) and (y - pad) < py < (y + h + pad)


def _segment_hits_box(x1, y1, x2, y2, box, pad=1):
    x, y, w, h = box
    x -= pad
    y -= pad
    w += 2 * pad
    h += 2 * pad
    if abs(y1 - y2) < 0.6:
        if y1 <= y or y1 >= y + h:
            return False
        left, right = min(x1, x2), max(x1, x2)
        return right > x and left < x + w
    if abs(x1 - x2) < 0.6:
        if x1 <= x or x1 >= x + w:
            return False
        top, bot = min(y1, y2), max(y1, y2)
        return bot > y and top < y + h
    return True


def _clear(p1, p2, obstacles):
    return not any(_segment_hits_box(p1[0], p1[1], p2[0], p2[1], box) for box in obstacles)


def _ports(box, gap=14):
    x, y, w, h = box
    cx, cy = x + w / 2, y + h / 2
    return [
        ((x + w, cy), (x + w + gap, cy)),
        ((x, cy), (x - gap, cy)),
        ((cx, y), (cx, y - gap)),
        ((cx, y + h), (cx, y + h + gap)),
    ]


def _astar(start, goal, points, blocked):
    import heapq

    by_y = {}
    by_x = {}
    for p in points:
        by_y.setdefault(p[1], []).append(p[0])
        by_x.setdefault(p[0], []).append(p[1])
    for y in by_y:
        by_y[y] = sorted(set(by_y[y]))
    for x in by_x:
        by_x[x] = sorted(set(by_x[x]))

    def neighbors(p):
        x, y = p
        xs = by_y.get(y, [])
        ys = by_x.get(x, [])
        out = []
        if x in xs:
            i = xs.index(x)
            if i > 0:
                out.append((xs[i - 1], y))
            if i + 1 < len(xs):
                out.append((xs[i + 1], y))
        if y in ys:
            i = ys.index(y)
            if i > 0:
                out.append((x, ys[i - 1]))
            if i + 1 < len(ys):
                out.append((x, ys[i + 1]))
        return out

    open_heap = [(0, start)]
    came = {start: None}
    cost = {start: 0}
    while open_heap:
        _, cur = heapq.heappop(open_heap)
        if cur == goal:
            path = [cur]
            while came[path[-1]] is not None:
                path.append(came[path[-1]])
            path.reverse()
            return path
        for nxt in neighbors(cur):
            if nxt in blocked and nxt not in (start, goal):
                continue
            if not _clear(cur, nxt, blocked_boxes):
                continue
            step = abs(nxt[0] - cur[0]) + abs(nxt[1] - cur[1])
            # small bend penalty keeps routes straighter
            bend = 0
            prev = came[cur]
            if prev is not None and (prev[0] == cur[0]) != (cur[0] == nxt[0]):
                bend = 18
            new_cost = cost[cur] + step + bend
            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                came[nxt] = cur
                heur = abs(goal[0] - nxt[0]) + abs(goal[1] - nxt[1])
                heapq.heappush(open_heap, (new_cost + heur, nxt))
    return None


# filled per route() call; A* neighbor check reads this
blocked_boxes = []


def route(src_b, dst_b, obstacles=None, via=None):
    global blocked_boxes
    if via:
        return via
    obstacles = list(obstacles or [])
    margin = 10
    hard = obstacles + [src_b, dst_b]
    blocked_boxes = hard

    xs, ys = set(), set()
    for x, y, w, h in hard:
        xs.update((round(x - margin), round(x + w + margin), round(x + w / 2)))
        ys.update((round(y - margin), round(y + h + margin), round(y + h / 2)))

    src_ports = _ports(src_b)
    dst_ports = _ports(dst_b)
    for _, outer in src_ports + dst_ports:
        xs.add(round(outer[0]))
        ys.add(round(outer[1]))

    points = set()
    blocked_pts = set()
    for x in xs:
        for y in ys:
            pt = (x, y)
            if any(_inside(x, y, box, pad=1) for box in hard):
                blocked_pts.add(pt)
            else:
                points.add(pt)

    best = None
    best_len = None
    for src_border, src_outer in src_ports:
        so = (round(src_outer[0]), round(src_outer[1]))
        if so in blocked_pts or any(_inside(so[0], so[1], box, pad=0) for box in obstacles):
            continue
        if not _clear(src_border, so, obstacles):
            continue
        points.add(so)
        for dst_border, dst_outer in dst_ports:
            do = (round(dst_outer[0]), round(dst_outer[1]))
            if do in blocked_pts or any(_inside(do[0], do[1], box, pad=0) for box in obstacles):
                continue
            if not _clear(do, dst_border, obstacles):
                continue
            points.add(do)
            path = _astar(so, do, points, blocked_pts)
            if not path:
                continue
            full = _norm([src_border, *path, dst_border])
            length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(full, full[1:]))
            # prefer paths that do not cut other nodes; all found paths are already clear
            if best_len is None or length < best_len:
                best, best_len = full, length
    if best:
        return best

    # last resort: go below every obstacle
    sx, sy, sw, sh = src_b
    dx, dy, dw, dh = dst_b
    floor = max([b[1] + b[3] for b in hard] + [sy + sh, dy + dh]) + 24
    return _norm([
        (sx + sw / 2, sy + sh),
        (sx + sw / 2, floor),
        (dx + dw / 2, floor),
        (dx + dw / 2, dy + dh),
    ])


def xml_text(value: str) -> str:
    return escape(value, {"'": "&apos;", '"': "&quot;"})


def color_attrs(color: str) -> str:
    if color not in COLORS or color in ("buoc", "qd"):
        return ""
    fill, stroke = COLORS[color]
    return (
        f' bioc:stroke="{stroke}" bioc:fill="{fill}"'
        f' color:background-color="{fill}" color:border-color="{stroke}"'
    )


def build():
    by_id = {n["id"]: n for n in NODES}
    missing = [i for pair in FLOWS for i in pair[:2] if i not in by_id]
    missing += [i for pair in ASSOCS for i in pair if i not in by_id]
    if missing:
        raise SystemExit(f"Thiếu nút: {sorted(set(missing))}")

    # collision check
    occupied = {}
    for n in NODES:
        key = (n["lane"], n["col"], n["row"])
        if key in occupied:
            raise SystemExit(f"Trùng ô {key}: {occupied[key]} và {n['id']}")
        occupied[key] = n["id"]

    bounds = {n["id"]: bounds_of(n) for n in NODES}
    max_right = max(b[0] + b[2] for b in bounds.values())
    pool_w = max_right - POOL_X + 80
    pool_h = LANE_H * len(LANES)

    incoming = {n["id"]: [] for n in NODES}
    outgoing = {n["id"]: [] for n in NODES}
    flow_ids = []
    for i, (src, dst, name) in enumerate(FLOWS, 1):
        fid = f"F_{src}_{dst}"
        if fid in flow_ids:
            fid = f"{fid}_{i}"
        flow_ids.append(fid)
        outgoing[src].append(fid)
        incoming[dst].append(fid)

    assoc_ids = []
    for src, dst in ASSOCS:
        aid = f"A_{src}_{dst}"
        assoc_ids.append(aid)

    lines = []
    lines.append('<?xml version="1.0" encoding="UTF-8"?>')
    lines.append(
        '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
        'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
        'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
        'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
        'xmlns:bioc="http://bpmn.io/schema/bpmn/biocolor/1.0" '
        'xmlns:color="http://www.omg.org/spec/BPMN/non-normative/color/1.0" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'id="Definitions_14" name="BPMN 14. Quy trình tổng thể thu hồi tài sản không qua kết tội" '
        'targetNamespace="http://vks.gov.vn/tskkt">'
    )
    lines.append('<bpmn:collaboration id="Collab_14">')
    lines.append(
        "<bpmn:documentation>BPMN 14. Quy trình tổng thể thu hồi tài sản không qua kết tội, "
        "chuyển từ sơ đồ so-do-thu-hoi-tai-san-khong-qua-ket-toi.mmd. "
        "Căn cứ NQ 61/2026/QH16 và dự thảo TTLT ngày 23.12.2026. "
        "Màu cam (C): thiếu bước hoặc thiếu biểu mẫu. Màu đỏ (Đ): quy định chưa phù hợp.</bpmn:documentation>"
    )
    lines.append(
        '<bpmn:participant id="Pool_14" name="QUY TRÌNH THU HỒI TÀI SẢN KHÔNG QUA KẾT TỘI" processRef="Process_14" />'
    )
    for n in NODES:
        if n["kind"] == "note":
            lines.append(
                f'<bpmn:textAnnotation id="{n["id"]}"><bpmn:text>{xml_text(n["name"] + ". " + n["doc"])}</bpmn:text></bpmn:textAnnotation>'
            )
    lines.append('<bpmn:textAnnotation id="Legend_mau"><bpmn:text>Xanh dương: bước đã có biểu mẫu TSKKT trong dự thảo</bpmn:text></bpmn:textAnnotation>')
    lines.append('<bpmn:textAnnotation id="Legend_cam"><bpmn:text>Màu cam (C): thiếu bước hoặc thiếu biểu mẫu, đề xuất bổ sung</bpmn:text></bpmn:textAnnotation>')
    lines.append('<bpmn:textAnnotation id="Legend_do"><bpmn:text>Màu đỏ (Đ): quy định của dự thảo chưa phù hợp</bpmn:text></bpmn:textAnnotation>')
    lines.append('<bpmn:textAnnotation id="Legend_luat"><bpmn:text>Xám: bước theo BLTTDS, BLTTHS, Luật THADS</bpmn:text></bpmn:textAnnotation>')
    for (src, dst), aid in zip(ASSOCS, assoc_ids):
        lines.append(f'<bpmn:association id="{aid}" sourceRef="{src}" targetRef="{dst}" />')
    lines.append("</bpmn:collaboration>")

    lines.append('<bpmn:process id="Process_14" name="Quy trình tổng thể thu hồi tài sản không qua kết tội" isExecutable="false">')
    lines.append('<bpmn:laneSet id="LS_14">')
    for lane_id, lane_name in LANES:
        lines.append(f'<bpmn:lane id="Lane_{lane_id}" name="{xml_text(lane_name)}">')
        for n in NODES:
            if n["lane"] == lane_id and n["kind"] != "note":
                lines.append(f'<bpmn:flowNodeRef>{n["id"]}</bpmn:flowNodeRef>')
        lines.append("</bpmn:lane>")
    lines.append("</bpmn:laneSet>")

    tag = {
        "start": "startEvent",
        "end": "endEvent",
        "task": "userTask",
        "xor": "exclusiveGateway",
        "and": "parallelGateway",
    }
    for n in NODES:
        if n["kind"] == "note":
            continue
        t = tag[n["kind"]]
        name_attr = f' name="{xml_text(n["name"])}"' if n["name"] else ""
        lines.append(f'<bpmn:{t} id="{n["id"]}"{name_attr}>')
        if n["doc"]:
            lines.append(f'<bpmn:documentation>{xml_text(n["doc"])}</bpmn:documentation>')
        for fid in incoming[n["id"]]:
            lines.append(f"<bpmn:incoming>{fid}</bpmn:incoming>")
        for fid in outgoing[n["id"]]:
            lines.append(f"<bpmn:outgoing>{fid}</bpmn:outgoing>")
        lines.append(f"</bpmn:{t}>")

    for (src, dst, name), fid in zip(FLOWS, flow_ids):
        name_attr = f' name="{xml_text(name)}"' if name else ""
        lines.append(
            f'<bpmn:sequenceFlow id="{fid}"{name_attr} sourceRef="{src}" targetRef="{dst}" />'
        )
    lines.append("</bpmn:process>")

    lines.append(
        '<bpmndi:BPMNDiagram id="Diagram_14" name="BPMN 14. Quy trình tổng thể">'
        '<bpmndi:BPMNPlane id="Plane_14" bpmnElement="Collab_14">'
    )
    lines.append(
        f'<bpmndi:BPMNShape id="Pool_14_di" bpmnElement="Pool_14" isHorizontal="true">'
        f'<dc:Bounds x="{POOL_X}" y="{POOL_Y}" width="{pool_w}" height="{pool_h}" /></bpmndi:BPMNShape>'
    )
    for i, (lane_id, _) in enumerate(LANES):
        y = POOL_Y + i * LANE_H
        lines.append(
            f'<bpmndi:BPMNShape id="Lane_{lane_id}_di" bpmnElement="Lane_{lane_id}" isHorizontal="true">'
            f'<dc:Bounds x="{POOL_X + 30}" y="{y}" width="{pool_w - 30}" height="{LANE_H}" /></bpmndi:BPMNShape>'
        )

    for n in NODES:
        x, y, w, h = bounds[n["id"]]
        extra = color_attrs(n["color"])
        marker = ' isMarkerVisible="true"' if n["kind"] == "xor" else ""
        lines.append(
            f'<bpmndi:BPMNShape id="{n["id"]}_di" bpmnElement="{n["id"]}"{marker}{extra}>'
            f'<dc:Bounds x="{x}" y="{y}" width="{w}" height="{h}" />'
        )
        if n["kind"] in ("start", "end", "xor", "and") and n["name"]:
            lw = min(180, max(80, len(n["name"]) * 6))
            lx = x + w / 2 - lw / 2
            ly = y + h + 4
            lines.append(
                f'<bpmndi:BPMNLabel><dc:Bounds x="{lx:.0f}" y="{ly:.0f}" width="{lw:.0f}" height="28" /></bpmndi:BPMNLabel>'
            )
        lines.append("</bpmndi:BPMNShape>")

    # legend under pool
    legend_y = POOL_Y + pool_h + 24
    legends = [
        ("Legend_mau", 90, "#DBEAFE", "#1D4ED8"),
        ("Legend_cam", 430, "#FED7AA", "#C2410C"),
        ("Legend_do", 770, "#FECACA", "#B91C1C"),
        ("Legend_luat", 1110, "#E5E7EB", "#6B7280"),
    ]
    for lid, lx, fill, stroke in legends:
        lines.append(
            f'<bpmndi:BPMNShape id="{lid}_di" bpmnElement="{lid}" bioc:stroke="{stroke}" bioc:fill="{fill}" '
            f'color:background-color="{fill}" color:border-color="{stroke}">'
            f'<dc:Bounds x="{lx}" y="{legend_y}" width="320" height="40" /></bpmndi:BPMNShape>'
        )

    routed = []
    for (src, dst, name), fid in zip(FLOWS, flow_ids):
        obstacles = [bounds[n["id"]] for n in NODES if n["id"] not in (src, dst)]
        pts = route(bounds[src], bounds[dst], obstacles)
        routed.append((fid, src, dst, name, pts))
        wp = "".join(f'<di:waypoint x="{x:.0f}" y="{y:.0f}" />' for x, y in pts)
        wp = "".join(f'<di:waypoint x="{x:.0f}" y="{y:.0f}" />' for x, y in pts)
        label = ""
        if name:
            mx = sum(p[0] for p in pts) / len(pts)
            my = sum(p[1] for p in pts) / len(pts) - 16
            lw = min(160, max(36, len(name) * 6))
            label = f'<bpmndi:BPMNLabel><dc:Bounds x="{mx:.0f}" y="{my:.0f}" width="{lw:.0f}" height="14" /></bpmndi:BPMNLabel>'
        lines.append(f'<bpmndi:BPMNEdge id="{fid}_di" bpmnElement="{fid}">{wp}{label}</bpmndi:BPMNEdge>')

    for (src, dst), aid in zip(ASSOCS, assoc_ids):
        obstacles = [bounds[n["id"]] for n in NODES if n["id"] not in (src, dst)]
        pts = route(bounds[src], bounds[dst], obstacles)
        routed.append((aid, src, dst, "", pts))
        wp = "".join(f'<di:waypoint x="{x:.0f}" y="{y:.0f}" />' for x, y in pts)
        lines.append(f'<bpmndi:BPMNEdge id="{aid}_di" bpmnElement="{aid}">{wp}</bpmndi:BPMNEdge>')

    leftovers = []
    for fid, src, dst, name, pts in routed:
        for n in NODES:
            if n["id"] in (src, dst):
                continue
            box = bounds[n["id"]]
            if any(_segment_hits_box(a[0], a[1], b[0], b[1], box, pad=0) for a, b in zip(pts, pts[1:])):
                leftovers.append(f"{src}->{dst} hits {n['id']}")
    if leftovers:
        print("CANH BAO duong noi con de node:")
        for item in leftovers:
            print(" ", item)
    else:
        print("Moi duong noi deu tranh node.")

    lines.append("</bpmndi:BPMNPlane></bpmndi:BPMNDiagram></bpmn:definitions>")
    xml = "\n".join(lines) + "\n"
    BPMN_PATH.write_text(xml, encoding="utf-8")

    info = {}
    colors = {}
    for n in NODES:
        info[n["id"]] = {"name": n["name"] or n["id"], "doc": n["doc"]}
        colors[n["id"]] = n["color"]
    for lid, text in (
        ("Legend_mau", "Xanh dương: bước đã có biểu mẫu TSKKT trong dự thảo"),
        ("Legend_cam", "Màu cam (C): thiếu bước hoặc thiếu biểu mẫu, đề xuất bổ sung"),
        ("Legend_do", "Màu đỏ (Đ): quy định của dự thảo chưa phù hợp"),
        ("Legend_luat", "Xám: bước theo BLTTDS, BLTTHS, Luật THADS"),
    ):
        info[lid] = {"name": text, "doc": ""}
        colors[lid] = {"Legend_mau": "mau", "Legend_cam": "cam", "Legend_do": "do", "Legend_luat": "luat"}[lid]

    if (BUILD / "bpmn-navigated-viewer.production.min.js").exists():
        write_html(xml, info, colors)
    else:
        patch_html(xml, info, colors)
    print(f"Wrote {BPMN_PATH.name} ({BPMN_PATH.stat().st_size} bytes)")
    print(f"Wrote {HTML_PATH.name} ({HTML_PATH.stat().st_size} bytes)")
    print(f"nodes={len(NODES)} flows={len(FLOWS)} pool={pool_w}x{pool_h}")


def _replace_const(text: str, name: str, value_json: str, next_name: str) -> str:
    start = text.find(f"const {name} = ")
    end = text.find(f"\nconst {next_name} = ", start)
    if start < 0 or end < 0:
        raise SystemExit(f"Khong thay const {name} trong HTML")
    return text[:start] + f"const {name} = " + value_json + ";" + text[end:]


def patch_html(xml: str, info: dict, colors: dict):
    text = HTML_PATH.read_text(encoding="utf-8")
    text = _replace_const(text, "XML", json.dumps(xml, ensure_ascii=False), "INFO")
    text = _replace_const(text, "INFO", json.dumps(info, ensure_ascii=False), "COLORS")
    text = _replace_const(text, "COLORS", json.dumps(colors, ensure_ascii=False), "PALETTE")
    HTML_PATH.write_text(text, encoding="utf-8")


def write_html(xml: str, info: dict, colors: dict):
    css_parts = [
        (BUILD / "assets" / "diagram-js.css").read_text(encoding="utf-8"),
        (BUILD / "assets" / "bpmn-js.css").read_text(encoding="utf-8"),
        (BUILD / "assets" / "bpmn-font" / "css" / "bpmn-embedded.css").read_text(encoding="utf-8"),
    ]
    viewer_js = (BUILD / "bpmn-navigated-viewer.production.min.js").read_text(encoding="utf-8")
    page_css = """
html,body{margin:0;height:100%;font:14px/1.45 Arial,Helvetica,sans-serif;color:#1f2937;background:#fff}
body{display:grid;grid-template-rows:auto auto minmax(0,1fr);height:100vh}
header{padding:10px 16px;border-bottom:1px solid #d1d5db;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
h1{font-size:16px;margin:0;flex:1 1 280px}
.t button,.t a{font:inherit;padding:6px 10px;border:1px solid #9ca3af;border-radius:4px;background:#fff;color:inherit;cursor:pointer;text-decoration:none}
.legend{display:flex;gap:8px;flex-wrap:wrap;align-items:center;padding:8px 16px;border-bottom:1px solid #e5e7eb;background:#f8fafc}
.legend span{display:inline-block;border:1px solid #cbd5e1;border-radius:4px;padding:3px 8px;font-size:12px;line-height:1.3}
#canvas{position:absolute;inset:0}
#p{position:absolute;right:12px;bottom:12px;width:min(420px,calc(100% - 24px));max-height:55%;overflow:auto;background:#fff;border:1px solid #6b7280;border-radius:6px;padding:12px 14px;display:none;z-index:5}
#p h2{font-size:15px;margin:0 24px 6px 0}#p p{margin:6px 0;white-space:pre-line}
#p .x{position:absolute;right:8px;top:6px;border:0;background:none;font-size:20px;cursor:pointer}
main{position:relative;min-height:0}
.djs-container{background:#fff}
.hint{color:#4b5563;font-size:12px}
"""
    html_doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>BPMN quy trình thu hồi tài sản không qua kết tội</title>
<style>
{"".join(css_parts)}
{page_css}
</style>
</head>
<body>
<header>
  <h1>BPMN 14. Quy trình tổng thể thu hồi tài sản không qua kết tội</h1>
  <div class="hint">Kéo để di chuyển, lăn chuột để phóng to. Bấm vào ô để xem căn cứ.</div>
  <div class="t">
    <button id="zi" type="button" aria-label="Phóng to">+</button>
    <button id="zo" type="button" aria-label="Thu nhỏ">−</button>
    <button id="zf" type="button">Vừa khung</button>
    <a href="Xem-bo-so-do-BPMN.html">Bộ sơ đồ BPMN 00–13</a>
  </div>
</header>
<div class="legend">
  <span style="background:#DBEAFE;border-color:#1D4ED8">Xanh: đã có mẫu TSKKT</span>
  <span style="background:#fff;border-color:#475569">Trắng: có quy định, không có mẫu riêng</span>
  <span style="background:#E5E7EB;border-color:#6B7280">Xám: theo BLTTDS, BLTTHS, Luật THADS</span>
  <span style="background:#FED7AA;border-color:#C2410C">Cam (C): đề xuất bổ sung</span>
  <span style="background:#FECACA;border-color:#B91C1C">Đỏ (Đ): quy định chưa phù hợp</span>
</div>
<main>
  <div id="canvas"></div>
  <div id="p"></div>
</main>
<script>
{viewer_js}
</script>
<script>
const XML = {json.dumps(xml, ensure_ascii=False)};
const INFO = {json.dumps(info, ensure_ascii=False)};
const COLORS = {json.dumps(colors, ensure_ascii=False)};
const PALETTE = {json.dumps({k: {"fill": v[0], "stroke": v[1]} for k, v in COLORS.items()}, ensure_ascii=False)};
const viewer = new BpmnJS({{ container: '#canvas' }});
function paint() {{
  const registry = viewer.get('elementRegistry');
  registry.forEach(function(el) {{
    const key = COLORS[el.id];
    if (!key || !PALETTE[key]) return;
    const gfx = registry.getGraphics(el);
    if (!gfx) return;
    const visual = gfx.querySelector('.djs-visual');
    if (!visual) return;
    const shape = visual.querySelector('rect, circle, polygon, path');
    if (!shape) return;
    shape.style.fill = PALETTE[key].fill;
    shape.style.stroke = PALETTE[key].stroke;
    if (key === 'ket') {{
      visual.querySelectorAll('text, tspan').forEach(function(t) {{ t.style.fill = '#fff'; }});
    }}
  }});
}}
function showInfo(id) {{
  const item = INFO[id];
  const panel = document.getElementById('p');
  if (!item || !item.name) {{ panel.style.display = 'none'; return; }}
  panel.innerHTML = '<button class="x" type="button" aria-label="Đóng">×</button><h2></h2><p></p>';
  panel.querySelector('h2').textContent = item.name;
  panel.querySelector('p').textContent = item.doc || '';
  panel.style.display = 'block';
  panel.querySelector('.x').onclick = function() {{ panel.style.display = 'none'; }};
}}
viewer.importXML(XML).then(function() {{
  paint();
  const canvas = viewer.get('canvas');
  window.viewer = viewer;
  const q = new URLSearchParams(location.hash.replace(/^#/, ''));
  const focus = q.get('el');
  const zoom = parseFloat(q.get('z') || '');
  if (focus) {{
    canvas.zoom(zoom || 0.8);
    canvas.scrollToElement(focus);
  }} else {{
    canvas.zoom('fit-viewport');
    if (canvas.zoom() < 0.42) {{
      canvas.zoom(0.62);
      canvas.scrollToElement('A0');
    }}
  }}
  viewer.get('eventBus').on('element.click', function(e) {{
    if (e.element && INFO[e.element.id]) showInfo(e.element.id);
  }});
}}).catch(function(err) {{
  document.getElementById('canvas').textContent = 'Không mở được sơ đồ BPMN: ' + err;
}});
document.getElementById('zi').onclick = function() {{ viewer.get('zoomScroll').stepZoom(1); }};
document.getElementById('zo').onclick = function() {{ viewer.get('zoomScroll').stepZoom(-1); }};
document.getElementById('zf').onclick = function() {{ viewer.get('canvas').zoom('fit-viewport'); }};
</script>
</body>
</html>
"""
    HTML_PATH.write_text(html_doc, encoding="utf-8")


if __name__ == "__main__":
    build()

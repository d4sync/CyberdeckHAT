# Hàn và bật nguồn lần đầu

Làm **đúng thứ tự**. Mỗi bước phải đạt rồi mới sang bước sau.
Điện áp đúng lấy từ giá trị linh kiện và datasheet. Board chưa từng được chế tạo nên chưa có số đo thật để đối chiếu. Số có dấu (*) là ngưỡng tự chọn để dừng lại cho an toàn.

**Tọa độ (x, y):** mm, nhìn từ **mặt trước** (mặt màn hình), gốc ở góc trên trái. Linh kiện nằm ở mặt sau, nên khi lật board sang trái/phải thì x bị đảo: điểm x = 70 nằm cách mép trái 16 mm.

"**Dây 1 kΩ**" trong tài liệu này là một điện trở 1 kΩ nối 3V3_AON (J13 chân 1) tới pad PWR_EN (69.6, 92.4), dùng để bật 5 V bằng tay khi chưa có firmware.

## 0. Bảy điều dễ làm cháy board hoặc cháy pin

1. **Chỉ dùng hai pin 1S (3.7 V)** cùng loại, mỗi ổ một pin. **Không cắm pin 2S.** Trước khi cắm, đo cực ở đầu dây: cả J16 và J17 đều chân 1 là **dương**, chân 2 là **âm**. Đọc [battery.md](battery.md) trước.
2. **J17, J16, B+, BM, B− nằm trước cầu chì F1, và B− không phải GND.** Chập ở đó chỉ còn mạch bảo vệ trong pin. Không hàn dây của pin đang có điện: hàn dây rời có đầu cắm (thứ tự B−, BM, B+), đo cực, bọc cách điện, rồi mới cắm pin.
   Trước khi ấn phích vào J16/J17: bắt cả hai trụ bên phải (82.5, 87), (82, 133) hoặc kê mặt trước dưới ổ, nếu không tụ C21 có thể nứt.
3. **Mỗi lúc chỉ một nguồn ở đầu pin:** hai ổ J16/J17, hoặc ba pad B+/BM/B−, không bao giờ cả hai. **Rút USB-C trước khi cắm hoặc tháo pin.**
4. **Không cắm USB-C khi đầu pin đang nối với nguồn phòng lab.** Bộ sạc sẽ đẩy dòng ngược vào nguồn lab.
5. **Không gắn Pi trước khi xong bước 5**, và chỉ gắn khi 5V_SW đã xả dưới 0.5 V.
6. **Khi Pi đã gắn trên board, không cắm thêm nguồn vào cổng USB-C của Pi.**
7. **Không cắm màn hình trước khi đo J7** theo bước 7.

Pin LiPo: làm trên mặt không cháy, không để pin cắm khi vắng mặt trong những ngày đầu.

## 1. Dụng cụ

- Nguồn lab chỉnh được dòng giới hạn, đồng hồ, kính lúp hoặc kính hiển vi, khò và stencil. Máy hiện sóng nếu có.
- Củ sạc USB-C PD 20 W, nhãn **chỉ có 5/9/12 V**. Không dùng củ có mức 15 V hoặc 20 V trước khi đo được đúng 9 V ở bước 3.
- Điện trở: 1 kΩ (bật nguồn), 100 Ω (xả tụ), 75 kΩ (thử quá áp), 330 Ω 1 W (tải giả đèn nền), 5 Ω 10 W (tải 1 A), 1.7 Ω 25 W hoặc tải điện tử (tải 3 A), hai con 10 Ω 5 W (thử mạch bảo vệ pin).
- Nguồn lab thứ hai cho phần thử mạch bảo vệ. Hai nguồn phải cách ly với nhau, không nối cực âm nào với đất.

## 1b. Bảng test point

Pad trần ở mặt sau, có chữ silk bên cạnh. Mọi pad nằm ngoài vùng Pi che, nên đo được khi Pi đã gắn.

| Chữ trên board | Net | Tọa độ (x, y) | Phải thấy |
|---|---|---|---|
| VBUS | VBUS_USB | 55.0, 129.5 | khoảng 9 V khi cắm sạc PD |
| REGN | BQ_REGN | 76.4, 133.3 | khoảng 5 V khi có USB-C |
| VBAT | VBAT (sau cầu chì và Q8) | 76.9, 111.8 | 6.0–8.4 V |
| VSYS | VSYS | 60.2, 84.4 | khoảng 7.2 V, hoặc bằng pin |
| 5VB | 5V_BUCK (trước eFuse) | 71.3, 78.6 | 5.0–5.2 V |
| 5V | 5V_SW (sau eFuse, tới Pi) | 72.7, 62.6 | thấp hơn 5VB 5–30 mV |
| 3V3 | 3V3_AON | 58.7, 118.0 | 3.2–3.4 V |
| 3VK | 3V3_KBD | 20.8, 72.7 | 3.3 V |
| 3VL | 3V3_LCD | 29.0, 64.7 | 3.3 V |
| 3VH | 3V3_HUB | 11.2, 64.7 | 3.3 V |
| 1V8 | 1V8_TP | 15.3, 85.6 | 1.75–1.85 V |
| 2V8 | 2V8_TP | 17.2, 82.0 | 2.7–2.9 V |
| 5VA | 5V_AUD | 15.0, 109.5 | khoảng 5 V |
| 5VP | 5V_AMP | 36.4, 116.5 | 4.6–5.0 V |
| EN | PWR_EN | 69.6, 92.4 | cao là bật 5 V |
| BTN | PWR_KEY | 72.6, 85.0 | thấp khi nhấn nút nguồn |
| FLT | EFUSE_FLT# | 66.0, 65.6 | 3.3 V; thấp là eFuse đã ngắt |
| RUN | RP_RUN | 52.7, 102.2 | 3.3 V; chạm GND để reset RP2040 |
| INT | CHG_INT | 59.6, 110.4 | 3.3 V; xung thấp khi bộ sạc báo |
| SDA / SCL | I2C_SDA / I2C_SCL | 61.4, 107.9 / 62.9, 110.0 | 3.3 V khi rảnh |
| HPD | HP_DET_F | 33.5, 108.3 | đổi mức khi cắm tai nghe |
| BL | BL_PWM | 62.6, 62.7 | PWM đèn nền từ Pi |
| CK, CS, SDI, RST | LCD_SCK, LCD_CS, LCD_SDA, LCD_RESET | 36.4, 58.3 / 59.5 / 60.7 / 61.9 | SPI khởi tạo màn, 3.3 V |
| GND | GND | 57.2, 131.2; 78.4, 103.6; 62.6, 84.4; 68.3, 63.6; 41.5, 58.9; 22.0, 71.0; 29.0, 107.8; 61.4, 105.7 | kẹp mass gần nhóm đang đo |

**Khi U16 đã hàn mà còn trắng:** mỗi chân GPIO của nó có điện trở kéo xuống 50–80 kΩ. Vì vậy FLT và INT đọc 2.7–3.0 V, SDA và SCL đọc 2.9–3.2 V, R92 chân 1 đọc 1.0–1.4 V. Đó không phải lỗi.

**Cố ý không đặt test point** ở các net dưới đây, vì pad thừa làm hỏng trở kháng, tăng nhiễu hoặc dễ chập. Đo ở pad sẵn có:

| Net | Đo ở |
|---|---|
| VBUS_IN / PMID | C3 / C4 |
| BQ_BAT | C10 (70.3, 98.2) |
| 1V1 của RP2040 | C132 (52.7, 114.7) |
| Cặp USB | R87, R88 (RP2040); U12, U13 (ESD) |
| DPI_PCLK | C57 hoặc R30 |
| Nút SW của buck / bộ sạc | L2 chân 1 / C6 chân 2 (67.2, 111.7) và C163 chân 2 (66.9, 101.8), vì pad L1 nằm dưới thân; dùng đầu dò có lò xo mass ngắn |
| LED_A (13 V, tới 39 V khi hở) / LED_K | C54 / R60 |
| AMP_CTRL | R76 chân 1 |
| I2C 1.8 V của trackpad | R96, R95 chân 1 (13.2, 46.0 và 47.6), trước khi gắn Pi |
| 2V8_TP khi đã cắm bàn phím | C172 (17.3, 83.6), vì cáp che pad 2V8 |
| SWD | J13 |

Đừng để đầu dò trượt giữa hai pad cạnh nhau khi đang có điện, nhất là VBAT, VSYS và 5V.

## 2. Hàn khối nguồn trước

U2 (BQ25792) và U6 (TPS566235) có chân nằm dưới thân: dùng stencil và khò, hàn hai con này đầu tiên. Stencil chỉ áp phẳng được khi board còn trống: mở luôn ô của U7, Q5, Q8, U24 và L1 (pad nằm dưới thân, mỏ hàn khó tới hoặc không tới), che băng các ô còn lại. U11, U16 và J10 hàn ở bước sau thì bôi kem thiếc bằng ống tiêm. Sau đó hàn phần còn lại của trang sơ đồ 02, 03, 04 và **trang 11 (hai pin)**, **trừ F1, U8 và hai chỗ để trống C184, R5**. **Không bao giờ hàn C184:** tụ ở đó nứt là chập hai pin. Hai chữ in dễ nhầm: "R92" in cạnh R90, nhưng R92 (200 kΩ) là con ở (59.5, 101.6), còn R90 (1 kΩ) ở (58.0, 101.6). Hàn nhầm hai con này thì chân RP2040 nhận hơn 8 V. Ba chữ nữa in xa linh kiện: "R131", "R132" nằm cạnh D26 và "R136" nằm cạnh D25, nhưng ba trở 47 kΩ đó ở (15.1, 95.6), (15.1, 94.1) và (15.1, 88.1).

Linh kiện của từng bước (vị trí và giá trị: [assembly_drawing.pdf](../hardware/assembly_drawing.pdf)):

| Bước | Trang | Linh kiện |
|---|---|---|
| 2 | 02 | C1–C10, C12, C13, C160, C162, C163, C165–C167, C173, D1–D3, D16–D19, FB4, J1, J3, L1, Q5, R1–R4, R6, R160–R162, R184, R188, U1, U2, U4 |
| 2 | 03 | C20–C24, C26–C30, C32–C41, C175, L2, R10–R14, R17–R20, U6, U7 (U8 để tới bước 7) |
| 2 | 04 | C42, **D28 (hàn trước J5**, hai linh kiện cách nhau 0.6 mm), J5, R30–R54, J4 sau cùng |
| 2 | 11 | C180–C183, C185–C189, D13–D15, F2, F3, J16, J17, L4, Q6–Q8, R180–R183, R185, R186, U23, U24 (F1 ở bước 4) |
| 6 | 07 | C100–C103, C120–C132, Q2, R80–R93, SW4, U16, U17, Y2 (J13 chỉ khi cần nạp) |
| 6 | 09 | C140–C142, D11, D12, D23–D26 (khò, trước J10), R140–R142, SW1–SW3 |
| 7 | 05 | C50–C56, C170, D4, J7, L3, R60, R189, R190, U9, U10 |
| 7 | 06 | C60–C63, C174, C176, D5, J8, J9, L5, R61, R62, R174, U11–U13, U22, Y1 |
| 7 | 07B | C110–C119, C171, C172, D20–D22, D27, J10, Q3, Q4, R94–R101, R110–R116, R120–R126, R130–R136, R175, U18–U21 |
| 7 | 08 | C70–C93, C150, C177, C178, D6–D9, FB1–FB3, J11, J12, Q1, R70–R79, R150, U14, U15 |

Chỗ để trống trên board: C57, C184, R5, và J13 nếu không cần nạp.

**Stencil dày 0.10 mm**, không dùng loại 0.12: chân J10 và U2 quá nhỏ, stencil dày hơn vừa khó nhả kem vừa dễ dính chân.

**J4 (header Pi) không được đi qua lò hoặc khò nóng chung:** nhựa của nó chỉ chịu 200 °C trong 30–60 giây, thiếc không chì chảy ở 217 °C. Dán băng che các lỗ J4 trên stencil, hàn J4 **sau cùng bằng mỏ hàn**. Ngược lại, ba nút SW1–SW3 nên khò: hàn bằng mỏ dễ làm nhựa thông chảy vào trong nút. Dùng ít nhựa thông và không nhúng rửa ba nút này.

Rửa sạch cặn nhựa hàn quanh U2, Q5, C167: mạch mở Q5 chỉ có khoảng 100 nA. Rửa cả quanh **R13, R14**: cặn dẫn điện ở đó có thể đẩy 5 V lên 5.3–5.9 V mà eFuse không ngắt.

**Chiều linh kiện dễ hàn sai:** Q8, U23, U24: chấm silk là chân 1. D13, D14, D15, D3, D11: vạch trên thân ở phía chân 1. U6 chân 1 (VSYS) là góc cạnh pad 2 của C22; chấm silk của nó nằm trên pad nên nhà máy có thể xóa mất, và hàn xoay 180° thì hỏng chip. D2, D5: hàn theo vạch xanh (catốt) trên thân LED, không theo số chân.

**D18, D19 có chiều và quay ngược hướng nhau:** vạch cathode (chân 1) về phía chân CC, tức D18 vạch ở phía x nhỏ, D19 vạch ở phía x lớn. Lắp ngược một con thì sạc chỉ chạy khi cắm cáp một chiều, hoặc không xin được 9 V. Kiểm bằng thang diode: que **đỏ ở GND, đen ở CC** thấy khoảng 0.6–0.8 V, đảo que thì hở. Hai con cùng cỡ D16, D17 thì không có chiều.

L1 không bắt buộc hướng. Nếu nhìn thấy vạch đầu dây quấn thì quay vạch về phía C4.

**Đo ngắn mạch khi chưa cấp nguồn** (thang điện trở, que đen ở GND):

| Đường | Điểm đo | Phải thấy |
|---|---|---|
| VBUS_USB | C1 (52.8, 129.4) | không chập |
| CC1, CC2 với VBUS_USB | D18 chân 1 (35.3, 129.1) và D19 chân 1 (37.3, 128.3), với C1 | không chập: ở J1 hai chân này chỉ cách nhau 0.2 mm |
| VBUS_IN | C3 (67.5, 114.5) | không chập; thông với VBUS_USB qua FB4 |
| PMID | C4 (70.7, 110.9) | không chập |
| VSYS | C8 (71.5, 103.1) | không chập |
| BQ_BAT | C10 (70.3, 98.2) | không chập |
| VBAT | test point VBAT (76.9, 111.8) | không chập, không thông với BATT_P khi chưa hàn F1 |
| CELL_N với GND | pad B− (83.7, 127.1) | không chập (Q6/Q7 đang tắt) |
| Pad pin | B+ với BM, BM với B− | không chập |
| 5V_BUCK | C26 (73.0, 76.3) | không chập, vài chục kΩ |
| 5V_SW | C42 (75.5, 63.7) | không chập |
| 5V_BUCK với 5V_SW | test point 5VB (71.3, 78.6) và 5V (72.7, 62.6) | không gần 0 Ω; gần 0 là cầu thiếc chân 5/6 của U7 (cách nhau 0.2 mm), mất chống quá áp cho Pi |
| 3V3_AON | C13 (58.6, 97.3) | không chập |

"Không chập" là số đo tăng dần rồi đứng ở mức trên khoảng 1 kΩ (*). Nếu dưới 100 Ω (*), dừng lại tìm cầu thiếc.

**Đo các chân chọn cấu hình.** Que đen ở GND, que đỏ chạm **chân IC**, không chạm pad, để phát hiện mối hàn hở:

| Điểm | Phải thấy | Nếu sai |
|---|---|---|
| U1 chân 9 (44.6, 123.8) | 6.7–6.9 kΩ (R184). **Hở là có thể xin 28 V** | hàn lại U1 chân 9 và R184 |
| U1 chân 2 (38.6, 123.8), 3 (38.6, 122.8) | dưới 1 Ω | CH224A có thể xin áp khác 9 V. Ở 20 V, D1 (loại 15 V) sẽ dẫn và cháy |
| R161 chân 2 (67.2, 99.7) | 8.0–8.4 kΩ | bộ sạc chọn sai số cell |

## 3. Cấp nguồn bằng USB-C, chưa có pin

Tháo J3 (NTC) và cả hai pin. Cắm củ sạc PD vào J1. Không cắm J3 khi chưa có pin: có NTC mà không có pin thì bộ sạc cứ cố sạc, VSYS có thể vọt áp và ngắt liên tục.

| Đo | Điểm | Đúng |
|---|---|---|
| VBUS_USB | C1 (52.8, 129.4) | khoảng 9 V |
| VBUS_IN | C3 (67.5, 114.5) | thấp hơn VBUS_USB vài mV |
| REGN | C7 (65.3, 110.3) | khoảng 5 V |
| TS | J3 chân 1 (77.1, 93.0), J3 để trống | bằng REGN. Khoảng 3.8 V là R5 còn hàn: gỡ ra, nếu không bộ sạc vẫn sạc khi pin đóng băng |
| VSYS | C8 (71.5, 103.1) | khoảng 7.2 V (7.1–7.5) |
| 3V3_AON | J13 chân 1 (52.0, 90.3) | 3.2–3.4 V |
| 5V_BUCK | C26 (73.0, 76.3) | khoảng 0 V, vì PWR_EN đang thấp |
| D2 | mép dưới board | nhấp nháy 1 lần/giây: bộ sạc báo thiếu NTC, ở bước này là **đúng** |

- **VSYS khoảng 9 V hoặc 12 V: bộ sạc đang ở chế độ 3 hoặc 4 cell (R161 sai hoặc hở). Tuyệt đối không cắm pin**, vì nó sẽ sạc tới 12.6 hoặc 16.8 V.
- **VBUS_USB trên 10 V: rút ngay**, kiểm mối hàn U1 chân 2, 3, 9 và R184 (6.8 kΩ).
- VBUS chỉ 5 V: củ sạc không có 9 V, hoặc kiểm lại U1, C2, R1.
- VSYS bằng 0: kiểm R161, L1, C6, C163 và mối hàn U2.
- U2 nóng nhanh khi chưa có tải: rút ngay.

Rút USB-C.

## 4. Cấp nguồn bằng nguồn lab thay pin

Hàn F1. **Rút USB-C.** Đặt nguồn lab 7.4 V, giới hạn **0.2 A**, nối vào pad B+ (66.0, 124.4) và B− (83.7, 127.1). Mắc thêm hai điện trở 1 kΩ: B+ tới BM và BM tới B−, vì U23 cần thấy hai pin. Que đo vẫn đặt ở GND, không đặt ở B−.

| Đo | Điểm | Đúng |
|---|---|---|
| Dòng vào | trên nguồn lab | khoảng 4 mA sau khi tụ nạp xong (dòng qua hai điện trở 1 kΩ); trên 20 mA (*) là có lỗi |
| VBAT | test point VBAT (76.9, 111.8) | 7.4 V, chênh với B+ vài mV |
| CELL_N với GND | B− (83.7, 127.1) | vài mV: Q6/Q7 đang dẫn |
| BM so với B− | (74.9, 127.6) và (83.7, 127.1) | 3.6–3.8 V. Gần 0 hoặc gần 7.4 V là D13 hoặc D14 sai chiều, **không cắm pin thật** |
| BQ_BAT | C10 (70.3, 98.2) | 7.4 V, chênh với VBAT vài mV |
| VSYS | C8 (71.5, 103.1) | khoảng 7.4 V |

**Board phải tự lên trong khoảng 1 giây, không cần cắm USB-C.** U2 lấy nguồn từ phía pin qua R162 rồi tự mở Q5. Datasheet không viết thẳng trường hợp này, nên đây là chỗ cần để ý.

- Nguồn lab tụt dưới 1 V và đứng ở 0.2 A: chập, tắt ngay. Đấu ngược cực thì VBAT gần 0 V và gần như không có dòng, vì Q8 không mở.
- CELL_N chênh GND hơn 0.3 V: U23 đang cắt. Cắm USB-C không được khi nguồn lab còn nối, nên tắt nguồn lab, kiểm R180–R182, U23, rồi bật lại.
- Làm xong thì **tháo nguồn 7.4 V và hai điện trở 1 kΩ**, rồi chạy phần "Thử mạch bảo vệ" (xong thì lắp lại như đầu bước 4) trong [battery.md](battery.md).
- VBAT = 7.4 V mà BQ_BAT = 0: đo R162 chân 2 (66.5, 97.0), phải bằng VBAT. Đúng thì kiểm mối hàn U2 (chân 18, 24), Q5, C167. Đừng cắm USB-C để thử khi nguồn lab còn nối.
- BQ_BAT thấp hơn VBAT nhiều: Q5 chưa mở hẳn. Rửa lại quanh Q5, C167, U2. Đừng đo thẳng chân SDRV bằng đồng hồ thường, đồng hồ sẽ kéo sụt nó.

## 5. Bật nguồn 5 V, chưa có Pi

Vẫn dùng nguồn lab 7.4 V, tăng giới hạn lên **0.5 A**. Nối dây 1 kΩ.

| Đo | Điểm | Đúng |
|---|---|---|
| 5V_BUCK | C26 (73.0, 76.3) | 5.0–5.2 V |
| Phân áp OVLO | R18 chân 2 (66.3, 67.75) | 0.204–0.209 lần 5V_BUCK (khoảng 1.05 V). Khác thì R17 (15 kΩ 0.1 %) hoặc R18 (3.9 kΩ 0.1 %) sai, **không gắn Pi** |
| 5V_SW | C42 (75.5, 63.7) | thấp hơn 5V_BUCK 5–30 mV |
| Chân 2 và 4 của Pi | J4 hàng y 56, x 77.1 và 74.6 | 5.0–5.2 V so với GND chân 6 (72.0, 56.0) |
| Mọi chân tín hiệu của J4 | hàng y 50 và y 56 | khoảng 0 V |

Số chân ở đây là **số chân của Pi**. Trong EasyEDA số pad của J4 đảo trong từng cặp (chân 2 của Pi là pad 1): đó là đúng, vì socket hàn ở mặt dưới.

**5V_BUCK phải nằm trong 5.00–5.25 V. Trên 5.25 V thì tắt ngay**, rửa cặn hàn, kiểm R13 (150 kΩ) và R14 (20 kΩ).

**5V_BUCK đúng mà 5V_SW bằng 0 hoặc nhấp nháy:** eFuse U7 đang ngắt rồi tự thử lại, hoặc OVLO đang ngắt (đo R18 chân 2). Gỡ dây 1 kΩ, tìm nguyên nhân rồi mới cắm lại. Đừng để nó thử lại liên tục.

### 5a. Thử mạch chống quá áp

Đây là thứ duy nhất che Pi khi khối buck hỏng. Làm khi chưa có Pi và **chưa hàn U8 hay tải nào khác** trên 5V_SW.

1. Gỡ dây 1 kΩ, xả 5V_SW bằng 100 Ω tới dưới 0.5 V, rồi **tắt nguồn lab** (không tải thì tụ giữ điện vài phút, đo sẽ tưởng U7 không cắt). Hàn tạm 75 kΩ chồng lên R14. Đặt nguồn lab 7.8 V, 0.5 A, rồi cắm dây 1 kΩ.
2. 5V_BUCK phải khoảng 6.3 V (6.1–6.5). 5V_SW phải **dưới 1 V**. Nếu 5V_SW lên gần 6 V: kiểm R17, R18, U7. Không được gắn Pi.
3. Gỡ dây 1 kΩ, xả 5V_SW, **tắt nguồn lab**, **gỡ điện trở 75 kΩ**, đặt lại 7.4 V, đo lại 5V_BUCK 5.0–5.2 V.

### 5b. Thử tải

1. Giới hạn nguồn lab 1.5 A, tải 1 A vào 5V_SW trong 5 phút. 5V_SW tụt không quá 60 mV so với lúc không tải và phải trên 4.85 V. Sờ nhanh U6, L2, U7: ấm là bình thường, nóng không chạm lâu được là có lỗi.
2. **Khi còn tải**, gỡ dây 1 kΩ: 5V_SW phải về 0 sau khoảng 0.5–1 giây.
3. Giới hạn nguồn lab 3 A, tải 3 A trong 5 phút. Đo ở chân 2 và 6 của J4: trên 4.80 V.
4. **Tải nhảy bậc (cần máy hiện sóng):** cho tải nhảy 0.5 → 3 A rồi 3 → 0.5 A, đo 5V_BUCK ở C26 (73.0, 76.3), đầu đo nối mass thật ngắn. Điện áp phải ở trong 4.85–5.35 V và tắt dao động sau không quá 2–3 gợn. Lý do: bốn tụ ngõ ra ở 5 V chỉ còn khoảng 40 µF thật, sát mức 44 µF mà hãng khuyên (hãng không nói rõ là trị ghi hay trị thật). Dao động kéo dài thì báo lại, chưa gắn Pi.

**Khi không có tải, tắt 5 V xong tụ vẫn giữ điện từ nhiều giây tới vài phút.** Đó không phải lỗi. Trước khi cắm hay hàn thứ gì vào 5V_SW, nối 100 Ω từ 5V_SW xuống GND vài giây rồi đo lại.

## 6. RP2040

**Trước khi hàn U16**: tắt nguồn, hàn R84, R85, R86, R92, R93, C103, R140, C140, D11 (đều cách U16 trên 5 mm). Cấp lại 7.4 V và 5 V, đo test point INT, SDA, SCL, FLT và C140 chân 2 (77.2, 88.2): 3.2–3.4 V; R92 chân 1 (59.5, 102.4): 2.4–2.5 V. Bằng 0 V là thiếu điện trở kéo lên hoặc chập GND. Cao hơn 3.4 V là cầu thiếc ở U2 (chân 21/22 cách nhau 0.2 mm, một bên là pin 8.4 V) hoặc U7 (chân 4/5, một bên là 5 V): sửa xong mới hàn U16, vì RP2040 chỉ chịu 3.3 V.

Gỡ dây 1 kΩ, xả 5V_SW, **tắt nguồn lab và đo 3V3_AON dưới 0.5 V**. Hàn U16, U17, Y2 và phần còn lại của trang 07, 09.

**Đo khi chưa cấp nguồn.** Ba cặp chân cạnh nhau của U16 mang 3.3 V và 1.1 V (22/23, 44/45, 49/50). Cầu thiếc ở đó làm hỏng U16 ngay khi có điện.

| Giữa | Điểm đo | Phải thấy |
|---|---|---|
| 1V1 và 3V3_AON | C132 (52.7, 114.7) và C130 (55.1, 112.9) | trên 10 Ω (*) |
| 1V1 và GND | C132 (52.7, 114.7) | không chập |
| PWR_EN và 3V3_AON | (69.6, 92.4) và J13 chân 1 | không gần 0 Ω; gần 0 là cầu thiếc chân 32/33, 5 V sẽ tự bật |

Cấp nguồn lab 7.4 V, giới hạn 0.3 A.

| Đo | Điểm | Đúng |
|---|---|---|
| Dòng vào | trên nguồn lab | khoảng 10–25 mA; trên 60 mA (*) thì ngắt nguồn |
| 1V1 | C132 (52.7, 114.7) | khoảng 1.1 V |
| RUN | R83 chân 1 (52.6, 94.6) | 3.3 V |
| PWR_EN | (69.6, 92.4) | 0 V khi chưa có firmware |
| Nút nguồn (SW1) | C140 (77.2, 88.2) | 2.7–3.0 V khi U16 còn trắng, 3.3 V khi firmware đã tắt điện trở kéo; nhấn: dưới 0.4 V |
| VOL+ (SW2) / VOL− (SW3) | C141 (79.7, 71.7) / C142 (79.7, 75.7) | 2.7–3.0 V khi U16 còn trắng, 3.3 V khi firmware đã tắt điện trở kéo; nhấn: 0 V |

**Nạp firmware qua SWD** ở J13 (3V3, SWCLK, SWDIO, GND). **Không cấp 3.3 V từ mạch nạp**, chỉ nối SWCLK, SWDIO và GND.
J13 nằm ngay dưới bàn phím và có chân mang 3.3 V: cắt chân sát mặt trước (≤ 1 mm) và dán Kapton trước khi gắn bàn phím. Ở mặt sau, header cao 8.6 mm, cao hơn tấm ngăn pin (6 mm): **tháo ra hoặc cắt còn 5 mm trước khi đặt pin**.

**Nạp qua USB** chỉ làm được sau bước 7, vì USB của RP2040 đi qua hub:

1. Nối dây 1 kΩ và **để nguyên trong lúc nạp**. Khi vào BOOTSEL, RP2040 thả PWR_EN và 5 V tắt sau khoảng 0.15 giây.
2. U16 còn trắng thì tự vào BOOTSEL. Nếu đã có firmware: giữ SW4, chạm R83 chân 1 (52.6, 94.6) với C123 chân 1 (52.6, 96.2) rồi thả. Đừng chạm R83 chân 2, đó là 3.3 V.
3. Khi máy đã lắp xong, đừng cho Pi tự đưa RP2040 vào BOOTSEL khi không có dây 1 kΩ: Pi sẽ mất điện đột ngột.

Cách nạp từng bước, có ảnh: [flashing.md](flashing.md). Các quy tắc an toàn bắt buộc khi tự viết firmware: [firmware-notes.md](firmware-notes.md).

## 7. Hub, âm thanh, bàn phím, đèn nền

**Tắt nguồn lab**, xả 5V_SW dưới 0.5 V. Hàn U8 và trang 05, 06, 07B, 08, kể cả J7–J12, nhưng **chưa cắm gì** vào J7–J12.

### 7a. Đo khi chưa cấp nguồn

| Điểm | Phải thấy |
|---|---|
| 3V3_KBD C40 (52.7, 15.1), 2V8_TP C113 (46.8, 7.3) | không chập GND |
| 1V8_TP C111 (43.5, 7.3) | khoảng 30 kΩ hoặc thấp hơn, không phải hở (trở xả R175 30.1 kΩ). Gần 0 Ω là chập |
| R100 chân 2 (55.4, 8.6) và R101 chân 2 (52.0, 5.1) với 3V3_KBD | không thông. Thông là chập chân J10: R100 chịu khoảng 1 W và cháy |
| 5V_AUD C73 (16.7, 107.9), CM_DREG33 C76 (23.1, 110.7), 5V_AMP C89 (34.6, 117.2), J12 chân 1 và 2 (32.3 và 31.3, 127.7) | không chập GND |
| J11 tip (2.8, 124.6) và ring (10.2, 132.0) | khoảng 1 kΩ tới GND |
| LED_A C54 (33.0, 84.5) với LED_K R60 (28.2, 71.2) | trên 10 kΩ. Chập là chân 40–39 của J7: vừa bật 5 V thì R60 cháy, dù đèn nền đang tắt |
| LED_K với GND | 5.0–5.5 Ω. Gần 0 là chập chân 38–37 của J7: đèn nền của màn sẽ cháy |
| LED_A với GND | trên 10 kΩ |

### 7b. Bật 5 V

Tăng giới hạn nguồn lab lên **1 A**: mức 0.3 A của bước 6 không đủ cho phép thử J9 và loa. Nối dây 1 kΩ (chỉ có tác dụng khi U16 còn trắng hoặc firmware không kéo PWR_EN xuống).

| Đo | Điểm | Đúng |
|---|---|---|
| 3V3_KBD | C40 (52.7, 15.1) | 3.3 V |
| 1V8_TP | C111 (43.5, 7.3) | 1.75–1.85 V. **Trên 1.9 V thì không cắm bàn phím** |
| 2V8_TP | C113 (46.8, 7.3) | 2.7–2.9 V |
| 3V3_LCD | C56 (26.4, 67.9) | 3.3 V |
| 3V3_HUB | C63 (14.6, 64.7) | 3.3 V |
| J9_5V | C174 (3.7, 81.1) | khoảng 5 V |
| 5V_AMP | D9 phía catốt (40.9, 119.0) | 4.6–5.0 V khi jack trống; cắm tai nghe có thể lên 5.1 V, phải dưới 5.25 V |
| CM_DREG33 / CM_AREG36 | C76 (23.1, 110.7) / C78 (13.4, 120.0) | khoảng 3.3 V / 3.6 V |
| CM_DREG18 / CM_VREF | C75 (19.5, 110.7) / C80 (25.8, 123.9) | khoảng 1.8 V / 1.75 V |
| AMP_CTRL | R76 chân 1 (39.2, 111.2) | trên 3 V khi jack trống, dưới 0.1 V khi cắm |
| LED_A / LED_K, đèn nền tắt | C54 (33.0, 84.5) / R60 (28.2, 71.2) | 4.6–5.1 V / 0 V |

### 7c. USB và âm thanh

- **Dây J8:** chân 1 VBUS (đỏ), 2 D− (trắng), 3 D+ (xanh lá), 4 GND (đen); chân 1 ở (5.2, 60.8), miệng cắm hướng ra mép trái. Đo thông mạch trước khi cắm vào Pi hay máy tính. **Bắt buộc bỏ dây VBUS**: board không dùng nó; J8 và J9 cùng loại đầu cắm nên cắm nhầm sang J9 là nối hai nguồn 5 V với nhau, còn bấm ngược đầu thì chập 5 V của Pi. Dây dài tối đa 150 mm.
- **Lưới che của dây J8 và J9:** hàn lưới (hoặc sợi drain) vào tai hàn sát chân 4 của chính ổ đó: J8 ở (1.4, 56.5), J9 ở (1.4, 73.2). Đoạn lưới xoắn để càng ngắn càng tốt, dưới 5 mm. Cố định dây để tai hàn không chịu lực kéo. **Không hàn lưới vào J16 hay J17**: tai và chân âm ở đó không phải GND.
- Nối J8 vào máy tính: phải thấy một USB hub và một thiết bị âm thanh. Cắm tai nghe thì loa phải tắt sau khoảng 0.1–0.3 giây.
- **Thử J9** (chưa có Pi): tải 0.5 A giữa chân 1 (5.2, 77.5) và chân 4 (5.2, 74.5), J9_5V phải trên 4.7 V (*).
- **J9 chỉ dành cho thiết bị lấy điện từ board.** Không cắm hub có nguồn riêng. Không cắm thiết bị Qwiic/STEMMA dù đầu cắm vừa: chân 1 ở đây là 5 V.
- **Bảo vệ tai:** ở mức tối đa, tai nghe có thể vượt 110 dB. Đặt âm lượng khoảng 10 %, phát thử khi **chưa đeo**, rồi mới tăng dần. Không đeo tai nghe lúc bật hoặc tắt nguồn cho tới khi đã nghe thử tiếng "bụp".
- **Loa** 8 Ω, nên chọn loại 1.5–2 W (công suất tối đa khoảng 1.15 W). Không nối chân nào của J12 xuống GND, kể cả kẹp mass máy hiện sóng: cả hai chân đều là ngõ ra.

### 7d. Đèn nền, rồi mới tới màn hình

1. **Thử bằng tải giả:** nối 330 Ω 1 W giữa LED_A và LED_K, rồi nối 3V3_AON qua 1 kΩ tới BL_PWM (R54 chân 2, 64.4, 58.2). Đúng: LED_K 0.19–0.22 V, LED_A 12–15 V.
2. **Nguồn màn hình:** đo LCD_CE ở R189 chân 2 (24.0, 64.9): 1.2–1.3 V. Có máy hiện sóng thì đo điểm 3VL lúc bật 5V_SW: phải lên từ 0.3 tới 3.0 V trong dưới 1 ms, một nhát, không rung.
3. Không bật đèn nền khi thiếu cả màn lẫn tải giả: LED_A sẽ lên tới 39 V. Đừng chạm vào.
4. **Cắm cáp màn:** tắt 5 V, gỡ tải giả và mọi dây 1 kΩ, xả C54 qua 1 kΩ, đo LED_A và 3V3_LCD đều dưới 0.5 V. Mở khóa J7, luồn cáp từ khe, chân 1 của cáp ở phía x 32.4 (bên trái khi nhìn từ mặt trước), đẩy hết cỡ rồi mới gập khóa. Không gập khóa khi chưa có cáp.
5. Cắm xong đo lại ba dòng LED_A / LED_K ở bảng 7a. Không cắm hay rút cáp khi còn điện.

### 7e. Bàn phím

Cắm J10 khi **tắt nguồn**, đo 3V3_KBD dưới 0.5 V. Đầu nối không có khóa chống ngược: kiểm chiều trước khi ấn (chân 1 của J10 ở (16.6, 79.6), có chấm silk). Cắm ngược thì 3.3 V vào chân 1.8 V của trackpad. Lần đầu bật đèn nền phím: duty không quá 10 %.

## 8. Cắm pin thật

1. Tháo nguồn lab và hai điện trở 1 kΩ, **rút USB-C**. Đo từng pin: 3.0–4.2 V, đúng cực, lệch nhau dưới 0.1 V.
2. Cắm J3 (NTC) trước, rồi J16. Đo BM so với B−: phải **dương** 3.0–4.2 V. Âm là pin ngược, rút ngay.
3. Cắm J17. Đo B+ so với BM: phải dương 3.0–4.2 V. Đo lại VSYS và 3V3_AON như bước 4. Board tự lên, không cần USB-C.
4. Cắm USB-C. D2 sáng liên tục là đang sạc; tắt là đầy; nhấp nháy là ngừng sạc: pin trên khoảng 43 °C, dưới 0 °C, hoặc lỗi NTC. Đo J3 chân 1 khi pin 20–30 °C: 0.45–0.55 lần REGN; 0.6–0.7 lần là R4 vẫn 5.23 kΩ, rút USB-C và thay.
5. Sau lần sạc đầy đầu tiên, đo từng pin: lệch nhau dưới 0.1 V, mỗi pin không quá 4.25 V, tổng không quá 8.46 V. Chưa có firmware thì bộ sạc dùng mức 8.40 V (sai số −0.25/+0.65 %), nên 4.19–4.23 V mỗi pin là bình thường. Pin nào trên 4.25 V: rút USB-C, không sạc tiếp cho tới khi firmware đặt 8.26 V. Chưa có firmware mà pin trên khoảng 31 °C thì bộ sạc dừng ở khoảng 8.0 V (4.0 V mỗi pin): không phải lỗi.
6. Theo dõi 30 phút đầu: pin không được phồng hoặc nóng quá 45 °C (*).

Khi chưa có firmware, đầu vào bị giới hạn khoảng 0.9 A nên dòng sạc khoảng 1 A. **Pin cho phép sạc dưới 1 A thì chưa được cắm sạc** trước khi firmware đặt lại dòng.

**J16 và J17 chỉ chịu 2 A**, đủ cho 5 V / 2.1 A khi pin gần cạn. Tải nặng hơn: bỏ trống hai ổ, hàn dây 20 AWG có đầu rời vào B+, BM, B−, cố định dây chống giật, đo cực trước khi cắm lần đầu.

**Dây pin:** mỗi pin dài tối đa 150 mm, hai sợi + và − **xoắn hoặc bó sát nhau suốt chiều dài**, và cắm từng pin một. Hai sợi tách rời nhau thì lúc cắm điện áp có thể vọt tới 11–13 V (tính), quá mức 12 V của U24.

**Cắm ngược pin:** ngược cả hai thì Q8 không mở, board không lên. Nhưng trong **mọi** trường hợp ngược (một hoặc cả hai), pin vẫn xả 0.2–0.8 A qua F2: **rút pin ngay**. Nếu đang có USB-C, rút USB-C trước.

**Không để pin cắm khi RP2040 chưa có firmware:** chip trống tốn 10–19 mA, cạn pin sau vài ngày.

**Kiểm cầu chì F3** (khi pin đã rút, sau khoảng 50 lần cắm hoặc khi nghi ngờ): đo F3 chân 2 (63.7, 135.55) với chân 1 (65.2, 135.55), phải dưới 0.5 Ω. Đứt thì có hai khả năng: C189 chập (đo C189 trước khi thay), hoặc mỏi do cắm nhiều lần. Board vẫn chạy khi F3 đứt nhưng không còn dập vọt áp lúc cắm pin.

**Nếu cắm pin mà board không lên:**

| Đo | Nghĩa là | Làm gì |
|---|---|---|
| B+ so với B− thấp hoặc bằng 0 | Mạch bảo vệ trong một pin đã ngắt | Rút pin, đo chập B+ với BM và BM với B−. Không chập thì sạc riêng pin đó bằng bộ sạc 1S |
| B+ có áp, B− chênh GND nhiều vôn | U23 trên board đang cắt | Rút tải, cắm USB-C một lần, hoặc rút rồi cắm lại hai pin |
| B+ có áp, VBAT = 0 V | F1 đứt, hoặc hai pin cắm ngược nên Q8 đóng | Đo cực trước, rồi tìm chập trước khi thay F1 |
| VBAT có áp, BQ_BAT = 0 V | Q5 đóng | Chưa có firmware: lỗi hàn, làm như bước 4. Đã có firmware: nhấn giữ nút nguồn hơn 1 giây, hoặc cắm USB-C. Vừa quá dòng pin thì chờ 40 giây trước |

## 9. Cách điện và lắp cơ khí

1. **Dán màng PET hoặc Kapton (≥ 0.1 mm, phẳng, không chồng mép) lên mặt trước**, từ dưới màn tới hết bàn phím, gồm cả dải y 80–89. Khoét ô mask hở (x 38.5–50, y 78.4–79.6): **dán băng dẫn điện từ lớp che cáp màn xuống ô này, bắt buộc** để đạt EMC, xem [emc.md](emc.md). Khoét cả khe cáp màn, khe cáp bàn phím, hai ô khoét bàn phím, lỗ chốt và lỗ vít. Ô mask hở thứ hai (x 34–49, y 70.6–74.6) thì để màng phủ kín, trừ khi dùng xốp dẫn điện. Ngay dưới lớp sơn là VBAT, VSYS, VBUS, 5 V, 3V3_AON và LED_A (13 V, tới 39 V khi hở màn). Lớp sơn không phải lớp cách điện.
2. Giữa pin và mặt sau board: tấm cách điện cứng, cách linh kiện ≥ 6 mm.
3. Bốn trụ M2.5 **bằng kim loại, dài 15.5 mm** (trụ 15 mm + long đen 0.5 mm đặt ở **phía Pi**). Đo cổng USB thật trước khi mua: trụ phải bằng chiều cao khối USB, sai không quá 0.2 mm. Trụ thấp hơn thì siết vít làm cong board; cao hơn thì chỉ là board hở khỏi USB (trụ nối mass hai board, giảm phát xạ của xung PCLK khoảng 7 dB; đo trước xem vòng lỗ vít của Pi có thông với GND không; bôi keo khóa ren), lục giác ≤ 4.5 mm; đầu vít ≤ Ø4.5 mm, **cao ≤ 0.8 mm** (nằm dưới màn), không dùng long đen. Ở cả tám lỗ vít, mọi phần kim loại chạm board (trụ, đầu vít, gờ vỏ) không quá **5.5 mm đo qua góc**: đồng có điện gần nhất cách tâm lỗ 3.03 mm. Hai lỗ chốt bàn phím (10, 91.5) và lỗ đối diện: **chỉ chốt nhựa**, không bắt vít. Bắt vít và cắm cáp bàn phím **trước khi gắn màn**.
4. **HAT cắm thẳng vào Pi, PCB nằm sát nóc hai khối USB.** Không có header trung gian. J4 phải là header cái 2×20 **SMD** cùng kiểu chân với C22436166 nhưng **thân cao 11 đến 12.9 mm, đẹp nhất 12.5 mm**, chịu ít nhất 3 A mỗi chân. Con C22436166 thân 8.9 mm chỉ cho chân Pi ăn vào 1.9 mm: không dùng. Mặt sau board phía trên USB chỉ có đồng GND, vỏ USB chạm vào không sao; hai ô đồng hở (x 0.6–15.6, y 22.5–36.5 và 40.0–55.0) nằm trên nóc hai khối USB là cố ý, để nối mass. Đo trước xem vỏ USB của Pi có thông với GND của Pi không, rồi **dán một miếng băng dẫn điện mỏng, nén được (khoảng 0.1 mm) lên nóc mỗi khối USB** trước khi ép board xuống. Thử bằng dải giấy mỏng kẹp trong khe: rút nặng tay là đạt. Không để thiếc đọng trên hai ô này. Cắt sát và giũa phẳng mọi mối hàn gần vùng này.
5. **Chưa có Pi**, bật 5 V, đo ở pad J4 so với chân 6 (72.0, 56.0): chân 2 và 4 (77.1 và 74.6, hàng y 56) là 5.0–5.2 V; chân 1, 3 và 17 (77.1, 74.6 và 56.8, hàng y 50) là 0 V.
6. **Vỏ của bản để bán:** nhựa chống cháy UL 94 V-1 trở lên (V-0 tốt hơn), có chứng chỉ vật liệu; nhựa in 3D thường không đạt. Khe gió rộng tối đa khoảng 1 mm (hỏi phòng thử nghiệm). Kim loại nối mass phải cách mép phải board ít nhất 1 mm ở y 95–97: đồng ở đó là CELL_N, không phải GND, chạm vào là vô hiệu mạch bảo vệ pin.

**Board để bán:** sau khi thử xong, phủ keo chống ẩm (conformal coating) lên Q5, C167 và chân 24 của U2. Mạch mở Q5 chỉ có khoảng 100 nA nên hơi ẩm hoặc cặn hàn có thể làm Q5 mở nửa chừng và nóng quá mức mà không báo lỗi. Không phủ lên đầu nối, nút và test point.

## 10. Gắn Pi 5

1. Khi Pi còn **rời board** và chạy bằng củ nguồn riêng: `sudo rpi-eeprom-config --edit`, đặt `PSU_MAX_CURRENT=3000`. Pi không tự biết nguồn cấp được bao nhiêu ampe khi nhận điện qua header.
2. **Dây J5** tới pad nút nguồn J2 của Pi: J5 ở mép trên, ngay phía trên J2; J5 chân 1 (65.7, 5.2) là tín hiệu, chân 2 (66.7, 5.2) là GND. Đo trước xem pad nào của J2 thông với GND của Pi. Đấu ngược thì nút nguồn của Pi bị nhấn liên tục. J5 là đầu **ba chân** (SM03B, C160403; phích SHR-03V-S), chân 3 để trống, nên phích của nó không vào được J3 hay J12 (hai chân). Dây nên ngắn dưới 60 mm. **Không cắm dây UART debug ba chân của Pi vào J5** dù vừa ổ.
3. Tắt 5 V, xả bằng 100 Ω, **đo C42 dưới 0.5 V**. Bắt đủ bốn trụ rồi mới cắm Pi: lệch một **hàng** chân là 5 V vào chân 3.3 V, hỏng Pi.
4. Lần đầu Pi **chưa** gắn màn, chỉ gắn thẻ nhớ. Bật 5 V. Đo ở C42 lúc khởi động: thường 4.95–5.1 V, dưới 4.80 V thì tắt. Trên Pi, `vcgencmd get_throttled` phải trả về `0x0`. Tắt bằng `sudo poweroff` xong mới gỡ dây 1 kΩ.
5. Chạy ổn rồi mới gắn màn theo 7d. Chép nguyên khối `config.txt` trong [pi-setup.md](pi-setup.md): phải có `hsync-invert,vsync-invert,pixclk-invert`, và không dòng nào quá 98 ký tự vì Pi bỏ phần thừa. Đèn nền chỉ bật sau khi màn đã khởi tạo ít nhất 200 ms.
6. Chạy tải nặng 10 phút, vỏ mở, đo nhiệt U6, U7, U2 và pin. Vỏ IC trên 100 °C (*) hoặc pin trên 55 °C (*) thì dừng. Rồi lặp lại với vỏ đóng.

**Giới hạn (tổng dòng 5V_SW, tính toán, chưa đo):**

| Cách dùng | 5V_SW liên tục (tổng) | Nhiệt độ phòng |
|---|---|---|
| Vỏ có **khe thoát ở mép phải, cạnh lá tản nhiệt của cooler** (x 86, y 8–50, hở khoảng 300 mm²), khe hút ở mép trên và mép trái, khe ở y 60–90 và quạt nhỏ ít nhất 0.25 lít/giây, **đã lắp ống gió `ong_gio`** | 3 A | tới 25 °C (mặt phím tính được 48–50 °C, cell 42–43 °C; cần đo trên máy mẫu) |
| Như trên nhưng không có khe thoát cạnh lá tản nhiệt, hoặc không lắp ống gió | 2.5 A trở xuống, đo nhiệt rồi mới tăng | tới 25 °C |
| Vỏ kín, hoặc có khe mà không có quạt (chưa có số đo, coi như kín) | 1.5 A | tới 25 °C |
| Board để hở trên bàn | 4 A | tới 25 °C |

eFuse đặt 5.0 A nhưng dung sai là 4.4–5.5 A, nên trên 4.4 A nó có thể ngắt và Pi khởi động lại.

## 11. Ghi lại

Điền số đo của board đầu tiên vào đây. Đó là chuẩn để so các board sau.

| Điểm | Số đo | Ngày |
|---|---|---|
| VSYS (USB-C, không pin) | | |
| 5V_SW không tải / 1 A / 3 A | | |
| 5V_BUCK và 5V_SW khi thử quá áp (5a) | | |
| 3V3_AON | | |
| VBAT − BQ_BAT ở 1 A | | |
| Dòng ngủ từ pin khi tắt máy | | |
| Nhiệt U6 / U7 / U2 ở 3 A | | |

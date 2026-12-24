# EMC: đã làm gì, còn phải đo gì

Đây là **soát thiết kế trước khi đo**, không phải chứng nhận. Board chưa được chế tạo và chưa đo, nên chưa thể nói là "đạt". Chỉ phòng lab mới kết luận được.

## 1. Đã kiểm trên đồng thật của board

| Hạng mục | Kết quả |
|---|---|
| Xếp lớp | SIG – GND – GND – SIG, L2 và L3 chỉ có GND, không có đường tín hiệu nào cắt qua |
| Đường nhanh (DPI, USB, QSPI, thạch anh, SW) cách mép board | Không có đường nào dưới 2 mm |
| Chỗ đường nhanh mất lớp GND tham chiếu | Chỉ ở lỗ hở quanh via, mỗi chỗ dưới 1 mm |
| Lệch cặp vi sai | Tối đa 0.035 mm (luật 0.15 mm) |
| Góc 90° | Đã sửa 6 góc còn sót |
| Via GND | Hàng rào quanh mép khoảng 3.5 mm, lưới khoảng 5 mm, thêm via cho các mảng GND xa via |
| Mảng GND xa via nhất | 8.6 mm tại (71.5, 126.6) trên L1, ngay trên đồng pin trước cầu chì: ở đó cố ý không đặt via GND để không thể chập pin, và không có tín hiệu nhanh nào đi qua. Nơi khác: tối đa 6.0 mm trên L1, 5.3 mm trên L4, **đo theo đường chim bay**. Đo dọc theo đồng thì dải GND hẹp dài nhất không có via là 9.4 mm; dải cuối cùng dài 15.2 mm ở (25.8, 88.3) trên L1 đã nối vào via mass của Q2 |
| Lệch hai phía cuộn L5 | Mỗi phía tự cân: 0.001 mm |
| Dây phím và nút trên L1/L4 | Xuyên âm giữa sáu dây RP2040 tính ra tối đa 0.18 V, còn cách ngưỡng xa |

**Via GND cạnh via tín hiệu nhanh (mục tiêu 1 mm):** USB_UP và USB3 (480 Mbps) không đổi lớp nên không cần. Còn khoảng 20 via tín hiệu ở mức 1.0–2.5 mm, chủ yếu ngay trước J7, nơi các chân cách nhau 0.5 mm. Các cặp USB1, USB2, RP_USB trong nhóm này chỉ chạy 12 Mbps.

## 2. Linh kiện thêm cho EMC

| Mã | Linh kiện | Chỗ đặt | Lý do |
|---|---|---|---|
| FB4 | BLM31PG121SN1L (C85841), 120 Ω @100 MHz, 3.5 A, 20 mΩ | Nối tiếp VBUS, giữa C1 (cổng USB-C) và C3 (bộ sạc) | Tạo bộ lọc pi, chặn nhiễu bộ sạc 750 kHz đi ra cáp. Ở 1.9 A: sụt khoảng 38 mV, nóng khoảng 72 mW |
| C177, C178 | 1 nF 0603 | HP_L, HP_R, sát jack | Cùng R71/R72 (10 Ω) lọc trên khoảng 16 MHz, vì dây tai nghe là ăng-ten |
| D12 | ESD9B5.0ST5G (C111566) | PWR_KEY, sát nút nguồn | Nút duy nhất trước đây chưa có ESD hay tụ |
| D18, D19 | ESD9X12ST5G (C82327), 12 V, một chiều | CC1, CC2, sát J1 | Thay U5: chịu được CC chập VBUS 9 V |
| D16, D17 | ESD9B5.0ST5G (C111566) | USB-C D+/D−, sát J1 | thêm cho ESD |
| **L5** | DLW21SN900SQ2L (C97856), cuộn chống nhiễu chung 90 Ω @100 MHz | USB3, giữa hub U11 và U13/J9 | . Tính ra giảm 3–8 dB ở 240 MHz trên dây cắm vào J9 |
| **D23–D26** | TPD4E05U06DQAR (C138714), 4 đường mỗi con, chịu 12 kV tiếp xúc / 15 kV không khí | 14 dây ma trận phím, giữa J10 và trở 1 kΩ | . Trước đó RP2040 nhận 1.5–2.7 A khi phóng 4 kV vào phím; có diode thì còn dưới 0.1 A (tính) |
| **D27** | ESD9B5.0ST5G (C111566) | TP_RST_1V8, trước R97 | dây trackpad cuối cùng chưa có diode |
| **D28** | ESD9B5.0ST5G (C111566) | PI_PWR_BTN, giữa J5 và đường đi vào board | . Dây này đi thẳng tới pad nút nguồn của Pi, trước đó không có diode hay tụ nào |
| **Tai hàn J8, J9** | chân 5 và 6 nối GND | hai bên ổ USB | Có chỗ hàn lưới che của dây (dưới 5 mm) |
| D20, D21, D22 | ESD9B5.0ST5G (C111566) | TP_SDA_1V8, TP_SCL_1V8, TP_MOTION_1V8, trước U20 và U21 | |

Net phía cổng USB-C đổi tên thành `VBUS_USB` (J1, D1, C1, R1, R2, FB4). `VBUS_IN` giờ chỉ còn phía bộ sạc.

## 3. Núm chỉnh khi đo, không phải làm lại board

- **DPI:** 22 trở nối tiếp đã là 100 Ω. Giữ RP1 ở mức 4 mA (mặc định). Làm lần lượt:
  1. Dán băng đồng dẫn điện từ lớp che cáp màn xuống ô mass mở sẵn ở mặt trước (x 38.5–50, y 78.4–79.6). **Đây là bước lắp bắt buộc**, xem mục 3b.
  2. Hai ô mass mở sẵn ở mặt sau phủ hết nóc hai khối USB của Pi: (x 0.6–15.6, y 22.5–36.5) và (x 0.6–15.6, y 40.0–55.0). Khi lắp, **dán một miếng băng dẫn điện mỏng, nén được (khoảng 0.1 mm) lên nóc mỗi khối USB**. Không có băng thì đồng và vỏ USB có thể chỉ gần chạm nhau, thành một tụ điện và phát xạ tăng 3–4 dB thay vì giảm. Cách thử: kẹp một dải giấy mỏng vào khe, rút ra thấy nặng tay là đã ép. Đo thông mạch không nói lên gì khi J4 đã cắm.
  2b. Ô mass thứ hai ở mặt trước (x 34–49, y 70.6–74.6), nằm dưới màn: chỗ đặt miếng xốp dẫn điện nối thẳng ra lưng màn, **chỉ dùng nếu đo thấy lưng màn là kim loại và thông với GND của màn**. Tính ra tốt hơn băng ở ô thứ nhất. Không dùng thì để nguyên dưới màng cách điện.
  3. Riêng dây **data** (R31–R51) có thể lên 150 Ω, giảm thêm khoảng 2.4 dB.
  4. **Không** tăng R30 (PCLK) quá 100 Ω và không hạ RP1 xuống 2 mA: với tải 40 pF, sườn PCLK vượt giới hạn 15 ns của ST7701S. C57 cũng để trống vì lý do này.
- **Buck 5 V:** R10 (nối tiếp chân BST, đang 0 Ω) tăng lên vài Ω để làm chậm sườn, đổi lại U6 nóng hơn.
- **Loa:** FB2/FB3 và C92/C93 đã có sẵn.

## 3b. Năm chỗ rủi ro nhất khi đo (tính, chưa đo)

Dấu + là vượt giới hạn Class B. Sai số tuyệt đối có thể tới 10 dB; so sánh giữa các phương án thì tin được hơn.

| # | Đường phát | Dự trữ tính được | Việc phải làm |
|---|---|---|---|
| 1 | Dòng hồi của xung PCLK trong cáp dẹt màn hình, 284 MHz | không dán băng: **+10 dB**; có băng ở ô mask mặt trước: −1.5 đến −6 dB | **Bắt buộc dán băng** (mục 3, bước 1). Chưa đủ thì dùng bước 2b |
| 2 | Dây cắm ở J9, 480 Mbps, 240 MHz | khoảng −5 dB khi chưa có L5; L5 giảm thêm 3–8 dB | dây có lưới che, ngắn dưới 150 mm |
| 3 | Dây USB-C, nhiễu dẫn 750 kHz | **chưa kết luận được.** Con số −5.1 dB trước đây sai: nó dùng 5.5 µF, trong khi tụ 10 µF ở 9 V chỉ còn khoảng 2.5 µF. Tính lại: khoảng 1 mV tại cổng USB-C. Giới hạn luật thì áp ở phía điện lưới của củ sạc, nên kết quả tùy củ sạc. C4, C5 đã tăng lên 22 µF | đo với củ sạc thật. Cần giảm thêm thì C1, C3 cũng thay được bằng C86816, cùng pad |
| 4 | Chênh áp mass giữa HAT và Pi, 184 MHz | bốn trụ kim loại bắt chặt: −11.5 dB; trụ không dẫn điện: −6.3 dB | trụ kim loại, băng ở nóc hai khối USB |
| 5 | Dây J8 nối về Pi | khoảng −13 dB | dây ngắn, có lưới che |

**Tĩnh điện:** mọi đường tín hiệu ra bàn phím giờ đều có diode. Khi bắn thử, nhắm thêm vào dải giữa màn và bàn phím (mặt trước, y 82–89): ở đó có dây PI_PWR_BTN và cặp USB1 ngay dưới lớp sơn, nên vỏ phải có gờ hoặc băng cách điện che kín dải này. Bắn cả vào vỏ cổng USB của Pi, vì vỏ đó giờ nối mass với board; tính ra không hại, vì có ba lớp GND chắn, nhưng chưa ai đo. Luôn xem Pi có mất 5 V không.

Bộ cân bằng U24 (chạy khi hai pin lệch hơn 100 mV) và bộ sạc (750 kHz, xem dòng 3 của bảng trên) cũng cần đo: pre-scan phải có một lượt với hai pin lệch trên 100 mV.

## 4. Chưa thêm, và vì sao

- **Cuộn chống nhiễu chung ở J8:** dây này chỉ nối trong máy về Pi và còn dự trữ khoảng 13 dB, nên chưa thêm. J9 đã có L5.
- **Snubber ở các chân SW:** vòng dòng nóng đã ngắn. Quyết định sau khi đo sóng ở chân SW.

## 5. Phải làm để bán được

1. Đo thử (pre-scan) một mẫu hoàn chỉnh: board, Pi 5, màn hình, bàn phím, pin, vỏ, cáp thật.
2. Đo phát xạ bức xạ và dẫn (EN 55032 / FCC Part 15B, Class B), rồi miễn nhiễm (EN 55035, gồm ESD IEC 61000-4-2).
3. Pi 5 có Wi-Fi/Bluetooth, nên cần hỏi lab về yêu cầu vô tuyến (RED ở EU, FCC) khi đặt trong vỏ mới.
4. Pin: chứng nhận riêng của từng pin 1S (thường là IEC 62133-2 và UN 38.3).
5. Quy định tại thị trường bán, ví dụ hợp quy ở Việt Nam: hỏi lab hoặc cơ quan chứng nhận.
6. **Phơi nhiễm vô tuyến:** chứng nhận FCC của Pi 5 dành cho máy đặt cách người từ 20 cm; máy này cầm tay nên phải hỏi lab về SAR và thay đổi cấp phép (Mỹ), đánh giá RED (EU).
7. **Nhiệt bề mặt:** mô phỏng cho bàn phím 49–52 °C ở 3 A, phòng 25 °C, trong khi giới hạn chạm lâu khoảng 48 °C. Đo trên máy mẫu; nếu đúng thì hạ định mức xuống dưới 3 A.
8. **Âm lượng tai nghe (EU, nếu bán như máy nghe nhạc):** hệ điều hành phải khởi động ở −13 dB, hỏi trước khi cho to hơn, nhắc lại sau mỗi 20 giờ nghe, kèm câu cảnh báo trong hướng dẫn.
9. **USB-C:** lúc cắm, tụ C1, C3, C4, C5 hút khoảng 250 µC (tính), quá mức 10 µF (50 µC ở 5 V) của chuẩn USB. Dùng bình thường được, nhưng không qua bài thử chính thức của USB-IF.
10. **Giấy tờ và tem:** hồ sơ CE (EMC, RED với EN 18031, RoHS), REACH, tem WEEE, tên và địa chỉ nhà sản xuất, số lô (GPSR); Mỹ: SDoC, "Contains FCC ID" của Pi 5 (đọc trên module). Từ 18/02/2027 EU đòi pin người dùng tự tháo được, không cần hàn: bản bán nên dùng đầu cắm, không hàn dây vào B+/BM/B−. Chưa có giấy thì không in dấu CE, FCC, UL lên board.

Các mục 6–10 lấy một phần từ trích đoạn công khai của tiêu chuẩn: xác nhận lại với lab.

Vỏ quyết định nhiều: vỏ nhựa không che chắn gì, và cáp FPC màn hình là nguồn bức xạ đáng nghi nhất.

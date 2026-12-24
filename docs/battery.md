# Pin: hai cell LiPo 1S rời

Board chưa được chế tạo, nên mọi con số dưới đây lấy từ datasheet hoặc tính trên đồng thật, chưa đo.

## Cách dùng
- Cắm **hai pin 1S 3.7 V cùng loại, cùng dung lượng, cùng tuổi**, mỗi pin có mạch bảo vệ riêng **cắt trong khoảng 6–10 A** (tụ C189 nằm trước mọi tầng cắt của board, sau cầu chì F3; vị trí C184 để trống, không hàn), **cho phép sạc 2 A** (thường là từ 2000 mAh). Nếu firmware treo, bộ sạc tự về mức 2 A.
- J17 = pin 1, J16 = pin 2. Trên cả hai ổ: **chân 1 là dương, chân 2 là âm**. Đầu PH2.0 không có chuẩn cực tính, phải đo từng pin trước khi cắm lần đầu.
- **Không cắm pin 2S (7.4 V)** vào bất kỳ ổ nào.
- Rút USB-C trước khi cắm hoặc tháo pin.
- Ổ PH2.0 chỉ chịu 2 A: đủ cho 5 V / 2.6 A khi pin đầy, 2.1 A khi pin gần cạn. Muốn tải nặng hơn thì hàn dây 20 AWG vào ba pad bên dưới và bỏ trống hai ổ.

| Pad | Net | Vị trí (x, y) mm | Nối tới |
|---|---|---|---|
| B+ | BATT_P | 66.0, 124.4 (Ø 2.6) | dương của pin 1 |
| BM | CELL_MID | 74.9, 127.6 (Ø 3.0) | âm pin 1 và dương pin 2 |
| B− | CELL_N | 83.7, 127.1 (Ø 2.6) | âm của pin 2 |

Thứ tự hàn: B−, BM, rồi B+. Hàn dây trước khi hàn hai ổ cắm. **B− không phải GND.**

Hàn dây xong, trước khi cắm pin, đo lại: **B+ với GND, BM với GND, B− với GND đều không thông.** Một sợi dây đồng lẻ cũng đủ bắc cầu; B− chạm GND thì board vẫn chạy bình thường nhưng mất hết bảo vệ. Hai dây ở BM (âm pin 1, dương pin 2) phải gặp nhau **ở pad BM trên board**, không nối với nhau ở giữa đường dây.

## Khoang pin
- Vỏ này làm cho hai cell **605080 (6 × 50 × 80 mm tính cả mạch bảo vệ, 3000 mAh)**. Khoang pin: x 9.3–60.2, y 58–138.6, từ 5.5 tới 18.7 mm sau mặt linh kiện của board.
- Cell không chạm linh kiện nào trừ J13 (phải tháo, hoặc cắt còn 4.5 mm).
- Nhiệt tính ra ở phòng 25 °C, 5 V / 3 A, có thông gió: pin khoảng 49 °C. Chưa đo thật.
- Hai cell **xếp chồng**. Không đặt cạnh nhau: cell bên phải sẽ nằm trên vùng nóng của U6/U7 và trên hai ổ cắm.
- Vách ngăn cứng, cách điện, nên dùng nhựa chống cháy V-0.
- Hai cell 6 mm dày 12 mm, khoang sâu 13.2 mm: chừa khoảng 10 % cho cell phồng khi già. Đừng dùng cell dày hơn.

## Mạch (trang 11_Battery_2S)
| Khối | Linh kiện | Việc làm |
|---|---|---|
| Bảo vệ từng pin | U23 R5460N208AA (C259714) + Q6, Q7 FS8205A (C2830320) | cắt sạc ở 4.25 V, cắt xả ở 2.40 V (tự nhả ở 3.0 V), ngắn mạch 300 µs, quá dòng khoảng 8–10 A (trường hợp xấu nhất 5–14 A) |
| Cầu chì | F1 Littelfuse 10 A nhanh (C207003) | chập nặng sau F1 |
| Chống ngược cả hai pin | Q8 AONR21357 (C431196), cổng nối về CELL_N qua R186 10 kΩ (đổi từ 100 kΩ để Q8 đóng nhanh hơn khoảng 8 lần khi đang có USB-C mà cắm ngược pin) | cắm ngược cả hai thì Q8 không mở |
| Chống ngược một pin | F2 PTC 1.1 A (C7542961), D13, D14 | pin dưới ngược: F2 hạn dòng khoảng 0.24 A. Pin trên ngược: tới 0.4–0.8 A, Q8 nóng 0.9–1.7 W. Cả hai trường hợp: **rút pin ngay** |
| Cân bằng | U24 ETA3000D2I (C7465544) + L4 1 µH | chạy khi hai pin lệch 100 mV, khoảng 0.25 A mỗi pin |
| Chống vọt áp khi cắm | F3 cầu chì 0.5 A (C151138, khoảng 0.19 Ω) + C189 22 µF | đỉnh VBAT tính ra 8.6–11 V tùy độ dài dây pin, không có mạch này là 14–16 V (U24 chịu 12 V). **Dây mỗi pin dưới 150 mm, hai sợi xoắn hoặc bó sát nhau, cắm từng pin một.** Tách rời hai sợi thì tính ra tới 11–13 V |

Đường dòng: J17 → F1 → Q8 → VBAT → Q5 → U2. Đường về: GND → Q6/Q7 → CELL_N → J16. CELL_N chỉ bằng GND khi Q6/Q7 đang dẫn.

Vì sao có Q8: bản trước dùng diode D10 và trông vào F1. Tính lại thì qua ổ PH dòng chỉ khoảng 24 A, F1 không đứt trong 100 giây, còn D10 cháy sau khoảng 0.1 giây.

## Điều cần biết
- **U24 có thể "giả" một pin bị thiếu.** Khi pin còn lại trên khoảng 3.75 V, board có thể vẫn lên dù chỉ cắm một pin. Dấu hiệu là VBAT tụt hơn 1.5 V khi Pi khởi động. Cách kiểm bằng firmware: [firmware-notes.md](firmware-notes.md).
- Mức sạc mặc định của U2 là 8.40 V, có thể làm U23 cắt. Firmware phải ghi REG01 = 0x033A (8.26 V) và ghi lại sau mỗi lần watchdog của U2 hết giờ.
- Pin sâu: sạc 0.5 A tới khi VBAT trên 7.0 V. Dưới 5.0 V cả bộ: chỉ sạc mồi 120 mA, tối đa 30 phút ([firmware-notes.md](firmware-notes.md)).
- Khi U23 đã cắt vì quá dòng, nó giữ trạng thái cắt cho tới khi cắm USB-C hoặc rút rồi cắm lại pin.
- NTC (J3) chỉ đo được một chỗ: kẹp nó lên mặt **pin nằm gần board hơn** (pin nóng hơn). Không thay bằng điện trở 10 kΩ cố định.
- Cất máy: ship mode rò khoảng 16 mAh mỗi tháng, chế độ ngủ khoảng 330 mAh mỗi tháng (tính). Dùng ship mode khi để lâu.

## Lần đầu cắm hai pin
0. **Đỡ board trước khi ấn phích vào J16/J17:** bắt cả hai trụ bên phải (82.5, 87) và (82, 133), hoặc kê mặt trước ngay dưới ổ. Chỉ bắt bốn trụ của Pi thì lực cắm bẻ cong board và có thể làm nứt tụ C21 (tính toán: gấp khoảng 145 lần so với khi bắt đủ ốc).
1. Rút USB-C. Đo từng pin: 3.0–4.2 V, đúng cực, lệch nhau dưới 0.1 V.
2. Cắm J16. Đo BM so với B−: phải **dương** 3.0–4.2 V. Âm là pin ngược, rút ngay.
3. Cắm J17. Đo B+ so với BM: phải dương 3.0–4.2 V.
4. Đo B+ so với B−: 6.0–8.4 V. Khi kẹp mass đồng hồ, kẹp vào test point GND, **không kẹp vào đồng quanh Q6/Q7 hay C188**: đó là CELL_N, kẹp nhầm là nối tắt mạch bảo vệ.
    Đo VBAT (test point 76.9, 111.8) so với GND: gần bằng giá trị đó.

## Thử mạch bảo vệ (bắt buộc với board đầu tiên và mỗi lô)
Một mối hàn hở quanh U23 làm mất bảo vệ mà board vẫn chạy bình thường, nên phải thử.

Chưa cấp nguồn:
- C182 chân 2 tới GND: 2.0 kΩ. C182 chân 2 tới B−: không chập. Hở ở đây là **mất cắt quá dòng và ngắn mạch** mà không có dấu hiệu gì.
- Q6 và Q7: chân 1–2 và 2–3 không chập.

Có nguồn: dùng hai nguồn lab 3.7 V **cách ly với nhau, cực âm không nối đất** (chung cực âm là chập pin giả bên dưới), giới hạn 1 A, mắc song song mỗi nguồn một điện trở 10 Ω 5 W, nối vào B+/BM và BM/B−. Không cắm USB-C.

| Thử | Phải thấy |
|---|---|
| Tăng từng pin giả lên 4.35 V | Q6 chân 4 về mức GND trong 1.3 giây |
| Hạ từng pin giả xuống 2.3 V | Q6 chân 6 về mức CELL_N trong 0.2 giây |

**Thử mạch cân bằng (mỗi lô):** vẫn hai nguồn và hai điện trở 10 Ω như trên. Đặt pin trên (B+/BM) 4.0 V, pin dưới (BM/B−) 3.7 V. Trong vài giây, dòng của nguồn dưới phải giảm từ khoảng 0.37 A xuống khoảng 0.12 A, vì U24 đang chuyển điện từ pin trên xuống (tính, chưa thử). Không giảm là U24 hoặc L4 hỏng: board vẫn chạy bình thường nhưng hai pin sẽ lệch dần.

Ba phép thử nữa, làm riêng:
- **Đảo cực:** tháo hai điện trở 10 Ω, hai nguồn 3.7 V giới hạn 0.5 A, đảo cực cả hai. VBAT phải gần 0 V. Nguồn trên gần 0 A; nguồn dưới đứng ở mức giới hạn, vì dòng chạy qua D13 và F2. Ngắt trong vài giây.
- **Cắt quá dòng (chưa ai thử, làm cẩn thận):** hai nguồn ở 3.7 V, đưa 1.0 V qua điện trở 1 kΩ vào C182 chân 2, tính so với CELL_N. Q6 chân 6 phải về mức CELL_N trong 20 ms.
- **Ngắn mạch thật:** chỉ làm một lần trên board mẫu, có máy hiện sóng, dùng pin có mạch bảo vệ, qua dây ổ PH, trên mặt không cháy. Lý do: khi chập hẳn, áp nuôi U23 tụt gần mức tối thiểu 1.5 V (tính), nên cần thấy nó vẫn cắt.

## Chưa đo được, cần đo trên board thật
Đỉnh áp khi cắm pin, F3 còn thông sau 50 lần cắm (đứt thì mất dập vọt áp mà không biết), độ gợn ở chân 2 của U24 khi bỏ C184, dòng cắt thật của U23, nhiệt độ Q6/Q7 và Q8 ở 4 A, hiệu suất cân bằng, nhiễu phát xạ của U24 khi hai pin lệch trên 100 mV.

# Lắp vỏ cơ khí

Tài liệu này đi từ lúc in vỏ tới lúc đóng nắp. Làm phần này **sau khi** board đã qua hết các bước đo trong [bringup.md](bringup.md).

Cả máy 92 × 143.8 × 24.8 mm. Ảnh dưới đây dựng từ file 3D thật của board, Pi 5, cooler và vỏ. Vỏ chưa được in thử ngoài đời, nên hãy in bộ thử ở mục 2 trước.

![Các lớp của máy, nhìn từ mặt trước](images/exploded_front.jpg)
![Các lớp của máy, nhìn từ mặt sau](images/exploded_back.jpg)

| Số | Chi tiết | Số | Chi tiết |
|---|---|---|---|
| 1 | `khung_truoc` khung trước, có gờ che rìa bàn phím | 8 | `vach_pin` vách che pin |
| 2 | màn hình HXR401 4 inch | 9 | hai cell 605080 xếp chồng |
| 3 | bàn phím BlackBerry Q20 | 10 | loa 20 × 30 và quạt phụ 25 × 25 × 10 (tùy chọn) |
| 4 | board CyberdeckHAT | 11 | `nut_bam` ba nút cạnh |
| 5 | trụ đồng và trụ nylon M2.5 | 12 | `vo_sau` vỏ sau |
| 6 | `tru_do` trụ đỡ in | 13 | vít lưng |
| 7 | Raspberry Pi 5 và Active Cooler | 14 | `ong_gio` ống gió, úp lên lá nhôm của cooler |

---

## 1. Cần chuẩn bị

### Ốc, trụ

| Loại | Số lượng | Dùng ở đâu |
|---|---|---|
| Trụ **đồng** M2.5 × 15 cái-cái, lục giác tối đa 4.5 mm, kèm đệm 0.5 mm | 1 | lỗ (24, 4) |
| Trụ **nylon** M2.5 × 15 cái-cái, lục giác tối đa 4 mm, kèm đệm 0.5 mm | 1 | lỗ (82, 4), gần ăng-ten Wi-Fi |
| Ốc cấy nhiệt M2.5, ngoài 3.5, dài 4 | 3 | hai `tru_do` và cột góc của `vo_sau` |
| Vít M2.5 × 8 đầu chìm | 2 | mặt trước, phía trên |
| Vít M2.5 × 6 đầu chìm và đai ốc M2.5 | 1 bộ | mặt trước, bên trái bàn phím |
| Vít M2.5 × 10 đầu chìm | 5 | 4 ở lưng, 1 ở góc dưới phải mặt trước |
| Vít M2 × 6 đầu tròn, tự ren | 3 | vách pin |

Tọa độ (x, y) tính bằng mm từ góc trên trái của board, nhìn từ mặt màn hình.

> **Đo khối USB của Pi trước khi mua trụ.** Trụ cộng đệm phải cao bằng khối USB (bản vẽ của hãng là 15.45 mm), vì board nằm sát ngay trên nóc hai khối USB. Trụ thấp hơn thì siết vít sẽ làm cong board.

### Vật tư khác

- Hai cell LiPo **605080** (6 × 50 × 80 mm, 1S 3.7 V, 3000 mAh) có mạch bảo vệ riêng. Đọc [battery.md](battery.md) trước khi mua.
- Màng PET hoặc Kapton dày từ 0.1 mm, băng dẫn điện, keo hai mặt mỏng cho màn hình và bàn phím.
- Một dải băng Kapton khoảng 50 × 4 mm, chỉ cần khi header bạn mua hở chân trần ở giữa (xem bước 5).
- Header cái 2 × 20 thân cao **11 tới 12.9 mm** cho J4. Loại thân 8.9 mm quá ngắn, chân Pi không ăn đủ.

---

## 2. In vỏ

**In thử trước**, vì khe quanh cổng và quanh phím chỉ 0.25 mm mà mỗi máy in lệch một kiểu. Năm file trong `case/test_fit` là các mảnh cắt ra từ vỏ thật:

| In | Để thử |
|---|---|
| `thu_ban_phim` | vòng quanh bàn phím: phím lọt cửa sổ, rìa dưới lọt hốc |
| `thu_cong_trai_vo_sau` và `thu_cong_trai_khung` | lỗ Ethernet, USB 3, USB 2 |
| `thu_cong_tren_vo_sau` và `thu_cong_tren_khung` | lỗ USB-C, HDMI của Pi |

Ướm vòng phím lên bàn phím thật, ghép từng cặp cổng rồi ướm vào Pi thật. Nếu kẹt, sửa số khe trong `case/source/vo_cyberdeck.py` lên 0.30 tới 0.35 rồi chạy lại.

Bàn phím Q20 có hai lớp. Lớp dưới có rìa và tai ốc nhô ra ở phía dưới, khung trước che phần này bằng một gờ dày 1.0 mm. Bản vẽ lấy phím dày 2.5 mm, trong đó rìa 1.0 mm; hốc chứa được rìa dày tới khoảng 1.4 mm. Hãy đo phím của bạn trước khi in khung.

![Rìa dưới của bàn phím trước và sau khi có khung](images/keyboard_lip.jpg)

Sau đó in sáu file trong `case/print`:

![Sáu chi tiết in](images/step1_printed_parts.jpg)

| File | Ghi chú |
|---|---|
| `khung_truoc.stl` | mặt ngoài úp xuống bàn in |
| `vo_sau.stl` | mặt lưng úp xuống; có một cầu nhựa dài 12 mm trên khe thẻ nhớ, máy tự kéo được |
| `vach_pin.stl` | có dải đỡ mỏng 16 mm ở cạnh trái, in xong bẻ bỏ rồi dũa sạch |
| `nut_bam.stl` | đủ ba nút, bật brim |
| `tru_do.stl` | đủ hai trụ, bật brim cho khỏi đổ |
| `ong_gio.stl` | nắp phẳng úp xuống; in **màu đen** để nhìn qua tổ ong không thấy lộ |

- File đã đặt sẵn đúng chiều. **Tắt support** cho mọi file.
- Nên dùng **PETG đen nhám (matte)** trên tấm PEI nhám: mặt trước và mặt lưng úp xuống bàn nên ăn vân sần của tấm. Máy hay phơi nắng thì dùng ASA. Không dùng PLA vì mềm từ khoảng 55 °C. Tránh nhựa pha sợi carbon vì có thể cản sóng Wi-Fi.
- Vách pin nên dùng nhựa chống cháy V-0.
- Ống gió nên dùng ASA hoặc ABS nếu có: gió qua đó nóng hơn phòng khoảng 30 °C, có chỗ tới 50 °C. PETG chịu được khi phòng mát, nhưng dễ mềm nếu máy chạy nặng lâu dưới trời nóng.

| Cài đặt cho PETG | Giá trị |
|---|---|
| Đầu phun, lớp | 0.4 mm, lớp 0.2 mm (muốn mép mịn hơn: 0.16) |
| Thành, mặt trên và dưới | 4 vòng thành, 5 lớp |
| Ruột | 25 % gyroid |
| Nhiệt độ | theo nhãn cuộn nhựa, thường đầu phun 235 tới 250 °C, bàn 75 tới 85 °C |
| Quạt | 30 tới 50 %, cầu nhựa 100 % |
| Bù chân voi (elephant foot) | 0.1 tới 0.15 mm |

Sấy cuộn PETG trước khi in để khe gió không bị tơ nhựa.

- Đợi bàn nguội hẳn rồi mới gỡ khung trước. Thanh ngăn giữa màn hình và bàn phím chỉ rộng 2.1 mm, đoạn giữa dày 1.0 mm (cáp chui bên dưới), nên gỡ từ hai cạnh dài, đừng nạy ở thanh này. Lắp xong thì màn hình và bàn phím đỡ nó.
- Gờ quanh lỗ jack và USB-C sạc có chỗ chỉ dày 0.5 mm, tức một đường nhựa. Đừng dùng đầu phun lớn hơn 0.4 mm.
- `tru_do` và `nut_bam` nhỏ nên lớp in không kịp nguội: in chung với `vach_pin`, hoặc giảm tốc độ.

In xong thì ép ba ốc cấy nhiệt: hai `tru_do` và cột ở góc dưới của `vo_sau`.

---

## 3. Chuẩn bị board

1. Dán màng PET hoặc Kapton lên **mặt trước** của board, từ dưới màn hình tới hết bàn phím. Lớp sơn xanh không phải lớp cách điện: ngay dưới nó có đường pin và đường đèn nền.
2. Khoét màng ở: hai khe luồn cáp, hai ô bàn phím, các lỗ vít và lỗ chốt, và ô đồng hở ngay dưới khe cáp màn hình. Dán băng dẫn điện từ lớp che của cáp màn hình xuống ô đồng hở đó.
3. J13 (chân nạp SWD) nằm trong khoang pin. **Tháo ra, hoặc cắt còn tối đa 4.5 mm** tính từ mặt board.
4. Dán một miếng băng dẫn điện mỏng khoảng 0.1 mm lên nóc mỗi khối USB của Pi.

---

## 4. Lắp

### Bước 1: vỏ sau

![Đặt nút, loa, quạt vào vỏ sau](images/step2_back_case.jpg)

Đặt ba nút vào khe bên phải. Dán loa và bắt quạt phụ nếu dùng. Luồn dây ra phía cạnh phải.

### Bước 2: hai viên pin

![Hai cell xếp chồng và vách che](images/step3_batteries.jpg)

1. Xếp hai cell chồng lên nhau trong khoang, đầu dây về phía hai ổ J16, J17.
2. Kẹp đầu dò NTC (dây J3) vào **mặt cell nằm gần board hơn**.
3. Đậy `vach_pin`, bắt ba vít M2 × 6. Siết vừa tay, không ép lên cell.
4. **Chưa cắm pin vào board.** Bọc tạm hai đầu phích bằng băng cách điện.

### Bước 3: bàn phím, rồi khung trước

![Đặt bàn phím lên board, ướm khung lệch lên trên 2.5 mm, hạ và đẩy vào](images/step4_front_frame.jpg)

> **Đúng thứ tự: bàn phím, khung trước, rồi mới tới Pi.** Gờ của khung đè lên rìa bàn phím nên phím không lùa vào sau được. Khung cũng ôm nửa trên của cổng HDMI và USB-C, nên khi Pi đã cắm thì không lắp khung được nữa.

1. Cắm dây J5 (nút nguồn của Pi) vào board nếu dùng.
2. Luồn cáp bàn phím qua khe dọc bên trái, ấn vào J10. **J10 không có khóa chống ngược**: kiểm dấu chấm chân 1 trước khi ấn. Cắm ngược sẽ hỏng trackpad.
3. Đặt bàn phím đúng khung in trên board, chưa ép keo chặt.
4. Đặt khung lệch ra ngoài mép trên khoảng 2.5 mm, hạ xuống gần sát board, đẩy vào cho khớp rồi hạ hết. Chỉnh cho khe quanh phím đều nhau rồi ép keo.
5. Vặn hai trụ M2.5 × 15 ở mặt sau, bắt hai vít M2.5 × 8 từ mặt trước. Trụ đồng ở (24, 4), trụ nylon ở (82, 4).
6. Bắt vít M2.5 × 6 với đai ốc ở bên trái bàn phím.

### Bước 4: màn hình

![Luồn cáp màn hình qua khe rồi đặt màn vào ô](images/step5_screen.jpg)

1. Luồn cáp màn hình qua khe ngang, cắm vào J7, đẩy hết cỡ rồi mới gập khóa.
2. Dán màn hình vào ô trên của khung. Mặt kính phải phẳng với mặt khung.

### Bước 5: ống gió và Pi 5

![Đặt ống gió rồi cắm Pi 5 vào J4 cùng hai trụ đỡ in](images/step6_pi5.jpg)

1. Kiểm 5 V trên board đã xả hết (dưới 0.5 V).
2. Úp mặt máy xuống. Đặt `ong_gio` lên mặt lưng board: mặt phẳng áp vào board, lỗ tròn lồng vào trụ nylon (82, 4). Không cần keo hay vít.
3. Nếu header J4 hở chân trần giữa hai thân nhựa, dán dải Kapton dọc phía header hướng ra pin, để gió nóng không lọt qua hàng chân.
4. Đặt hai `tru_do` vào hai lỗ phía dưới của Pi. Trụ ở (82, 53) phải lọt vào vòng ôm của ống gió.
5. Ấn Pi thẳng xuống J4. **Đếm lại cho đúng hàng chân**: lệch một hàng là 5 V vào chân 3.3 V và hỏng Pi.
6. Board phải nằm sát nóc hai khối USB. HDMI và USB-C tự lọt vào nửa lỗ của khung. Ống gió nằm gọn trên lá nhôm và không đè lên quạt cooler.
7. Nối dây J5 tới pad nút nguồn J2 của Pi. Cắm dây USB từ J8 tới cổng USB 2.0 của Pi. **Dây này phải cắt bỏ sợi VBUS đỏ.**

### Bước 6: cắm dây

![Vị trí các ổ cắm ở mặt sau](images/step7_connectors.jpg)

1. **Rút USB-C** khỏi J1.
2. Cắm loa J12 và NTC J3.
3. Đo cực từng viên pin bằng đồng hồ: chân 1 là dương trên cả hai ổ. Phích PH2.0 không có chuẩn cực tính nên **viên nào cũng phải đo**.
4. Kê tay đỡ mặt trước ngay dưới ổ, cắm J16, rồi J17.

### Bước 7: đóng nắp

![Úp vỏ sau thẳng xuống và bắt vít](images/step8_close.jpg)

1. Úp cả cụm trước xuống vỏ sau theo phương thẳng, không xoay. Nhìn các cổng bên trái trước, chúng dẫn hướng cho phần còn lại.
2. Kiểm không có dây nào bị kẹp, rồi bắt bốn vít M2.5 × 10 ở lưng.
3. Bắt vít M2.5 × 10 còn lại ở góc dưới phải mặt trước.

![Các cổng sau khi đóng nắp](images/ports.jpg)

---

## 5. Kiểm tra sau khi lắp

- Bấm từng nút, phải có tiếng tách và tự nảy lại.
- Cắm thử từng phích vào mọi cổng, và cắm rút thẻ nhớ.
- Áp tay lên lưng máy: không được có chỗ nào phồng. Phồng là pin đang bị ép.
- Chạy tải nặng 10 phút, sờ mặt phím và lưng máy, đọc nhiệt độ pin. Gió nóng phải thổi ra ở lưới tổ ong mép phải.
- Đọc nhiệt độ Pi bằng `vcgencmd measure_temp`.

### Ống gió để làm gì

![Gió nóng đi đâu khi không có và khi có ống gió](images/airflow_vi.jpg)

Board nằm sát ngay trên cooler. Không có ống gió thì gió nóng gặp thành vỏ, chạy ngược theo khe sát board và bị quạt hút lại. Ống gió bịt đường đó, nên gió nóng phải đi ra tổ ong. Theo mô phỏng với 12 W nhiệt, khí vào quạt cooler nóng hơn phòng khoảng 8 °C khi có ống gió, còn không có thì trên 30 °C và vẫn đang tăng khi dừng tính. Chưa đo trên máy thật.

## 6. Mở máy

Làm ngược lại: tháo vít, nhấc vỏ sau, **rút pin**, rút Pi, rồi mới tháo khung trước. Tháo khung khi Pi còn cắm sẽ kẹt vào cổng HDMI.

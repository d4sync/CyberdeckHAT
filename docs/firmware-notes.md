# Tự viết firmware: những gì phải biết

RP2040 trên board này không chỉ đọc phím. Nó bật và tắt điện của Pi, đặt mức sạc của pin, và là thứ phát hiện pin quá nóng hoặc quá cạn. Firmware sai có thể làm hỏng thẻ nhớ, làm Pi mất điện, hoặc sạc pin sai mức.

Các con số ở đây lấy từ sơ đồ, datasheet và tính toán. **Board chưa được chế tạo nên chưa số nào được đo thật.**

---

## 1. Phần cứng tự lo được gì, và không lo được gì

**Tự lo, không cần firmware:** cắt pin khi quá áp, cạn, ngắn mạch (U23 và F1), ngừng sạc khi pin ngoài khoảng 0 tới 43 °C (U2), cắt 5 V khi quá áp hoặc quá dòng (U7), cân bằng hai cell (U24), giữ nút 10 giây để cắt cứng nguồn (U2).

**Chỉ firmware lo được:** hạ mức sạc từ 8.40 V xuống 8.26 V, giảm dòng sạc khi pin cạn sâu, tắt Pi êm khi pin yếu hoặc nóng, vào chế độ cất máy để pin không cạn.

---

## 2. Bảng chân

| GPIO | Net | Chiều | Quy tắc |
|---|---|---|---|
| 0 | HP_DET_F | vào | tai nghe. Tắt cả hai điện trở kéo. **Không đặt UART TX ở đây**: chân giữ mức cao làm loa câm mãi |
| 1 tới 6 | COL1 tới COL6 | kéo thấp hoặc thả nổi | **không bao giờ xuất mức cao** |
| 7 | COL7 | vào, pull-up trong | phím END, nối thẳng xuống GND, không nằm trong ma trận |
| 8 tới 14 | ROW1 tới ROW7 | vào | đã có pull-up ngoài 47 kΩ. **Phải gọi `gpio_disable_pulls()`** |
| 15 | TP_RST | kéo thấp hoặc thả nổi | phía kia là 1.8 V. Không xuất mức cao, không bật pull-up |
| 16 | TP_MOTION | vào | thấp khi trackpad có chuyển động |
| 17 | KBD_BL_PWM | ra | đèn nền phím. Lần đầu không quá 10 % duty |
| 18 | TP_BL_PWM | ra | đèn trackpad, khoảng 20 kHz. Lần đầu không quá 10 % duty |
| 19 | PI_J2 | ra | mức cao là nhấn nút nguồn của Pi (qua NMOS) |
| 20 | EFUSE_FLT# | vào | thấp là eFuse đã ngắt 5 V |
| 21 | PWR_EN | ra | **mức cao là Pi có điện** |
| 22, 23 | VOL_UP, VOL_DN | vào | thấp khi nhấn |
| 24 | PWR_BTN | vào | thấp khi nhấn |
| 25 | PI_ALIVE | **chỉ vào** | cao khi Pi đang chạy. GPIO25 là LED trên board Pico: đừng dùng `LED_BUILTIN` |
| 26 | VSYS_ADC | ADC0 | VSYS chia 3 (200 kΩ và 100 kΩ) |
| 27 | CHG_INT | vào | xung thấp khi U2 có sự kiện |
| 28, 29 | I2C0 SDA, SCL | hai chiều | 100 kHz. U2 ở 0x6B, trackpad ở 0x3B |

Flash là W25Q16, 2 MB. Thạch anh 12 MHz. Trong Arduino chọn board **Generic RP2040**, không chọn Raspberry Pi Pico.

---

## 3. Bàn phím Q20

Quét: kéo một cột xuống thấp, đợi ít nhất **20 µs**, đọc bảy hàng, thả cột ra. Hàng thấp là phím đang nhấn.

| | COL1 | COL2 | COL3 | COL4 | COL5 | COL6 |
|---|---|---|---|---|---|---|
| ROW1 | nhấn trackpad | W | G | S | L | H |
| ROW2 | | Q | R | E | O | U |
| ROW3 | CALL | 0 / mic | F | Shift trái | K | J |
| ROW4 | | Space | C | Z | M | N |
| ROW5 | MENU | SYM | T | D | I | Y |
| ROW6 | BACK | ALT | V | X | $ | B |
| ROW7 | | A | Shift phải | P | Backspace | Enter |

- Ma trận này không có diode. Ba phím ở ba góc của một hình chữ nhật sẽ làm góc thứ tư hiện ra giả. Khi thấy hình chữ nhật thì giữ nguyên trạng thái cũ.
- Bảng trên lấy từ firmware mở [solderparty/i2c_puppet](https://github.com/solderparty/i2c_puppet) (MIT); thứ tự chân ổ cắm trên board này trùng với phần cứng của họ.

**Trackpad** (I2C 0x3B): đọc thanh ghi 0x02, bit 7 = 1 là có chuyển động, rồi đọc 0x03 (X) và 0x04 (Y), số có dấu 8 bit. Reset: kéo GPIO15 xuống rồi thả nổi.

---

## 4. Mười hai quy tắc an toàn

1. **Đừng làm rơi PWR_EN khi reset.** Trong 50 ms đầu sau mọi loại reset, đọc GPIO21. Đang cao thì xuất 1 ngay, vì Pi đang chạy. Đang thấp thì xuất 0.
2. **Watchdog của RP2040 phải bật** (8 giây) và chỉ được nuôi từ vòng chạy luật nguồn. Vòng đó không được đứng lại vì I2C.
3. **Mọi lệnh I2C phải có thời gian chờ**, tối đa 50 ms.
4. **Ghi lại toàn bộ cấu hình của U2 mỗi giây.** U2 tự về mặc định khi watchdog 40 giây của nó hết giờ, hoặc khi mất điện, và mặc định sạc tới 8.40 V.
5. **Mức sạc 8.26 V** (REG01 = 0x033A). Để 8.40 V thì mạch bảo vệ có thể cắt.
6. **Đọc lại sau khi ghi.** REG14 bit 7 phải là 1 trước khi bật Pi, nếu không thì giữ nút 10 giây không cắt được nguồn.
7. **Tắt Pi êm trước, cắt điện sau.** Nhấn nút nguồn của Pi qua GPIO19, chờ PI_ALIVE xuống thấp, rồi mới hạ PWR_EN.
8. **Có những lỗi phải cắt ngay**: EFUSE_FLT# xuống thấp, pin dưới 6.0 V, dòng xả trên 6 A.
9. **Không để Pi mất điện vì một lần đọc sai.** Ngưỡng nào cũng cần ba lần đọc liền nhau, trừ các lỗi ở mục 8 đã có ngắt hoặc đang trong 5 giây đầu.
10. **Không dựa vào dữ liệu trong flash** cho bất kỳ luật an toàn nào.
11. **Tắt "chạm 1200 baud"** của Arduino. Mặc định, một chương trình trên Pi mở cổng nối tiếp ở 1200 baud là RP2040 nhảy vào chế độ nạp và Pi mất điện.
12. **Không khởi động lại hoặc cập nhật firmware khi Pi đang chạy.**

---

## 5. U2 BQ25792

Địa chỉ 0x6B. Thanh ghi 16 bit truyền **byte cao trước**.

| Thanh ghi | Không có USB-C | Có USB-C | Việc |
|---|---|---|---|
| REG14 | 0xB6 | 0xB4 | có ship FET, đo dòng xả; có USB-C thì bỏ giới hạn 0.9 A của điện trở R160 |
| REG11 | 0x40 | 0x40 | tắt HVDCP, dò cổng tự động |
| REG12 | chỉ đặt bit 4 | chỉ đặt bit 4 | tắt PFM |
| REG17, REG18 | 0xF2, 0xB4 | như bên trái | giảm dòng khi pin hơi nóng hoặc hơi lạnh |
| REG01 | 0x033A | 0x033A | 8.26 V |
| REG03 | 0x0014 | dưới 7.0 V: 0x0014; từ 7.0 V: 0x0064 | dòng sạc 0.2 A hoặc 1 A |
| REG05, REG06 | không ghi | VBUS từ 7 V: 0x4C, 0x00A0. Dưới 7 V: 0x2B, 0x005A | giới hạn áp và dòng vào |
| REG0F | 0x82 | 0xA2 | tắt hoặc bật sạc |
| REG2E | 0x80 | 0x80 | bật ADC |
| REG10 | 0x0D | 0x0D | watchdog 40 giây, nuôi luôn |

Mức nào cần quan tâm khi máy đang chạy:

| Dấu hiệu | Việc phải làm |
|---|---|
| Pin dưới 6.4 V | tắt Pi êm |
| Pin dưới 6.0 V, hoặc dòng xả trên 6 A | cắt ngay |
| TS dưới 267 (trên 55 °C) hoặc trên 940 (đứt NTC) | tắt Pi êm |
| VBAT cao hơn VSYS trên 0.2 V khi dòng xả trên 0.5 A | cắt ngay, Q5 đang mở nửa chừng |
| EFUSE_FLT# xuống thấp | cắt ngay |
| PI_ALIVE đã từng cao, nay thấp 120 giây | hạ PWR_EN |

Cất máy: khi tắt mà không có USB-C, sau 60 giây ghi REG11 = 0x55 để vào ship mode. Giữ nút khoảng 1 giây hoặc cắm USB-C để ra. Đừng dùng shutdown mode, vì chỉ USB-C mới mở lại được.

Nếu RP2040 chết hẳn, sau 40 giây U2 tự sạc ở 2 A. Vì vậy **chỉ dùng cell cho phép sạc 2 A**.

---

## 6. Riêng cho Arduino IDE và FreeRTOS

Core: [arduino-pico](https://github.com/earlephilhower/arduino-pico).

| Mục trong Tools | Chọn |
|---|---|
| Board | Generic RP2040 |
| Flash Size | 2 MB |
| Boot Stage 2 | W25Q080 QSPI /4 hoặc chậm hơn |
| Operating System | FreeRTOS SMP |
| USB Stack | Adafruit TinyUSB hoặc Pico SDK |

- Quy tắc 1 **không được đặt trong `setup()`**: khi bật FreeRTOS, `setup()` chạy sau USB và bộ lập lịch. Đặt trong hàm `__attribute__((constructor))` và ghi thẳng thanh ghi.
- Một task duy nhất giữ I2C và chạy luật nguồn. Task đó nuôi watchdog. Quét phím và USB chạy ở task khác, ưu tiên thấp hơn.
- Không dùng `Serial1` (GPIO0) và `LED_BUILTIN` (GPIO25).
- Không gọi `rp2040.reboot()` hay `rebootToBootloader()` khi Pi đang chạy.

---

## 7. Thử trên bàn trước khi gắn Pi

Dùng nguồn lab thay pin, và một điện trở tải thay Pi.

1. Reset RP2040 khi 5 V đang bật: 5 V không được tụt (xem bằng máy hiện sóng).
2. Kéo SDA xuống GND trong 15 giây: Pi phải được tắt êm, RP2040 không treo.
3. Mở cổng nối tiếp ở 1200 baud rồi đóng: 5 V không được mất.
4. Hạ nguồn lab dần xuống 6.4 V rồi 6.0 V: thấy đúng hai mức phản ứng.
5. Rút NTC khi đang chạy: máy tắt êm.
6. Giữ nút 10 giây: mọi nguồn mất trong khoảng 0.35 giây rồi có lại.
7. Đo từng cell sau lần sạc đầy đầu tiên: không cell nào trên 4.20 V.

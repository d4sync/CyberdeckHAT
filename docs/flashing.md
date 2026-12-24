# Nạp firmware cho RP2040

RP2040 (U16) lo nguồn, pin, bàn phím, trackpad và nút bấm của máy. **Nó cũng là thứ giữ cho Pi có điện**, nên nạp sai lúc sẽ làm Pi tắt đột ngột. Hãy đọc hết mục 1 trước khi làm.

![Các điểm cần dùng khi nạp, nhìn từ mặt sau](images/flash_points.jpg)

| Điểm | Vị trí (x, y) mm | Dùng để |
|---|---|---|
| J13 chân 1, 2, 3, 4 | quanh (55.8, 90.3) | 3V3, SWCLK, SWDIO, GND |
| SW4 | (50.0, 125.3) | nút BOOT |
| Pad RUN | (52.7, 102.2) | chạm GND để reset |
| R83 chân 1 và C123 chân 1 | (52.6, 94.5) và (52.6, 96.2) | RUN và GND nằm sát nhau, chạm bằng nhíp |
| Pad EN | (69.6, 92.4) | PWR_EN, bật 5 V bằng tay |

Tọa độ tính từ góc trên trái, nhìn từ **mặt màn hình**. Ảnh trên nhìn từ mặt sau nên trái phải ngược lại.

---

## 1. Ba điều phải nhớ

1. **Tắt Pi trước khi nạp** (`sudo poweroff`, đợi tắt hẳn). Khi RP2040 vào chế độ nạp, nó thả chân PWR_EN và 5 V của Pi mất sau khoảng 0.15 giây. Thẻ nhớ có thể hỏng.
2. **Không cấp 3.3 V từ mạch nạp** vào J13. Board tự có điện từ pin hoặc USB-C. Chỉ nối ba dây SWCLK, SWDIO, GND.
3. **Đừng chạm R83 chân 2**: đó là 3.3 V. Chạm nhầm với GND là chập nguồn.

---

## 2. Cách A: nạp qua SWD (nên dùng cho lần đầu)

Cần một Raspberry Pi Debug Probe, hoặc một Pico nạp sẵn firmware debugprobe.

1. Board trống không gắn J13. Hàn tạm một header 4 chân 2.54 mm, hoặc dùng đầu kẹp kim.
2. Nối dây:

   | Debug Probe | J13 |
   |---|---|
   | SC (SWCLK) | chân 2 |
   | SD (SWDIO) | chân 3 |
   | GND | chân 4 |
   | không nối | chân 1 (3V3) |

3. Cấp điện cho board bằng USB-C hoặc pin. Đo chân 1 của J13 phải có 3.2 tới 3.4 V.
4. Nạp bằng một trong hai cách:

   **Arduino IDE**: chọn Tools → Upload Method → *Picoprobe/Debugprobe (CMSIS-DAP)*, rồi bấm Upload.

   **Dòng lệnh** (đổi tên file cho đúng):

   ```bash
   openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg \
     -c "adapter speed 5000" -c "program firmware.elf verify reset exit"
   ```

5. Xong thì **tháo header J13, hoặc cắt còn dưới 4.5 mm**, vì nó nằm ngay trong khoang pin.

Ưu điểm: không cần USB, không cần Pi, không cần bật 5 V. Nạp được cả khi firmware cũ bị treo.

---

## 3. Cách B: nạp qua USB (kéo thả file UF2)

USB của RP2040 đi qua hub trên board rồi ra ổ J8. Hub chỉ có điện khi 5 V đang bật. Vì vậy phải **giữ 5 V bằng tay** trong lúc nạp.

1. Tắt Pi hoàn toàn. Nếu được, tháo Pi ra.
2. Hàn hoặc kẹp một **điện trở 1 kΩ** từ J13 chân 1 (3V3) tới pad EN. 5 V sẽ bật và giữ nguyên suốt lúc nạp.
3. Nối J8 vào máy tính bằng dây USB (chân 1 VBUS **bỏ trống**, 2 D−, 3 D+, 4 GND).
4. Vào chế độ nạp:
   - Chip còn trắng: tự vào, không phải làm gì.
   - Đã có firmware: giữ nút **SW4**, dùng nhíp chạm **R83 chân 1** với **C123 chân 1** một nhịp, rồi thả SW4.
5. Máy tính hiện ổ đĩa `RPI-RP2`. Kéo file `.uf2` vào. Ổ đĩa tự biến mất là xong.
6. **Gỡ điện trở 1 kΩ.** Quên bước này thì máy không bao giờ tắt được 5 V.

---

## 4. Kiểm tra sau khi nạp

1. Chưa gắn Pi. Đo pad EN phải là 0 V: firmware không được tự bật 5 V.
2. Nhấn nút nguồn SW1: 5 V bật, pad EN lên khoảng 3.3 V.
3. Nối J8 vào máy tính: thấy một bàn phím, một chuột và một cổng nối tiếp.
4. Giữ nút nguồn 2 giây: 5 V tắt.
5. Chỉ sau khi cả bốn bước đạt mới gắn Pi.

## 5. Khi gặp lỗi

| Hiện tượng | Nguyên nhân hay gặp |
|---|---|
| Không thấy `RPI-RP2` | chưa giữ được 5 V nên hub không có điện; dây J8 đảo D+ và D−; chưa giữ SW4 khi reset |
| Ổ `RPI-RP2` hiện rồi mất ngay | điện trở 1 kΩ chưa chạm chắc, 5 V tắt giữa chừng |
| OpenOCD báo không thấy chip | đảo SWCLK và SWDIO, thiếu dây GND, hoặc 3V3_AON không có điện |
| Nạp xong Pi tắt | Pi còn chạy lúc nạp. Đúng như mục 1 |
| Máy không tắt được | còn điện trở 1 kΩ trên pad EN |

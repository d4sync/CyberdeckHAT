# Cài đặt Raspberry Pi 5

## 1. Trước khi gắn Pi vào board

Cho Pi chạy riêng bằng củ nguồn của nó, rồi:

```bash
sudo rpi-eeprom-config --edit
```

Thêm hoặc sửa hai dòng:

```
PSU_MAX_CURRENT=3000
POWER_OFF_ON_HALT=1
```

Pi không tự biết nguồn cấp được bao nhiêu ampe khi nhận điện qua header. Board ngắt quá dòng trong khoảng 4.4 tới 5.5 A, nên không khai báo 5 A.

## 2. `config.txt`

Thêm vào cuối `/boot/firmware/config.txt`. Pi bỏ phần vượt quá 98 ký tự của mỗi dòng.

```
dtoverlay=vc4-kms-v3d
dtoverlay=vc4-kms-dpi-generic,rgb666-padhi,clock-frequency=16700000
dtparam=hactive=480,hfp=20,hsync=10,hbp=40
dtparam=vactive=480,vfp=10,vsync=4,vbp=13
dtparam=hsync-invert,vsync-invert,pixclk-invert
dtparam=width-mm=72,height-mm=70
dtoverlay=
dtparam=i2c_arm=off
dtparam=spi=off
enable_uart=0
dtoverlay=gpio-poweroff,gpiopin=19,active_low=1
```

- **Không bật `usb_max_current_enable`**: tải đỉnh sẽ vượt mức eFuse chắc chắn cho qua.
- Dòng `gpio-poweroff` cho board biết khi nào Pi đã tắt xong. Thiếu dòng này thì board không biết lúc nào cắt điện được.

## 3. Màn hình cần được khởi tạo

HXR401 dùng chip ST7701S. Mỗi lần có điện nó phải nhận một chuỗi lệnh qua SPI 3 dây rồi mới hiện hình. Pi gửi chuỗi đó bằng GPIO:

| GPIO của Pi | Chân màn hình |
|---|---|
| 10 | SDA |
| 11 | SCK |
| 27 | RESET |
| 26 | CS |
| 18 | đèn nền (PWM) |

Chuỗi lệnh nằm ở [`st7701s_init_480x480_rgb666.txt`](st7701s_init_480x480_rgb666.txt). Chỉ bật đèn nền sau khi gửi xong ít nhất 200 ms.

## 4. Các GPIO đã dùng

DPI chiếm GPIO 0 tới 9, 12 tới 17 và 20 tới 25. Vì vậy board không có EEPROM nhận dạng HAT, và I2C, SPI, UART trên header không còn trống.

GPIO19 báo cho board biết Pi đang chạy. Đừng dùng nó cho việc khác.

## 5. Nguồn

- Cổng sạc của máy là **USB-C của board** (J1, cạnh dưới).
- **Không cắm nguồn vào USB-C của Pi** khi Pi đang gắn trên board.

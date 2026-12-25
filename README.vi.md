<div align="center">

# CyberdeckHAT

**Máy tính bỏ túi dựng quanh Raspberry Pi 5: một board, một bàn phím, một màn hình, dày 24.8 mm.**

<p>
  <img src="https://img.shields.io/badge/Raspberry%20Pi-5-c51a4a?style=flat-square&logo=raspberrypi&logoColor=white" alt="Raspberry Pi 5" />
  <img src="https://img.shields.io/badge/PCB-4%20l%E1%BB%9Bp-1f883d?style=flat-square" alt="4 lớp" />
  <img src="https://img.shields.io/badge/EasyEDA%20Pro-thi%E1%BA%BFt%20k%E1%BA%BF-2f6feb?style=flat-square" alt="EasyEDA Pro" />
  <img src="https://img.shields.io/badge/V%E1%BB%8F-in%203D-d97757?style=flat-square" alt="Vỏ in 3D" />
  <img src="https://img.shields.io/badge/T%C3%ACnh%20tr%E1%BA%A1ng-ch%C6%B0a%20ch%E1%BA%BF%20t%E1%BA%A1o-8250df?style=flat-square" alt="Chưa chế tạo" />
</p>

[English](README.md) · **Tiếng Việt**

<p>
  <a href="#trên-board-có-gì">Board</a> ·
  <a href="#từ-board-trần-tới-máy-hoàn-chỉnh">Lắp ráp</a> ·
  <a href="#vỏ-in-3d">Vỏ</a> ·
  <a href="#tài-liệu">Tài liệu</a> ·
  <a href="#các-file">Các file</a> ·
  <a href="#an-toàn">An toàn</a> ·
  <a href="#tình-trạng">Tình trạng</a>
</p>

<br />

<img src="docs/images/hero.jpg" alt="CyberdeckHAT trong vỏ, mặt trước và mặt sau" width="820" />

<br />

<sub><em>Dựng từ file thật của board, Pi 5 và vỏ, kèm ảnh chụp bàn phím Q20 thật. Chữ trên màn hình là minh họa.</em></sub>

</div>

<br />

> CyberdeckHAT cắm thẳng lên Raspberry Pi 5 và biến nó thành máy cầm tay: màn hình 4 inch, bàn phím BlackBerry Q20 có trackpad, pin sạc không gián đoạn, loa và jack tai nghe. Board nằm sát ngay trên cổng USB của Pi, không qua header trung gian, nên cả máy chỉ 92 × 143.8 × 24.8 mm.

## Trên board có gì

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/board_front_back.jpg" alt="Mặt trước và mặt sau của board" /><br />
      <strong>86 × 137 mm, 328 linh kiện</strong><br />
      <sub>Mọi linh kiện ở mặt sau, mặt trước phẳng để gắn màn hình và bàn phím</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/board_3d.jpg" alt="Board nhìn 3D" /><br />
      <strong>Đi dây tay, góc 45°</strong><br />
      <sub>Tín hiệu, GND, GND, tín hiệu. Không dùng autoroute</sub>
    </td>
  </tr>
</table>

| Khối | Chi tiết |
|---|---|
| **Màn hình** | HXR401 4 inch, 480 × 480, chạy bằng cổng DPI 18 bit của Pi |
| **Nhập liệu** | bàn phím và trackpad BlackBerry Q20, nút nguồn, nút âm lượng |
| **Pin** | hai cell LiPo 1S rời (605080, 3000 mAh), bảo vệ và cân bằng ngay trên board |
| **Sạc** | USB-C PD 9 V, BQ25792: cắm hay rút sạc máy không khởi động lại |
| **Nguồn 5 V** | buck TPS566235 và eFuse TPS259470, chống quá áp, quá dòng, dòng ngược |
| **Âm thanh** | USB (CM108B), jack 3.5 mm tự ngắt loa, khuếch đại NS4150B |
| **USB** | hub CH334, một cổng dự phòng bên trong |
| **Điều khiển** | RP2040: nguồn, pin, bàn phím, trackpad |

## Từ board trần tới máy hoàn chỉnh

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/board_on_pi5.jpg" alt="Board gắn trên Raspberry Pi 5" /><br />
      <strong>1. Gắn lên Pi 5</strong><br />
      <sub>Cắm trực tiếp, không cấn Active Cooler</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/front_stack.jpg" alt="Bàn phím nằm sau khung trước, màn hình đặt vào từ phía trước" /><br />
      <strong>2. Màn hình và bàn phím</strong><br />
      <sub>Hai cáp luồn qua khe trên board</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="docs/images/exploded_front.jpg" alt="Hình tách rời" width="900" /><br />
  <strong>3. Toàn bộ các lớp</strong>
</p>

<table>
  <tr><td>1</td><td>khung trước</td><td>5</td><td>trụ đồng và trụ nylon</td><td>9</td><td>hai cell 605080</td></tr>
  <tr><td>2</td><td>màn hình</td><td>6</td><td>trụ đỡ in</td><td>10</td><td>loa, quạt phụ tùy chọn</td></tr>
  <tr><td>3</td><td>bàn phím Q20</td><td>7</td><td>Pi 5 và Active Cooler</td><td>11</td><td>nút cạnh</td></tr>
  <tr><td>4</td><td>CyberdeckHAT</td><td>8</td><td>vách che pin</td><td>12</td><td>vỏ sau</td></tr>
  <tr><td>13</td><td>vít</td><td>14</td><td>ống gió</td><td></td><td></td></tr>
</table>

<p align="center">
  <img src="docs/images/ports.jpg" alt="Các cổng của máy hoàn chỉnh" width="900" /><br />
  <strong>4. Đóng nắp, vẫn dùng được mọi cổng của Pi</strong>
</p>

## Vỏ in 3D

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/step1_printed_parts.jpg" alt="Sáu chi tiết in của vỏ" /><br />
      <strong>Sáu file in, không cần support</strong><br />
      <sub>PETG, tối đa khoảng 81 g nhựa. Kèm năm mảnh nhỏ để in thử độ khít</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/air_guide.jpg" alt="Ống gió úp lên lá nhôm của Active Cooler" /><br />
      <strong>Ống gió bên trong</strong><br />
      <sub>Úp lên lá nhôm của Active Cooler, kẹp giữa Pi và board</sub>
    </td>
  </tr>
</table>

Board nằm sát ngay trên cooler, nên nếu để trống thì quạt sẽ hút lại chính gió nóng nó vừa thổi ra. Ống gió chặn đường quay lại đó và đưa gió nóng ra lưới tổ ong ở mép phải. Theo mô phỏng, khí vào quạt cooler khi đó chỉ nóng hơn phòng khoảng 8 °C.

<p align="center">
  <img src="docs/images/airflow_vi.jpg" alt="Mặt cắt qua cooler: gió nóng đi đâu khi không có và khi có ống gió" width="760" /><br />
  <sub>Kết quả tính toán với 12 W nhiệt, chưa đo trên máy thật</sub>
</p>

### Mô phỏng luồng gió

Cùng một vỏ, cùng quạt và cùng lượng nhiệt, chỉ khác ở ống gió. Khí mát vào từ mép trên và khe cạnh nút, gió nóng ra ở mép phải và quạt lưng.

<p align="center">
  <img src="docs/images/airflow3d_vi.jpg" alt="Đường gió 3D trong máy, tô màu theo độ nóng, không có và có ống gió" width="900" />
</p>

<p align="center">
  <img src="docs/images/airflow_top_vi.jpg" alt="Nhiệt và hướng gió ở mặt cắt ngang qua lá nhôm của cooler" width="820" />
</p>

## Tài liệu

| Tài liệu | Nội dung |
|---|---|
| [Đặt mạch](docs/ordering.md) | thông số đặt ở JLCPCB, linh kiện hiếm, mã thay thế, chỗ không hàn |
| [Hàn và bật nguồn lần đầu](docs/bringup.md) | mọi phép đo theo thứ tự, trước khi gắn Pi |
| [Pin](docs/battery.md) | mua cell nào, đấu dây, thử mạch bảo vệ |
| [Nạp firmware cho RP2040](docs/flashing.md) | qua SWD và USB, có ảnh từng điểm chạm |
| [Tự viết firmware](docs/firmware-notes.md) | bảng chân, ma trận phím, mười hai quy tắc an toàn |
| [Cài đặt Raspberry Pi](docs/pi-setup.md) | `config.txt`, màn hình, thiết lập nguồn |
| [Lắp vỏ](docs/assembly.md) | in và lắp từng bước, có ảnh |
| [EMC](docs/emc.md) | đã kiểm gì, phòng lab còn phải đo gì |

## Các file

```
hardware/   schematic.pdf, Gerber, danh sách linh kiện, sơ đồ lắp, dự án EasyEDA Pro
case/       print/ (STL), test_fit/ (miếng in thử), step/, source/ (CadQuery)
firmware/   firmware RP2040
docs/       tài liệu và ảnh
```

Muốn mở thiết kế: trong EasyEDA Pro, nhập file `hardware/easyeda/CyberdeckHAT.epro2`.

## An toàn

> [!WARNING]
> Máy này có pin lithium. Dùng **hai cell 1S rời**, mỗi cell có mạch bảo vệ riêng và cho phép sạc 2 A. Không bao giờ cắm pin 2S. Đo cực từng cell trước khi cắm, vì loại đầu cắm này không có chuẩn cực tính. Rút USB-C trước khi cắm hoặc tháo pin.

- Làm hết các phép đo trong [bringup.md](docs/bringup.md) trước khi gắn Pi hay pin.
- RP2040 giữ điện cho Pi. Tắt Pi trước khi nạp firmware.
- Không cắm nguồn vào cổng USB-C của Pi khi nó đang gắn trên board này.

## Tình trạng

Thiết kế đã xong và đã kiểm trên máy tính. **Chưa có board nào được chế tạo, chưa in vỏ và chưa đo gì.** Hãy coi lần làm đầu tiên là mẫu thử.

| Đã kiểm | Bằng cách |
|---|---|
| Luật thiết kế | kiểm tra của EasyEDA Pro, 0 lỗi |
| Dòng, sụt áp, nhiệt | tính trên đồng thật của board |
| Lắp ghép | thử va chạm 3D với Pi 5 và Active Cooler |
| Vỏ | không cấn, in không cần support |
| Luồng khí trong vỏ | mô phỏng, có và không có ống gió |

| Còn phải làm | |
|---|---|
| Firmware | đang phát triển, xem `firmware/` |
| Board đầu tiên | đặt, hàn, đo |
| Chứng nhận EMC, pin và an toàn | bắt buộc trước khi bán |

<table>
  <tr>
    <td align="center" width="50%"><img src="docs/images/heat_map.jpg" alt="Nhiệt độ board tính được" /><br /><sub>Nhiệt độ tính được</sub></td>
    <td align="center" width="50%"><img src="docs/images/layers.jpg" alt="Các lớp đồng" /><br /><sub>Các lớp đồng</sub></td>
  </tr>
</table>

## Ghi công

- Ma trận phím đối chiếu với [solderparty/i2c_puppet](https://github.com/solderparty/i2c_puppet) (MIT).
- Lấy cảm hứng từ [HackberryPi 5](https://github.com/ZitaoTech/HackberryPi5) và các máy Pi cầm tay khác.
- Board vẽ bằng [EasyEDA Pro](https://pro.easyeda.com), vỏ vẽ bằng [CadQuery](https://github.com/CadQuery/cadquery).

## Giấy phép

[MIT](LICENSE). Linh kiện thư viện và mô hình 3D của bên khác vẫn theo điều khoản riêng của họ.

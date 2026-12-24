# Đặt mạch và mua linh kiện

Board này chưa được đặt sản xuất lần nào. Lần đầu nên đặt số lượng ít nhất, hàn một board, đo hết [bringup.md](bringup.md) rồi mới làm tiếp.

## 1. Thông số khi đặt PCB ở JLCPCB

| Mục | Chọn | Ghi chú |
|---|---|---|
| File | [`hardware/CyberdeckHAT_gerber.zip`](../hardware/CyberdeckHAT_gerber.zip) | danh sách mua: [`hardware/bom.csv`](../hardware/bom.csv) |
| Kích thước, số lớp | 86 × 137 mm, 4 lớp | lấy theo Gerber |
| Độ dày | 1.6 mm | |
| Đồng | ngoài 1 oz, trong 0.5 oz | mặc định của JLC; các phép tính dòng và nhiệt dựa trên mức này |
| Stackup | **JLC04161H-3313** | trở kháng USB và DPI tính theo stackup này. "Impedance control" để No nếu có phí |
| Via | lỗ 0.2 mm, pad 0.45 mm | mức nhỏ nhất không tính thêm tiền; xem lại giá ở bước báo giá |
| Màu sơn phủ | **xanh lá** | U16 và J1 có cầu sơn phủ 0.10 mm giữa hai chân. Màu khác cần khe rộng hơn, cầu có thể mất và dễ dính thiếc |
| Bề mặt | mẫu thử: HASL không chì. Bản để bán: **ENIG** | ENIG phẳng hơn, dễ hàn J10 (0.4 mm) và U16; đắt hơn |
| Via covering | tented | không cần bịt nhựa |
| Mark on PCB | Order Number (Specify Position) | JLC in mã đơn vào chỗ chữ `JLCJLCJLCJLC` ở mặt sau. Tên mục có thể khác, xem lúc đặt |
| Stencil | **0.10 mm**, chỉ mặt dưới | ghi chú: "J10 apertures 0.30 x 0.23, outer edge kept; no apertures for C57, C184, R5" |
| Lắp ráp (PCBA) | không | board này thiết kế để tự hàn |
| UL Marking | mẫu thử: không. Bản để bán: **có** | phòng thử nghiệm cần FR-4 có số UL, hạng V-0. Xem giá ở bước báo giá |

Ghi chú gửi nhà máy (dán vào ô remark): `Keep solder mask dams at J1 and U16. J1 plated slots 2 x (0.8 x 1.2) and 2 x (0.8 x 1.5) mm: as designed. Two 1.7 mm holes at the keyboard are non-plated, remove copper.`

- J1 có bốn lỗ dài mạ cho chân vỏ USB-C, ngắn hơn tỉ lệ 2:1 mà JLC khuyên, nên họ có thể hỏi lại: trả lời "as designed".
- Cầu sơn phủ giữa các chân J1 là 0.098 mm, sát mức 0.10 của JLC. Nếu họ báo bỏ cầu thì vẫn làm được, nhưng khi hàn J1 phải soi kỹ xem có dính chân không.

- L5 (Murata DLW21SN900SQ2L): tài liệu ghi "Do not use gilded pattern". Mẫu thử HASL thì không sao. Trước khi đặt bản ENIG để bán, hỏi Murata hoặc nhà phân phối xem lớp vàng mỏng của ENIG có được chấp nhận không.

## 2. Linh kiện còn ít hàng, mua sớm

Số trên LCSC ngày 23/12/2026, thay đổi từng ngày.

| Vị trí | Mã | Còn | Thay thế |
|---|---|---|---|
| U6 | C779411 TPS566235 | 136 | **chưa có mã cùng chân. Mua trước tiên, dư 1–2 con** |
| Q5 | C74384 AON7418 | 423 | C541715 AONR36366 (5,215 con), cùng chân. Hãng xếp AON7418 vào "không dùng cho thiết kế mới". Thử một con trước khi dùng cho cả lô |
| U20 | C353162 PCA9306DCUT | 382 | C33196 (mục 3) |
| J7 | C3250006 | 479 | — |
| J11 | C20182907 jack 3.5 mm | 545 | — |
| L1 | C920280 | 1,310 | Abracon ASPIAIG-F5030-2R2M-T (C6466439), LCSC chỉ còn 6 con nhưng nơi khác có bán |
| F1 | C207003 Littelfuse 10 A | 1,370 | — |

## 3. Mã thay thế khác

- **22 µF 25 V** (13 con): C86816 Murata. C45783 Samsung dùng được nếu có hàng lại. **Không dùng loại 16 V C98190** cho các vị trí này: ở 5 V nó mất phần lớn điện dung.
- **U20** PCA9306: C33196 (PCA9306DCUR, 25,657 con) là cùng chip, cùng vỏ. Sơ đồ vẫn ghi C353162 vì thư viện EasyEDA gán footprint khác cho C33196.
- **R17, R18**: chỉ dùng loại 0.1 % (C326733, C728592). Loại 1 % làm một số board không tự lên lại sau khi cắt quá áp.
- **F3**: C206991 (0.75 A) dùng tạm được, nhưng dập vọt áp kém hơn. Không thay bằng điện trở hoặc dây nối.

## 4. Không hàn

| Vị trí | Vì sao |
|---|---|
| **C184** | nằm trước mọi tầng cắt dòng của board; nứt là chập hai pin |
| **R5** | để trống thì phần cứng tự ngừng sạc ở khoảng 43 °C và 0 °C. Hàn vào là vẫn sạc khi pin đóng băng |
| C57 | chỗ trống dự phòng |
| J13 | header nạp SWD, chỉ gắn khi cần nạp, rồi tháo hoặc cắt thấp trước khi đặt pin |

Mua dư 10–20 % cho điện trở, tụ và IC nhỏ.

# Phân tích và thiết kế: Thẻ thành viên Highlands

## 1. Input / Output

  -----------------------------------------------------------------------
  Chức năng               Input                   Output
  ----------------------- ----------------------- -----------------------
  1\. Xem lịch sử         Danh sách hóa đơn       Danh sách hóa đơn, tổng
                                                  điểm và hạng

  2\. Thêm hóa đơn        Số tiền (số nguyên từ   Thông báo thêm thành
                          1.000 đến 5.000.000)    công và điểm mới

  3\. Đếm hóa đơn lớn     Ngưỡng (số nguyên       Số hóa đơn từ ngưỡng
                          dương)                  trở lên

  4\. Hóa đơn lớn nhất    Danh sách hóa đơn       Giá trị hóa đơn lớn
                                                  nhất

  5\. Thoát               Lựa chọn 5              Lời chào kết thúc
  -----------------------------------------------------------------------

**Các trường hợp đặc biệt:** - Danh sách rỗng: tổng điểm bằng 0, số hóa
đơn lớn bằng 0, hóa đơn lớn nhất trả về `None`. - Hóa đơn dưới 10.000đ:
được 0 điểm. - Số tiền không hợp lệ:
`Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`. - Ngưỡng không
hợp lệ: `Lỗi: Ngưỡng phải là số nguyên dương`. - Menu không hợp lệ:
`Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

1.  Khởi tạo danh sách hóa đơn ban đầu.
2.  Hiển thị menu và nhận lựa chọn.
3.  Xử lý chức năng tương ứng:
    -   Chọn 1: Hiển thị lịch sử, tính tổng điểm và hạng thành viên.
    -   Chọn 2: Kiểm tra số tiền, nếu hợp lệ thì thêm vào cuối danh
        sách.
    -   Chọn 3: Kiểm tra ngưỡng và đếm hóa đơn đạt yêu cầu.
    -   Chọn 4: Tìm hóa đơn lớn nhất, nếu danh sách rỗng thì thông báo
        chưa có hóa đơn.
    -   Chọn 5: In lời chào và kết thúc chương trình.
4.  Nếu nhập sai dữ liệu, thông báo lỗi và quay lại menu.
5.  Lặp lại cho đến khi người dùng chọn 5.

## 3. Ba hàm đệ quy

  -----------------------------------------------------------------------
  Hàm               Trường hợp cơ sở  Bước đệ quy       Vì sao dừng
  ----------------- ----------------- ----------------- -----------------
  `total_points`    Danh sách rỗng    Điểm phần tử      Mỗi lần bỏ đi một
                    trả về 0          đầu + tổng điểm   phần tử
                                      phần còn lại      

  `count_big`       Danh sách rỗng    Kiểm tra phần tử  Danh sách ngày
                    trả về 0          đầu rồi cộng kết  càng ngắn
                                      quả phần còn lại  

  `largest`         Danh sách rỗng    So sánh phần tử   Mỗi lần bỏ đi một
                    trả về `None`,    đầu với kết quả   phần tử
                    một phần tử trả   lớn nhất của phần 
                    về chính nó       còn lại           
  -----------------------------------------------------------------------

**Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:**

``` text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm
```

## 4. Hội viên có 5.000 hóa đơn

Các hàm đệ quy sẽ tạo ra khoảng 5.001 mức gọi hàm (tính cả trường hợp cơ
sở). Điều này có thể vượt giới hạn đệ quy mặc định của Python (thường
khoảng 1.000 mức), dẫn đến lỗi `RecursionError`.

Vì vậy, đệ quy phù hợp để luyện tư duy với danh sách nhỏ, nhưng với dữ
liệu lớn nên cân nhắc sử dụng vòng lặp hoặc phương pháp khác.

""" 
1. Sau khi chạy:
delivery_orders.insert(0, "GE000")

Danh sách sẽ thành:
['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004']

Vì insert(0, value) chèn phần tử vào đầu danh sách và đẩy các phần tử phía sau sang phải


2. Dòng sau sửa sai đơn hàng cần cập nhật:
delivery_orders[1] = "GE002-UPDATED"

Vì sau khi chèn "GE000" vào đầu danh sách thì vị trí các phần tử đã thay đổi, index 1 lúc này là "GE001", không còn là "GE002"


3. Sau khi chèn "GE000", "GE002" nằm ở: index = 2

4. Dòng gây lỗi: delivery_orders.remove(3)
-> Vì remove() xóa theo giá trị, không xóa theo vị trí. Trong danh sách không có phần tử nào bằng 3 nên Python báo lỗi

5. remove() xóa phần tử theo giá trị

6. Muốn xóa "GE003-CANCEL" cần viết delivery_orders.remove("GE003-CANCEL")

7. pop() có tác dụng:
- Xóa phần tử khỏi danh sách
- Trả về phần tử vừa bị xóa

8. Chương trình lỗi khi in transferred_order vì biến transferred_order chưa được tạo do chưa lưu giá trị trả về từ pop()

9. Muốn lưu đơn hàng vừa lấy ra bằng pop() cần viết transferred_order = delivery_orders.pop()
 """

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
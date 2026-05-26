# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[1] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove(3)

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)


# Sau khi chạy dòng lệnh dưới đây, danh sách delivery_orders thay đổi như thế nào?
# delivery_orders.insert(0, "GE000")
# Sau khi thêm vào dòng lệnh này thì số lượng phần tử trong list tăng lên và chỉ số index sẽ thay đổi 

# # Vì sao dòng sau sửa sai đơn hàng cần cập nhật?
# # delivery_orders[1] = "GE002-UPDATED"
# sửa sai đơn hàng cập nhật là do khi ta thêm mới vào vị trí đầu một giá trị thì chỉ số index đã bị thay đổi lại , vị tríw của GE002 là index = 2 
# Vì sao dòng sau gây lỗi?
# delivery_orders.remove(3)
# Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
# Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
# Phương thức pop() có tác dụng gì?
# Vì sao chương trình báo lỗi khi in biến transferred_order?

# vì remove là sẽ xóa về mặt giá trị nên muốn xóa giá trị nào thì phải truyền vào giá trị đó mà bài làm lại cho nhập vào số 3 trong list không có giá trị đó nên sẽ báo lỗi 

# phương thức remove là để xóa theo giá trị chứ không theo index 
# muốn xóa đơn hàng thì ta cần phải truyền giá trị đó vào remove() để xóa giá trị ấy đi 
# phương thúcw pop() cs tác dụng là xóa theo index 
# chương trình báo lỗi khi  in biến vì  biến chưa được khai báo 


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
transferred_order = delivery_orders.pop(len(delivery_orders) - 1)

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)  


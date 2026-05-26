# chạy express_orders.insert(0, "GE100-FAST") sẽ đẩy các dữ liệu về sau và chèn lệnh này lên đầu tiên ở vị trí index 0 
# express_orders[1] = "GE102-UPDATED" sửa nhầm vì khi insert trước đó đã đẩy dữ liệu muốn sửa sang vị trí 2 ko còn là 1 nữa
# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index 2
# express_orders.pop(3) ko xoá đúng vì pop đang xoá theo index
# dùng remove là express_orders.remove("GE103-CANCEL")
# Phương thức pop() không truyền index sẽ lấy phần tử ở cuối cùng
# dòng current_order = express_orders.pop() lấy sai đơn giao vì ko truyền vào vị trí hàng cần giao
# current_order = express_orders.pop(0)
# sửa:
# express_orders[1] -> express_orders[2]
# express_orders.pop(3) -> remove("GE103-CANCEL")
# express_orders.pop() -> pop(0)


express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
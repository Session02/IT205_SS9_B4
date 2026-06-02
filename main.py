order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print (f""" 
    ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
    1. Hiển thị danh sách đơn hàng
    2. Cập nhật danh sách đơn hàng
    3. Thống kê đơn hàng theo trạng thái
    4. Thoát chương trình """)

    choice = int(input("Nhập lựa chọn: "))
    
    match choice:
        case 1:
            if order_list == []:
                print ("Danh sách đơn hàng hiện đang trống.")
            else:
                print ("Danh sách đơn hàng hiện tại:")
                for i, value in enumerate (order_list):
                    print (f"{i + 1}. {value}")

        case 2:
            while True:
                print (f""" 
            ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
            1. Thêm đơn hàng mới
            2. Sửa đơn hàng theo vị trí
            3. Xóa đơn hàng theo vị trí
            4. Quay lại menu chính """)
                
                mini_choice = int(input("Nhập lựa chọn: "))
                match mini_choice:
                    case 1:
                        id_pro = input ("Nhập mã đơn hàng: ")
                        status_pro = input ("Nhập trạng thái đơn hàng: ")
                        final_pro = id_pro.strip().upper() + " - " + status_pro.strip().upper()
                        order_list.append(final_pro)
                        print ("Đã thêm thành công")
                    
                    case 2:
                        input_id = input ("Nhập vị trí đơn hàng để sửa: ").strip()
                        while input_id.isdigit() == False:
                            input_id = input ("Vị trí không hợp lệ! Nhập lại: ").strip()
                        id_after = int(input_id) - 1

                        if id_after < 0 or id_after >= len(order_list):
                            print ("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            new_id = input ("Nhập mã đơn hàng mới: ")
                            new_status = input ("Nhập trang thái mới: ")
                            order_list[id_after] = new_id.strip().upper() + " - " + new_status.strip().upper()
                            print("Đã cập nhật đơn hàng thành công!")
                    
                    case 3:
                        del_input = input ("Nhập vị trí đơn hàng để sửa: ").strip()
                        while del_input.isdigit() == False:
                            del_input = input ("Vị trí không hợp lệ! Nhập lại: ").strip()
                        del_input_after = int(del_input) - 1

                        if del_input_after < 0 or del_input_after >= len(order_list):
                            print ("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            order_list.pop(del_input_after)
                            print ("Xóa thành công!")

                    case 4:
                        print ("Quay lại menu chính.")
                        break

        case 3:
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0

            for order in order_list:
                    status = order.split(" - ")[1].strip().upper()                    
                    if status == "PENDING":
                        pending_count += 1
                    elif status == "DELIVERING":
                        delivering_count += 1
                    elif status == "COMPLETED":
                        completed_count += 1
                    elif status == "CANCELLED":
                        cancelled_count += 1

            print(f"PENDING: {pending_count}")
            print(f"DELIVERING: {delivering_count}")
            print(f"COMPLETED: {completed_count}")
            print(f"CANCELLED: {cancelled_count}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        case 4:
            print ("Thoát chương trình")
            break

        case _:
            print
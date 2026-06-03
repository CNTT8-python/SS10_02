orders_db = {}


def show_menu():
    print("\n=============================================")
    print("|   HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS  |")
    print("=============================================")
    print("| 1. Tạo đơn hàng mới                       |")
    print("| 2. Xem thông tin chi tiết đơn hàng        |")
    print("| 3. Cập nhật trạng thái đơn hàng           |")
    print("| 4. Xóa đơn hàng khỏi hệ thống             |")
    print("| 5. Thoát chương trình                     |")
    print("=============================================")


def create_order():
    print("\n--- CHỨC NĂNG 1: TẠO ĐƠN HÀNG MỚI ---")
    order_id = input("- Nhập mã đơn hàng (ví dụ: GE001): ").strip().upper()

    if not order_id:
        print("\n[LỖI] Mã đơn hàng không được để trống!")
        return

    if order_id in orders_db:
        print(f"\n[LỖI] Mã đơn hàng '{order_id}' đã tồn tại trên hệ thống!")
        return

    sender = input("- Nhập tên người gửi: ").strip().title()
    receiver = input("- Nhập tên người nhận: ").strip().title()
    
    raw_price = input("- Nhập cước phí vận chuyển (VNĐ): ").strip()
    if not raw_price.isdigit():
        print("\n[LỖI] Cước phí vận chuyển phải là một số nguyên dương hợp lệ!")
        return
    price = int(raw_price)

    orders_db[order_id] = {
        "sender": sender,
        "receiver": receiver,
        "price": price,
        "status": "Chờ tài xế xác nhận"
    }
    print(f"\n[THÀNH CÔNG] Đã tạo đơn hàng '{order_id}' thành công.")


def view_order_details():
    print("\n--- CHỨC NĂNG 2: XEM CHI TIẾT ĐƠN HÀNG ---")
    order_id = input("- Nhập mã đơn hàng cần kiểm tra: ").strip().upper()

    if order_id not in orders_db:
        print(f"\n[LỖI] Không tìm thấy mã đơn hàng '{order_id}' trên hệ thống!")
        return

    order = orders_db[order_id]
    print("\n" + "-" * 40)
    print(f" CHI TIẾT ĐƠN HÀNG: {order_id}")
    print("-" * 40)
    print(f" - Người gửi    : {order['sender']}")
    print(f" - Người nhận   : {order['receiver']}")
    print(f" - Cước phí     : {order['price']:,} VNĐ")
    print(f" - Trạng thái   : {order['status']}")
    print("-" * 40)


def update_order_status():
    print("\n--- CHỨC NĂNG 3: CẬP NHẬT TRẠNG THÁI ĐƠN HÀNG ---")
    order_id = input("- Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    if order_id not in orders_db:
        print(f"\n[LỖI] Không tìm thấy mã đơn hàng '{order_id}' trên hệ thống!")
        return

    print("\nChọn trạng thái mới:")
    print("1. Đang lấy hàng")
    print("2. Đang giao hàng")
    print("3. Giao hàng thành công")
    print("4. Đã hủy")
    
    status_choice = input("> Chọn (1-4): ").strip()

    if status_choice == "1":
        new_status = "Đang lấy hàng"
    elif status_choice == "2":
        new_status = "Đang giao hàng"
    elif status_choice == "3":
        new_status = "Giao hàng thành công"
    elif status_choice == "4":
        new_status = "Đã hủy"
    else:
        print("\n[LỖI] Lựa chọn trạng thái không hợp lệ!")
        return

    orders_db[order_id]["status"] = new_status
    print(f"\n[THÀNH CÔNG] Đơn hàng '{order_id}' đã chuyển sang trạng thái: {new_status}")


def delete_order():
    print("\n--- CHỨC NĂNG 4: XÓA ĐƠN HÀNG ---")
    order_id = input("- Nhập mã đơn hàng muốn xóa: ").strip().upper()

    if order_id not in orders_db:
        print(f"\n[LỖI] Không tìm thấy mã đơn hàng '{order_id}' trên hệ thống!")
        return

    confirm = input(f"Bạn có chắc chắn muốn xóa đơn hàng '{order_id}'? (Y/N): ").strip().upper()
    if confirm == "Y":
        del orders_db[order_id]
        print(f"\n[THÀNH CÔNG] Đã xóa hoàn toàn đơn hàng '{order_id}' khỏi hệ thống.")
    else:
        print("\n[HỦY BỎ] Thao tác xóa đơn hàng đã dừng lại.")


def run_app():
    while True:
        show_menu()
        choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

        if choice not in ["1", "2", "3", "4", "5"]:
            print("\n[LỖI] Lựa chọn không hợp lệ. Vui lòng nhập lại số từ 1 đến 5!")
            continue

        if choice == "1":
            create_order()
        elif choice == "2":
            view_order_details()
        elif choice == "3":
            update_order_status()
        elif choice == "4":
            delete_order()
        elif choice == "5":
            print("\nThoát chương trình quản lý đơn hàng Grab Express.")
            break


if __name__ == "__main__":
    run_app()
    
    
    
    
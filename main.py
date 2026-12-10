"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")
            sub_choice = input("Chọn cách xem: ").strip()
            if sub_choice == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif sub_choice == "2":
                start_input = input("Từ vị trí: ")
                try:
                    page_rows = page(customers, start_input)
                    for pos_value, customer_code in page_rows:
                        print(f"{pos_value}. {customer_code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "2":
            code_input = input("Mã khách: ")
            try:
                added_code, pos_value = deposit(customers, code_input)
                print(f"Đã nhận cọc của {added_code}, vị trí {pos_value}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code_input = input("Mã khách: ")
            pos_input = input("Vị trí chèn: ")
            try:
                added_code, pos_value = prioritize(customers, code_input, pos_input)
                print(f"Đã chèn {added_code} vào vị trí {pos_value}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            pos_input = input("Vị trí hủy: ")
            try:
                removed_code, pos_value = cancel_at(customers, pos_input)
                print(f"Đã hủy suất của {removed_code} (vị trí {pos_value}).")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def find_customer(customers, code):
    """Tìm hộ theo mã khách hàng (không phân biệt hoa thường)."""
    target_code = code.strip().upper()
    for customer in customers:
        if customer[0] == target_code:
            return customer
    return None


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    sub_choice = input("Chọn cách xem: ").strip()
    if sub_choice == "1":
        for customer in customers:
            kwh = usage(customer)
            amount = bill(kwh, TIERS)
            print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(amount)}")
    elif sub_choice == "2":
        raw_code = input("Mã khách hàng: ")
        customer_code = raw_code.strip().upper()
        customer = find_customer(customers, customer_code)
        if customer is None:
            print(f"Lỗi: Không có khách hàng {customer_code}")
            return
        details = breakdown(usage(customer), TIERS)
        if not details:
            print("Tháng này không dùng điện.")
        else:
            for level, tier_kwh, tier_cost in details:
                print(f"Bậc {level}: {tier_kwh} kWh = {money(tier_cost)}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(customers)
        elif choice == "2":
            code = input("Mã khách hàng: ")
            reading_text = input("Chỉ số mới: ")
            try:
                customer = update_reading(customers, code, reading_text)
                kwh = usage(customer)
                amount = bill(kwh, TIERS)
                print(f"Đã ghi {customer[0]}: {kwh} kWh, {money(amount)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            total_amount = total_bill(customers, TIERS)
            print(f"Tổng tiền điện cả tổ: {money(total_amount)}")
        elif choice == "4":
            top_customer = top_user(customers)
            if top_customer is None:
                print("Chưa có hộ khách hàng nào.")
            else:
                print(f"Dùng nhiều nhất: {top_customer[0]} - {top_customer[1]} ({usage(top_customer)} kWh)")
        elif choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

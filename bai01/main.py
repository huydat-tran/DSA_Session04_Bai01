"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee."""

from tich_diem import (
    make_bills,
    money,
    total_points,
    count_big,
    largest,
    add_bill,
    tier,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Hiển thị lịch sử hóa đơn và điểm thành viên."""

    if not bills:
        print("Chưa có hóa đơn nào.")
    else:
        print("\n===== LỊCH SỬ HÓA ĐƠN =====")

        for index, bill in enumerate(bills, start=1):
            print(f"{index}. {money(bill)}")

    points = total_points(bills)
    member_tier = tier(points)

    print(f"\nĐiểm: {points} - Hạng: {member_tier}")


def count_menu(bills):
    """Đếm hóa đơn từ ngưỡng trở lên."""

    try:
        threshold = int(input("Nhập ngưỡng tiền: ").strip())

        if threshold <= 0:
            print("Lỗi: Ngưỡng phải là số nguyên dương")
            return

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    result = count_big(bills, threshold)

    print(f"Có {result} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu chính."""

    bills = make_bills()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_history(bills)

            case "2":
                amount_text = input("Nhập số tiền hóa đơn: ")

                try:
                    amount = add_bill(bills, amount_text)
                    points = total_points(bills)

                    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {points}.")

                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                count_menu(bills)

            case "4":
                result = largest(bills)

                match result:
                    case None:
                        print("Chưa có hóa đơn nào.")

                    case _:
                        print(f"Hóa đơn lớn nhất: {money(result)}")

            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

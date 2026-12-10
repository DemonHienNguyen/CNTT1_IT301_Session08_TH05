"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    while True:
        show_menu()
        try:
            choice = int(input("Chọn chức năng (1-5): ").strip())
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue 
        match choice:
            case 1:
                k_text = input("Số thông báo: ").strip()
                try:
                    notices = latest(feed, k_text)
                    for i, text in enumerate(notices, start=1):
                        print(f"{i}. {text}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case 2:
                text = input("Nội dung: ").strip()
                try:
                    clean_text = push(feed, text)
                    print(f"Đã thêm. Có {feed.size} thông báo.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            
            case 3:
                i_text = input("Thứ tự: ").strip()
                try:
                    print(notice_at(feed, i_text))
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case 4:
                print("1. Thêm n phần tử vào đầu")
                print("2. Đọc 200 vị trí rải đều")
                print("3. Quay lại")
                try:
                    sub_choice = int(input("Chọn phép đo (1-3): ").strip())
                except ValueError:
                    print("Lựa chọn không hợp lệ.")
                    continue 
                match sub_choice:
                    case 1:
                        print("n | list (ms) | danh sách liên kết (ms)")
                        for n, list_ms, feed_ms in bench_front(FRONT_SIZES):
                            print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")
                    case 2:
                        print("n | list (ms) | danh sách liên kết (ms)")
                        for n, list_ms, feed_ms in bench_index(INDEX_SIZES):
                            print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")
                    case 3:
                        break
                    case _:
                        print("Lựa chọn không hợp lệ.")
            case 5:
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

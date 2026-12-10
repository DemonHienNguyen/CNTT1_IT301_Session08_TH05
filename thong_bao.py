"""Nghiệp vụ bảng thông báo đơn hàng của ứng dụng Tiki.

Thông báo mới nhất đứng đầu. Bảng thông báo là danh sách liên kết đơn có head và size. Không dùng list Python để lưu bảng.
Các hàm đo so sánh với list Python bằng timeit.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0
        
    def add_first(self, value):
        """Thêm value trước head, tăng size."""
        new_node =Node(value)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
        # raise NotImplementedError

    def get(self, index: int):
        """Giá trị ở chỉ số index (0 là head); ngoài 0..size-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.size:
            raise IndexError("Chỉ số ngoài phạm vi")
        cur = self.head
        for _ in range(index):
            cur = cur.next
        if cur is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return cur.value


def make_feed():
    """Có sẵn. Bảng mẫu: thêm lần lượt 5 thông báo, thông báo thêm sau cùng đứng đầu."""
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed: NoticeFeed, text: str):
    """Thêm thông báo mới (bỏ khoảng trắng hai đầu, 1 đến 60 ký tự, sai báo ValueError("Thông báo phải có từ 1 đến 60 ký tự")).
    Trả về nội dung đã thêm."""
    clean_text = text.strip()
    if not 1 <= len(clean_text) <= 60:
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(clean_text)
    return clean_text


def parse_count(text, low, high, message):
    """Có sẵn. Số nguyên trong [low, high], sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed: NoticeFeed, k_text: str):
    """k thông báo mới nhất (k là số nguyên dương; k lớn hơn size thì lấy tất cả) dưới dạng list, duyệt một lần từ head.
    k sai báo ValueError("Số thông báo phải là số nguyên dương")."""
    try:
        k_value = int(k_text)
    except ValueError:
        raise ValueError("Số thông báo phải là số nguyên dương")
    if k_value <= 0:
        raise ValueError("Số thông báo phải là số nguyên dương")
    cur = feed.head
    count = min(k_value, feed.size)
    part = []
    for _ in range(count):
        part.append(cur.value)
        cur = cur.next
    return part


def notice_at(feed: NoticeFeed, i_text: str):
    """Thông báo thứ i (đếm từ 1, mới nhất là 1); ngoài 1..size báo ValueError("Thứ tự phải từ 1 đến <size>")."""
    cur = feed.head
    try:
        k_value = int(i_text)
    except ValueError:
        raise ValueError(f"Thứ tự phải từ 1 đến {feed.size}")
    if k_value <= 0 or k_value > feed.size:
        raise ValueError(f"Thứ tự phải từ 1 đến {feed.size}")
    for _ in range(k_value - 1):
        cur = cur.next
    return cur.value


def bench_front(sizes, number=1):
    """Với từng n: thời gian (ms) thêm n thông báo vào đầu một list rỗng bằng insert(0, ...) và vào một NoticeFeed rỗng.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    
    for n in sizes:
        items = []
        feed = NoticeFeed()
        list_time = timeit.timeit(
            lambda: [items.insert(0, i) for i in range(n)],
            number=number,
        ) * 1000 / number

        feed_time = timeit.timeit(
            lambda: [feed.add_first(i) for i in range(n)],
            globals={"n": n, "NoticeFeed": NoticeFeed},
            number=number,
        ) * 1000 / number
        rows.append((n, list_time, feed_time))
    return rows
    


def bench_index(sizes, probes=200, number=1):
    """Với từng n: dựng list và NoticeFeed n phần tử (không tính giờ), rồi đo (ms) đọc probes vị trí rải đều 0..n-1
    bằng items[i] và bằng feed.get(i). Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    for n in sizes:
        items = list(range(n))
        feed = NoticeFeed()
        for i in range(n - 1, -1, -1):
            feed.add_first(i)

        positions = [n * i // probes for i in range(probes)]
        list_time = timeit.timeit(
            lambda: [items[i] for i in positions],
            number=number,
        ) * 1000 / number

        feed_time = timeit.timeit(
            lambda: [feed.get(i) for i in positions],
            number=number,
        ) * 1000 / number
        rows.append((n, list_time, feed_time))
    return rows

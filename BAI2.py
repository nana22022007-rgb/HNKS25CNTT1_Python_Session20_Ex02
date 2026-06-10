"""
Câu 1: Vì sao lỗi IndexError: tuple index out of range?
Levi có đủ 3 phần tử: ("Levi", 120, 2500) nên p[2] tồn tại.
SofM chỉ có 2 phần tử: ("SofM", 150).
Khi truy cập p[2], Python không tìm thấy phần tử thứ 3 nên báo lỗi:
IndexError: tuple index out of range

Câu 2: Nếu sửa SofM thành ("SofM", 150, 2800) thì Optimus gặp lỗi gì?
Dữ liệu:
("Optimus", 100, "N/A")
Dòng lỗi:
int(r)
Tương đương:
int("N/A")
Không thể chuyển "N/A" thành số nguyên nên Python báo:
ValueError

Câu 3: Lệnh print("Đang xử lý:", p) giúp gì khi Debug?
Giúp biết chương trình đang xử lý bản ghi nào trước khi bị lỗi.
Ví dụ:
Đang xử lý: ('Levi', 120, 2500)
Đang xử lý: ('SofM', 150)
Nhìn vào đó sẽ biết lỗi xảy ra ở dữ liệu của SofM.

Câu 4: Đổi tên biến theo Clean Code

Tên cũ	Tên mới
ds	player_records
p	record
t	name
m	matches
r	mmr
b	bonus
"""

# Dữ liệu từ API
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:
        try:
            name = record[0]
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)

            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            name = record[0]
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


process_bonus(player_records)
# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
players = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("ShowMaker", "15", "0", "10"),
    # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
    ("Chovy", "12", "ba", "5")
]


# tách riêng hàm tính toán
def calculate_kda(kills: int, deadths: int, assists: int) -> float:

    try:
        return (int(kills) + int(assists)) / int(deadths)
    except ZeroDivisionError:
        return (int(kills) + int(assists))
    except ValueError:
        return None


# Hàm xử lý dồn cục, đặt tên biến kém


def display_players_rank(players: list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in players:
        player_name = player[0]
        kills = player[1]
        deadths = player[2]
        assists = player[3]

        # Ép kiểu và tính toán trực tiếp
        kda = calculate_kda(kills, deadths, assists)
        print("Tuyển thủ", player_name, "có chỉ số KDA là:", kda)


# Chạy hệ thống
display_players_rank(players)

# (1) Phân tích lỗi (Code Review) Hãy trả lời các câu hỏi sau:
# Giải thích chi tiết tại sao chương trình lại in ra dòng chữ ZeroDivisionError: division by zero?: vì trong python 1 số không được chia với 0 nên phải xử lí lỗi đó
# Nếu chúng ta tạm xóa ShowMaker khỏi danh sách, thì khi xử lý đến Chovy, màn hình Console sẽ in ra thông báo lỗi (Exception) tên là gì? Vì sao?: lỗi tên là valueError , vì 1 chuỗi không thể tính toán được với một số

# Đánh giá về cách đặt tên biến ds, x, n, k, d, a. Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành gì để code tự giải thích được ý nghĩa của nó (Self-documenting code)?: đổi tên như trên bài em đã đổi ạ

# Đánh giá về cách đặt tên biến ds, x, n, k, d, a. Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành gì để code tự giải thích được ý nghĩa của nó (Self-documenting code)?: tránh việc vi phạm nguyên tắc 1 hàm chỉ nên thực hiện đúng 1 chức năng
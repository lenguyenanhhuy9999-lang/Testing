# 1. Đường dẫn đến file
file_path = 'EPL_2018_2019.csv'

# 2. Mở file ở chế độ đọc ('r')
# encoding='utf-8' giúp đọc đúng các ký tự đặc biệt nếu có
with open(file_path, 'r', encoding='utf-8') as f:
    # 3. Đọc toàn bộ các dòng vào một danh sách (List)
    lines = f.readlines()

    # Dòng đầu tiên là tiêu đề (Header), ta có thể lấy ra để xem (hoặc bỏ qua)
    header = lines[0].strip()
    print("Tiêu đề các cột:", header)

    # Dữ liệu thực tế bắt đầu từ dòng thứ 2 (index 1) đến hết
    data_lines = lines[1:]

    # 4. Duyệt qua từng dòng dữ liệu để xử lý
    for line in data_lines:
        # 5. Làm sạch ký tự xuống dòng (\n) và tách dấu phẩy
        # .strip() loại bỏ khoảng trắng/xuống dòng ở đầu đuôi
        # .split(',') cắt chuỗi thành list dựa trên dấu phẩy
        row = line.strip().split(',')

        # --- PHẦN XỬ LÝ DỮ LIỆU (Tùy đề bài yêu cầu) ---

        # Lưu ý: Khi dùng split, số liệu vẫn là dạng CHUỖI (String).
        # Muốn tính toán cộng trừ nhân chia, phải ép kiểu sang số nguyên (int) hoặc số thực (float).

        # Ví dụ: Lấy tên đội nhà (Cột index 4) và số bàn thắng (Cột index 12)
        home_team = row[4]
        away_team = row[5]

        # Kiểm tra xem dữ liệu bàn thắng có rỗng không trước khi chuyển sang số
        if row[12] != '' and row[13] != '':
            home_goals = int(row[12])  # Chuyển chuỗi sang số nguyên
            away_goals = int(row[13])

            # Gợi ý logic: Ví dụ in ra các trận mà đội nhà thắng
            if home_goals > away_goals:
                print(f"Đội {home_team} thắng {away_team} với tỉ số {home_goals}-{away_goals}")

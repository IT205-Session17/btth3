# Phân Tích Và Thiết Kế Giải Pháp
# 1. Phân biệt Combinations (Tổ hợp) và Permutations (Chỉnh hợp)
# itertools.combinations (Tổ hợp): Trích xuất ra các tập hợp con gồm $k$ phần tử từ một tập hợp $n$ phần tử ban đầu mà không màng đến thứ tự sắp xếp của các phần tử. Điều này đồng nghĩa với việc cặp ('T1', 'BLG') và ('BLG', 'T1') được hệ thống coi là một kết quả duy nhất.
# itertools.permutations (Chỉnh hợp): Trích xuất ra các tập hợp con nhưng có tính đến thứ tự sắp xếp. Tập hợp ('T1', 'BLG') và ('BLG', 'T1') được ghi nhận là hai kết quả hoàn toàn riêng biệt.
# 2. Luồng thuật toán sinh mã ID và cơ chế bù số 0 ({:02d})
# Khi duyệt qua danh sách các trận đấu bằng hàm tích hợp sẵn enumerate(..., start=1), hệ thống sẽ có số thứ tự tăng dần của các trận đấu dưới dạng số nguyên (1, 2, 3...).
# để tự động điền số 0 vào trước các số có một chữ số nhằm đồng bộ hóa cấu trúc độ dài của Match ID (ví dụ: số 1 biến thành chuỗi "01", số 2 biến thành chuỗi "02"), ta sử dụng bộ định dạng chuỗi (Format Specifier) thông qua cú pháp F-String: {idx:02d}.


import itertools

def get_validate_input(prompt: str) -> str:
    """Yêu cầu nhập dữ liệu từ dòng lệnh và chặn không cho để trống."""
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được để trống! Nhập lại")
            continue
        return user_input

def display_menu():
    print("\n ESPORTS MATCHMAKER ")
    print("1. Nhập danh sách Đội tuyển\n" +
          "2. Tạo lịch thi đấu (Combinations)\n" +
          "3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)\n" +
          "4. Đóng hệ thống"
    )

def input_teams(teams):
    """Nhập chuỗi tên các đội, tách chuỗi, loại khoảng trắng, viết hoa và lọc trùng."""
    print("NHẬP DANH SÁCH")
    raw_input = get_validate_input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    processed_teams = [team.strip().upper() for team in raw_input.split(",") if team.strip()]
    
    unique_teams = []
    for team in processed_teams:
        if team not in unique_teams:
            unique_teams.append(team)
            
    teams.clear()
    for team in unique_teams:
        teams.append(team)
        
    print(f"Đã ghi nhận {len(teams)} đội: {teams}")
def generate_schedule(teams, schedule):
    """Tạo tất cả các cặp đấu vòng tròn một lượt không trùng lặp dùng itertools.combinations."""
    print("LỊCH THI ĐẤU VÒNG BẢNG")
    if len(teams) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
    pairs = list(itertools.combinations(teams, 2))
    schedule.clear()
    for pair in pairs:
        schedule.append(f"{pair[0]} vs {pair[1]}")
    for idx, match in enumerate(schedule, start=1):
        print(f"{idx}. {match}")
    print(f"Tổng số trận đấu: {len(schedule)} trận.")

def generate_match_ids(schedule):
    """Cắt chuỗi lấy 3 ký tự đầu, tự bù ký tự X và sinh Match ID an toàn."""
    print("MÃ TRẬN ĐẤU (MATCH ID)")
    if not schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
    for idx, match in enumerate(schedule, start=1):
        teams = match.split(" vs ")
        team_a = teams[0]
        team_b = teams[1]
        if idx < 10:
            str_idx = f"0{idx}"
        else:
            str_idx = str(idx)
        short_a = team_a[:3]
        part_a = short_a + "X" * (3 - len(short_a))
        
        short_b = team_b[:3]
        part_b = short_b + "X" * (3 - len(short_b))
        match_id = f"M{str_idx}-{part_a}-{part_b}"
        print(f"Trận {idx} ({match}) -> ID: {match_id}")

def main():
    teams_list = []
    match_schedule = []

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")
        
        match choice:
            case "1":
                input_teams(teams_list)
            case "2":
                generate_schedule(teams_list, match_schedule)
            case "3":
                generate_match_ids(match_schedule)
            case "4":
                print("Hệ thống đã đóng. Cảm ơn bạn đã sử dụng dịch vụ!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1-4!")

main()
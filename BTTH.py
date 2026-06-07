import json
players = []
LINE = "="*60
LINEWITHMINUS = "-"*60

def load_data_json(file_name = "data.json"):
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            student = json.load(f)
            return student
    except FileNotFoundError:
        print("Không tìm thấy file dữ liệu !")
        return []
def save_data_json(player_list, file_name = "data.json"):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(
            player_list,
            f,
            ensure_ascii=False,
            indent=4
        )
def check_is_list_empty(player_list):
    if len(player_list) == 0:
        return True
    return False 

def show_student_list(player_list):
    if( check_is_list_empty(player_list)):
        print("Danh sách cầu thủ trống !")
    else:
        print("-"*127)
        print(" DANH SÁCH CẦU THỦ ".center(127, "="))
        print(f"| {"MÃ CT":<10} | {"TÊN":<25} | {"SỐ TRẬN":<10} | {"BÀN THẮNG":<10} | {"KIENS TẠO":<10} | {"DIEM TT":<10} | {"DANH HIỆU":<30} |")
        print("-"*127)
        for sv in player_list:
            point, rank = caculate_point_and_rank(sv["ban_thang"], sv["kien_tao"])
            print(
                f"| {sv['ma_ct']:<10} | "
                f"{sv['ten_ct']:<25} | "
                f"{sv['so_tran']:<10} | "
                f"{sv['ban_thang']:<10} | "
                f"{sv['kien_tao']:<10} | "
                f"{sv['diem_thanh_tich']:<10} | "
                f"{rank:<30} |"
            )
        print("-"*127)
def check_point_under_zero(point):
    if(point < 0):
        return True
    return False 
def find_football_player_by_id(player_list, id_wanna_find):
    return next((i for i, value in enumerate(player_list) if (value["ma_ct"] == id_wanna_find) ), -1)

def find_football_player_by_id_or_name(player_list, input_wanna_find):
    return next((i for i, value in enumerate(player_list) if (value["ma_ct"] == input_wanna_find or input_wanna_find.lower() in value["ten_ct"].lower()) ), -1)

def caculate_point_and_rank(ban_thang, kien_tao):
    point_result = (ban_thang* 2) + kien_tao
    if(point_result > 40):
        rank_result = "Vàng"
    elif(point_result  > 20):
        rank_result = "Bạc"
    else:
        rank_result = "Đồng"
    return (point_result, rank_result)
def add_football_player(player_list):
    while True:
        id_player_to_add = input("Vui lòng nhập mã cầu thủ muốn THÊM: ").strip().upper()
        if(not id_player_to_add):
            print("Id không được để trống !")
            continue 
        if(find_football_player_by_id(player_list, id_player_to_add) != -1):
            print("Mã cầu thủ đã tồn tại !")
            continue 
        break 
    print("-"*112)
    print(" THÊM MỚI CẦU THỦ ".center(112, "="))
    while True:
        name_player = input("Vui lòng nhập tên của CẦU THỦ: ").strip().title()
        if(not name_player):
            print("Tên cầu thủ không được để trống !")
            continue 
        break 
    while True: 
        try:
            player_matches = int(input("Vui lòng số trận của cầu thủ: "))
        except:
            print("Lỗi ! Số trận không phù hợp với dữ liệu !")
            continue 
        if(check_point_under_zero(player_matches)):
            print("Số trận của cầu thủ phải lớn hơn hoặc bằng 0 !! ")
            continue 
        break
    while True: 
        try:
            player_goals = int(input("Vui lòng nhập bàn thắng của cầu thủ: "))
        except:
            print("Lỗi ! số bàn thắng không phù hợp với dữ liệu !")
            continue 
        if(check_point_under_zero(player_goals)):
            print("Số bàn thắng của cầu thủ phải lớn hơn hoặc bằng 0 !")
            continue 
        break
    while True: 
        try:
            player_assists = int(input("Vui lòng nhập số lần kiến tạo của cầu thủ: "))
        except:
            print("Lỗi ! Số điểm kiến tạo không phù hợp với dữ liệu !")
            continue 
        if(check_point_under_zero(player_assists)):
            print("Số bàn kiến tạo của cầu thủ phải lớn hơn hoặc bằng 0 !")
            continue 
        break
    points, rank_player = caculate_point_and_rank(player_goals, player_assists)
    player_list.append({
        "ma_ct": id_player_to_add,
        "ten_ct": name_player,
        "so_tran": player_matches,
        "ban_thang": player_goals,
        "kien_tao": player_assists,
        "diem_thanh_tich": points,
        "danh_hieu": rank_player
    })
    save_data_json(player_list)
    print(f"Đẫ thêm thành công cầu thủ mã {id_player_to_add}")
    
def update_player(player_list):
    while True:
        id_player_to_update = input("Vui lòng nhập mã cầu thủ muốn cập nhật: ").strip().upper()
        if(not id_player_to_update):
            print("Mã cầu thủ không được để trống !")
            continue 
        if(find_football_player_by_id(player_list, id_player_to_update) == -1):
            print("Mã cầu thủ không tồn tại !")
            continue 
        break 
    find_index = find_football_player_by_id(player_list, id_player_to_update)
    print("-"*112)
    print("Đã tìm thấy cầu thủ với thông tin cũ: ", player_list[find_index])
    print(" CẬP NHẬT CẦU THỦ ".center(112, "="))
    while True: 
        try:
            new_player_goals = int(input("Vui lòng nhập bàn thắng cầu thủ MỚI: "))
        except:
            print("Lỗi ! số bàn thắng không phù hợp với dữ liệu !")
            continue 
        if(check_point_under_zero(new_player_goals)):
            print("Số bàn thắng của cầu thủ phải lớn hơn hoặc bằng 0 !")
            continue 
        break
    while True: 
        try:
            new_player_assists = int(input("Vui lòng nhập số lần kiến tạo cầu thủ MỚI: "))
        except:
            print("Lỗi ! Số điểm kiến tạo không phù hợp với dữ liệu !")
            continue 
        if(check_point_under_zero(new_player_assists)):
            print("Số bàn kiến tạo của cầu thủ phải lớn hơn hoặc bằng 0 !")
            continue 
        break 
    new_point, new_player_rank = caculate_point_and_rank(new_player_goals, new_player_assists)
    player_list[find_index].update({
        "ban_thang": new_player_goals,
        "kien_tao": new_player_assists,
        "diem_thanh_tich": new_point,
        "danh_hieu": new_player_rank
    })
    save_data_json(player_list)
    print(f"Đã cập nhật điểm thành công cho CẦU THỦ: {id_player_to_update}")
def delete_player(player_list):
    while True:
        id_player_to_delete = input("Vui lòng nhập mã sinh viên muốn XÓA: ").strip().upper()
        if(not id_player_to_delete):
            print("Id không được để trống !")
            continue 
        if(find_football_player_by_id(player_list, id_player_to_delete) == -1):
            print("ID không tồn tại !")
            continue 
        break 
    find_index = find_football_player_by_id(player_list, id_player_to_delete)
    while True:
        yes_or_no = input(f"Bạn có chắc muốn xóa sinh viên {player_list[find_index]["ten_ct"]}? (y/n): ").lower().strip()
        if(not yes_or_no):
            print("Không được để trống !")
            continue 
        if(yes_or_no not in ["y", "n"]):
            print("chỉ được y - yes, n - no !")
            continue 
        break 
    if(yes_or_no == "y"):
        player_list.pop(find_index)
        print("Xóa sinh viên thành công !")
        save_data_json(player_list)
    else:
        print("Đã hủy thao tác xóa !")
    return 
def show_find_player_by_id(player_list):
    while True:
        id_player_to_find = input("Vui lòng nhập mã hoặc tên sinh viên muốn TÌM: ").strip().upper()
        if(not id_player_to_find):
            print("Id hoặc tên không được để trống !")
            continue 
        if(find_football_player_by_id_or_name(player_list, id_player_to_find) == -1):
            print("ID không tồn tại !")
            continue 
        break 
    print("-"*112)
    print(" DANH SÁCH TÌM KIẾM ".center(112, "="))
    print(f"| {"MÃ CT":<10} | {"TÊN":<25} | {"SỐ TRẬN":<10} | {"BÀN THẮNG":<10} | {"KIẾN TẠO":<10} | {"ĐIỂM TT":<10} | {"DANH HIỆU":<15} |")
    print("-"*112)
    for i, value in enumerate(player_list):
        if(value["ma_ct"] == id_player_to_find or id_player_to_find.lower() in value["ten_ct"].lower()):
            print(
                f"| {value['ma_ct']:<10} | "
                f"{value['ten_ct']:<25} | "
                f"{value['so_tran']:<10} | "
                f"{value['ban_thang']:<10} | "
                f"{value['kien_tao']:<10} | "
                f"{value['diem_thanh_tich']:<10} | "
                f"{value['danh_hieu']:<15} |"
            )
    print("-"*112)
def count_vang_bac_dong(student_list):
    count_gold = 0
    count_siver = 0
    count_copper = 0
    for item in student_list:
        if(item["danh_hieu"] == "Vàng"):
            count_gold += 1
        elif(item["danh_hieu"] == "Bạc"):
            count_siver += 1
        else:
            count_copper+=1
    return (count_gold, count_siver, count_copper)
def show_count_gold_siver_copper(player_list):
    vang, bac, dong = count_vang_bac_dong(player_list)
    print("-"*112)
    print(" THỐNG KÊ DANH HIỆU ".center(112, "="))
    print("-"*112)
    print(
        f"Số cầu thủ đạt danh hiệu Vàng: {vang} \n"
        f"Số cầu thủ đạt danh hiệu Bạc: {bac} \n"
        f"Số cầu thủ đạt danh hiệu Đồng: {dong}"
    )
    print("-"*112)
    
def sort_player(player_list):
    if(check_is_list_empty(player_list)):
        print("Danh sách CẦU THỦ trống !")
        return  
    print("\n==== SẮP XẾP DANH SÁCH ===")
    print("[1]. Điểm THÀNH TÍCH giảm dần")
    print("[2]. Bàn thắng giảm dần")
    try:
        choice =  int(input("Lựa chọn: "))
    except ValueError:
        print("Vui lòng nhập số !")
        return 
    match choice:
        case 1:
            player_list.sort(
                key=lambda sv: sv["diem_thanh_tich"],
                reverse=True
            )
            print("Đã sắp xếp theo điểm THÀNH TÍCH giảm dần!")
        case 2:
            player_list.sort(
                key=lambda sv: sv["ban_thang"],
                reverse = True
            )
            print("Đã sắp xếp bàn thắng giảm dần")
        case _:
            print("Lựa chọn không hợp lệ")
            return
    show_student_list(player_list)
def sumary_player(player_list):
    vang, bac, dong = count_vang_bac_dong(player_list)
    print("-"*112)
    print(" THỐNG KÊ DANH HIỆU ".center(112, "="))
    print("-"*112)
    print(
        f"Số cầu thủ đạt danh hiệu Vàng: {vang} \n"
        f"Số cầu thủ đạt danh hiệu Bạc: {bac} \n"
        f"Số cầu thủ đạt danh hiệu Đồng: {dong}"
    )
    print("-"*112)
def show_player_higest_lowest(player_list):
    max_dtb = max(sv["diem_thanh_tich"] for sv in player_list)
    min_đtb = min(sv["diem_thanh_tich"] for sv in player_list)
    highest = [
        sv for sv in player_list
        if sv["diem_thanh_tich"] == max_dtb
    ]
    lowest = [
        sv for sv in player_list
        if sv["diem_thanh_tich"] == min_đtb
    ]
    print("\n === CẦU THỦ CÓ ĐIỂM THÀNH TÍCH CAO NHẤT ===")
    
    for sv in highest:
        print(
            f"{sv['ma_ct']} - "
            f"{sv['ten_ct']} - "
        )

    print("\n===== CẦU THỦ CÓ ĐIỂM THÀNH TÍCH THẤP NHẤT =====")

    for sv in lowest:
        print(
            f"{sv['ma_ct']} - "
            f"{sv['ten_ct']} - "
        )

def show_menu():
    return int(input(
        f"{LINEWITHMINUS} \n"
        f"{" MENU QUẢN LÝ CẦU THỦ ".center(60, "=")} \n"
        f"{"[1]. Hiển thị danh sách cầu thủ".ljust(60, " ")} \n"
        f"{"[2]. Thêm mới cầu thủ".ljust(60, " ")} \n"
        f"{"[3]. Cập nhật thông tin cầu thủ".ljust(60, " ")} \n"
        f"{"[4]. Xóa cầu thủ".ljust(60, " ")} \n"
        f"{"[5]. Tìm kiếm cầu thủ".ljust(60, " ")} \n"
        f"{"[6]. Sắp xếp danh sách cầu thủ".ljust(60, " ")} \n"
        f"{"[7]. Thống kê cầu thủ theo danh hiệu".ljust(60, " ")} \n"
        f"{"[8]. Thống hê số lượng cầu thủ theo danh hiệu".ljust(60, " ")} \n"
        f"{"[9]. Hiển thị danh sách cầu thủ có nhiều danh hiệu và ít danh hiệu nhất".ljust(60, " ")} \n"
        f"{"[10]. Thoát chương trình".ljust(60, " ")} \n"
        f"{LINE} \n"
        f">>> Lựa chọn của bạn: "
        ))


def main():
    players = load_data_json()
    while True:
        try:
            choose =  show_menu()
            
        except:
            print("Chức năng không phù hợp với dữ liệu là số !")
            continue 
        match choose:
            case 1:
                print()
                show_student_list(players)
                print()
            case 2:
                print()
                add_football_player(players)
                
                print()
            case 3:
                print()
                update_player(players)
                print()
            case 4:
                print()
                delete_player(players)
                print()
            case 5:
                print()
                show_find_player_by_id(players)
                print()
            case 6:
                print()
                sort_player(players)
                print()
            case 7:
                print()
                show_count_gold_siver_copper(players)
                print()
            case 8:
                print()
                sumary_player(players)
                print()
            case 9:
                print()
                show_player_higest_lowest(players)
                print()
            case 10:
                print()
                print("Cảm ơn bạn vì đã sử dụng chương trình !")
                print()
                break 
            case _:
                print("Phải chọn chức năng từ [0 - 9] !")
                
if __name__ == "__main__":
    main()
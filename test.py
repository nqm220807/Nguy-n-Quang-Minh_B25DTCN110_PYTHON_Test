player_list = [
    {
        'id': 'CT007',
        'name': 'Nguyen Quang Minh',
        'match': '10',
        'goal': '5',
        'assist': '4',
        'ABG': '33',
        'status': 'Tru cột đội bóng'
    }
]

def display_player_list(player_list):
    if len(player_list) == 0:
        print('Danh sách cầu thủ trống')
        return
    print('------Danh Sách Cầu Thủ------')
    print(f"{'Ma CT':<8} | {'Ten Ct':<20} | {'So Tran':<5} | {'So ban thang':<5} | {'Kien tao':<5} | {'Diem hieu suat':<5}  | {'Phong Do':<5}")
    for player in player_list :
          print(f"{player['id']:<8} | {player['name']:<20} | {player['match']:<5}| {player['goal']:<5} | {player['assist']:<5} | {player['ABG']:<5} | {player['status']}")

def find_theo_id(id):
    for player in player_list:
        if player.get('id') == id:
            return player
    return None


def tinh_abg(match, goal, assist):
    return match + goal*3 + assist*2


def xep_loai(abg):
    if abg >= 50:
        return 'Ngôi sao đẳng cấp'
    if abg >= 30:
        return 'Trụ cột'
    if abg >= 15:
        return 'Dự bị chiến lược'
    return 'Cần Thanh lí'


def them_cau_thu():
    while True:
        id = input("Nhap ma cau thu: ").strip().upper()
        if not id:
            print(" Ma khong duoc rong")
            return
        if find_theo_id(id):
            print(" Ma bi trung")
            return

        name = input("Nhap ten: ").strip()
        if not name:
            print(" Ten khong duoc rong")
            return

        try:
            match = int(input("So tran (0-50): "))
        except ValueError:
            print(" So tran phai la so nguyen")
            return
        if match < 0 or match > 50:
            print(" So tran khong hop le")
            return

        try:
            goal = int(input("So ban: "))
            assist = int(input("So kien tao: "))
        except ValueError:
            print(" So ban va so kien tao phai la so nguyen")
            return
        if goal < 0 or assist < 0:
            print(" Ban/kien tao >= 0")
            return

        abg = tinh_abg(match, goal, assist)
        status = xep_loai(abg)

        player_list.append({
            'id': id,
            'name': name,
            'match': str(match),
            'goal': str(goal),
            'assist': str(assist),
            'ABG': str(abg),
            'status': status
        })

        print(" Them thanh cong")
        return

def update():
    id = input("Nhap ma can sua: ").strip()
    player = find_theo_id(id)

    if not player:
        print(" Khong ton tai")
        return

    try:
        match = int(input("So tran moi: "))
        goal = int(input("So ban moi: "))
        assist = int(input("So kien tao moi: "))
    except ValueError:
        print(" So tran/ban/kien tao phai la so nguyen")
        return

    if match < 0 or match > 50:
        print(" So tran khong hop le")
        return
    if goal < 0 or assist < 0:
        print(" Ban/kien tao phai lon hon hoac bang 0")
        return

    abg = tinh_abg(match, goal, assist)

    player["match"] = str(match)
    player["goal"] = str(goal)
    player["assist"] = str(assist)
    player["ABG"] = str(abg)
    player["status"] = xep_loai(abg)

    print(" Cap nhat thanh cong")


def delete():
    id = input("Nhap ma can xoa: ").strip()
    player = find_theo_id(id)

    if player:
        player_list.remove(player)
        print(" Da xoa")
    else:
        print(" Khong tim thay")


if __name__=='__main__':
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Tiếp nhận cầu thủ mới")
        print("3. Cập nhật thông tin và chỉ số")
        print("4. Xóa cầu thủ (Thanh lý hợp đồng)")
        print("5. Tìm kiếm cầu thủ")
        print("6. Thống kê phân loại phong độ")
        print("8. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-8): ")

        if choice == "1":
            display_player_list(player_list)
        elif choice == "2":
            them_cau_thu()
        elif choice == "3":
            update()
        elif choice == "4":    
            delete()
        elif choice == "8":
            print("Thoát.")
            break
        else:
             print("Lựa chọn không hợp lệ.")

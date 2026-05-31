player_list = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc"
    }
]

choice = ""

while choice != "0":
    print("""
========= QUẢN LÝ CẦU THỦ =========
1. Hiển thị danh sách cầu thủ
2. Thêm mới cầu thủ
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Sắp xếp danh sách cầu thủ
7. Thống kê cầu thủ theo danh hiệu
8. Thống kê số lượng cầu thủ theo danh hiệu
9. Hiển thị cầu thủ điểm cao nhất và thấp nhất
0. Thoát
==================================
""")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print("\n===== DANH SÁCH CẦU THỦ =====")
        print(f"{'Mã':<10}{'Tên':<20}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm':<10}{'Danh hiệu'}")

        for player in player_list:
            print(f"{player['ma_ct']:<10}{player['ten_ct']:<20}{player['so_tran']:<10}{player['ban_thang']:<12}{player['kien_tao']:<10}{player['diem_thanh_tich']:<10}{player['danh_hieu']}")

    elif choice == "2":
        ma_ct = input("Nhập mã cầu thủ: ")

        trung_ma = False

        for player in player_list:
            if player["ma_ct"] == ma_ct:
                trung_ma = True

        if trung_ma == True:
            print("Mã cầu thủ đã tồn tại!")

        else:
            ten_ct = input("Nhập tên cầu thủ: ")
            so_tran = int(input("Nhập số trận: "))
            ban_thang = int(input("Nhập số bàn thắng: "))
            kien_tao = int(input("Nhập số kiến tạo: "))

            if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
                print("Dữ liệu không hợp lệ!")

            else:
                diem_thanh_tich = (ban_thang * 2) + kien_tao

                if diem_thanh_tich > 40:
                    danh_hieu = "Vàng"

                elif diem_thanh_tich > 20:
                    danh_hieu = "Bạc"

                else:
                    danh_hieu = "Đồng"

                new_player = {
                    "ma_ct": ma_ct,
                    "ten_ct": ten_ct,
                    "so_tran": so_tran,
                    "ban_thang": ban_thang,
                    "kien_tao": kien_tao,
                    "diem_thanh_tich": diem_thanh_tich,
                    "danh_hieu": danh_hieu
                }

                player_list.append(new_player)

                print("Thêm cầu thủ thành công!")

    elif choice == "3":
        ma_ct = input("Nhập mã cầu thủ cần cập nhật: ")

        tim_thay = False

        for player in player_list:
            if player["ma_ct"] == ma_ct:
                tim_thay = True

                ban_thang = int(input("Nhập bàn thắng mới: "))
                kien_tao = int(input("Nhập kiến tạo mới: "))

                player["ban_thang"] = ban_thang
                player["kien_tao"] = kien_tao

                diem_thanh_tich = (ban_thang * 2) + kien_tao

                player["diem_thanh_tich"] = diem_thanh_tich

                if diem_thanh_tich > 40:
                    player["danh_hieu"] = "Vàng"

                elif diem_thanh_tich > 20:
                    player["danh_hieu"] = "Bạc"

                else:
                    player["danh_hieu"] = "Đồng"

                print("Cập nhật thành công!")

        if tim_thay == False:
            print("Không tìm thấy cầu thủ!")

    elif choice == "4":
        ma_ct = input("Nhập mã cầu thủ cần xóa: ")

        tim_thay = False

        for player in player_list:
            if player["ma_ct"] == ma_ct:
                tim_thay = True

                confirm = input("Bạn có chắc muốn xóa? (y/n): ")

                if confirm == "y":

                    player_list.remove(player)

                    print("Đã xóa cầu thủ!")

                else:
                    print("Đã hủy xóa!")

        if tim_thay == False:
            print("Không tìm thấy cầu thủ!")

    elif choice == "5":
        keyword = input("Nhập tên hoặc mã cầu thủ: ").lower()

        tim_thay = False

        for player in player_list:
            ten = player["ten_ct"].lower()
            ma = player["ma_ct"].lower()

            if keyword in ten or keyword in ma:

                tim_thay = True

                print("\n===== KẾT QUẢ =====")
                print(player)

        if tim_thay == False:
            print("Không tìm thấy cầu thủ!")

    elif choice == "6":

        print("""
1. Sắp xếp theo điểm thành tích
2. Sắp xếp theo bàn thắng
""")

        choose = input("Chọn: ")

        if choose == "1":
            player_list.sort(
                key=lambda x: x["diem_thanh_tich"],
                reverse=True
            )

            print("Đã sắp xếp theo điểm giảm dần!")

        elif choose == "2":
            player_list.sort(
                key=lambda x: x["ban_thang"],
                reverse=True
            )

            print("Đã sắp xếp theo bàn thắng giảm dần!")

        else:
            print("Lựa chọn không hợp lệ!")

    elif choice == "7":
        vang = 0
        bac = 0
        dong = 0

        for player in player_list:
            if player["danh_hieu"] == "Vàng":
                vang += 1

            elif player["danh_hieu"] == "Bạc":
                bac += 1

            else:
                dong += 1

        print("\n===== THỐNG KÊ DANH HIỆU =====")

        print(f"Vàng: {vang}")
        print(f"Bạc: {bac}")
        print(f"Đồng: {dong}")

    elif choice == "8":

        thong_ke = {}

        for player in player_list:

            danh_hieu = player["danh_hieu"]

            if danh_hieu not in thong_ke:
                thong_ke[danh_hieu] = 1

            else:
                thong_ke[danh_hieu] += 1

        print("\n===== THỐNG KÊ SỐ LƯỢNG =====")

        for key in thong_ke:
            print(f"{key}: {thong_ke[key]} cầu thủ")

    elif choice == "9":
        max_player = player_list[0]
        min_player = player_list[0]

        for player in player_list:

            if player["diem_thanh_tich"] > max_player["diem_thanh_tich"]:
                max_player = player

            if player["diem_thanh_tich"] < min_player["diem_thanh_tich"]:
                min_player = player

        print("\n===== CẦU THỦ ĐIỂM CAO NHẤT =====")
        print(max_player)

        print("\n===== CẦU THỦ ĐIỂM THẤP NHẤT =====")
        print(min_player)

    elif choice == "0":

        print("Đã thoát chương trình!")

    else:
        print("Lựa chọn không hợp lệ!")
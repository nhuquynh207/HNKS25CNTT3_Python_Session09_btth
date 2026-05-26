branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

target_achieved = [True,True,False,True,False]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
""")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    match choice:

        # CHỨC NĂNG 1
        case '1':
            print("\n===== BÁO CÁO DOANH THU TỔNG HỢP =====")

            print(f'{"Tên Cơ Sở":<35} | {"Doanh Thu":<20} | {"Trạng Thái":<15}')
            print("-" * 80)

            for i in range(len(branch_names)):

                status = "Đạt" if target_achieved[i] else "Không Đạt"

                print(
                    f'{branch_names[i]:<35} | '
                    f'{daily_revenues[i]:<20,} | '
                    f'{status:<15}'
                )

            print("-" * 80)

            print(f"TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues):,} VNĐ")

        # CHỨC NĂNG 2
        case '2':

            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            max_branch = branch_names[max_index]
            min_branch = branch_names[min_index]

            print("\n===== THỐNG KÊ CHI NHÁNH =====")

            print(
                f"Chi nhánh doanh thu cao nhất: "
                f"{max_branch} - {max_revenue:,} VNĐ"
            )

            print(
                f"Chi nhánh doanh thu thấp nhất: "
                f"{min_branch} - {min_revenue:,} VNĐ"
            )

        # CHỨC NĂNG 3
        case '3':

            failed_branches = []

            for i in range(len(branch_names)):

                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])

            print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU =====")

            print(failed_branches)

        case '4':

            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")

            break

        case _:

            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
total_class = int(input("Nhập vào số phòng học: "))

if total_class <= 0:
    print("Số lượng phòng không hợp lệ")

else:

    for i in range(1, total_class + 1):

        print(f"\nPhòng học {i}")

        total_row = int(input("Nhập số hàng ghế: "))
        num_seat_per_row = int(input("Nhập số ghế trên mỗi hàng: "))

        if total_row <= 0 or num_seat_per_row <= 0:
            print("Dữ liệu không hợp lệ")

        else:

            print("Sơ đồ chỗ ngồi:")

            for j in range(total_row):

                for k in range(num_seat_per_row):
                    print("*", end=" ")

                print()
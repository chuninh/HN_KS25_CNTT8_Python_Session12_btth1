cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG AMAZON =====")
    print("1. Xem chi tiết giỏ hàng")
    print("2. Thêm sản phẩm mới / cộng dồn số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        total_money = 0

        print("\nCHI TIẾT GIỎ HÀNG")
        print("STT | Mã SP | Tên SP | Số lượng | Đơn giá | Thành tiền")

        for i in range(len(cart_items)):
            cart = cart_items[i]
            money = cart["number"] * cart["price"]
            total_money += money

            print(f"{i+1} | "
                  f"{cart['id']} | "
                  f"{cart['name']} | "
                  f"{cart['number']} | "
                  f"{cart['price']} | "
                  f"{money}")

        print("Tổng tiền:", total_money)

    elif choice == "2":
        cart_id = input("Nhập mã sản phẩm: ")
        found = False

        for i in range(len(cart_items)):
            if cart_items[i]["id"] == cart_id:
                quantity = int(input("Nhập số lượng thêm: "))
                cart_items[i]["number"] += quantity
                found = True
                print("Đã cộng dồn số lượng.")
                break

        if not found:
            cart_name = input("Nhập tên sản phẩm: ")
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity > 0 and price >= 0:
                cart_items.append(
                    {
                        "id": cart_id,
                        "name": cart_name,
                        "number": quantity,
                        "price": price
                    }
                )
                print("Thêm sản phẩm thành công.")
            else:
                print("Dữ liệu không hợp lệ.")

    elif choice == "3":
        cart_id = input("Nhập mã sản phẩm cần cập nhật: ")
        found = False

        for i in range(len(cart_items)):
            if cart_items[i]["id"] == cart_id:
                found = True

                quantity = int(input("Nhập số lượng mới: "))

                if quantity >= 0:
                    cart_items[i]["number"] = quantity
                    print("Cập nhật thành công.")
                else:
                    print("Số lượng không được âm.")

                break

        if not found:
            print("Mã sản phẩm không tồn tại.")

    elif choice == "4":
        cart_id = input("Nhập mã sản phẩm cần xóa: ")
        found = False

        for i in range(len(cart_items)):
            if cart_items[i]["id"] == cart_id:
                cart_items.pop(i)
                found = True
                print("Xóa sản phẩm thành công.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ.")
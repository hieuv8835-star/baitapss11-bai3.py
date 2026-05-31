# Danh sách sản phẩm ban đầu
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]


def normalize_product_id(product_id):
    return product_id.strip().upper()


def find_product_by_id(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


def input_positive_integer(message):
    try:
        value = int(input(message))

        if value <= 0:
            print("Giá/Số lượng không hợp lệ")
            return None

        return value

    except ValueError:
        print("Giá/Số lượng không hợp lệ")
        return None


def show_products():
    if not product_list:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("\nDanh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Số lượng: {product['quantity']}"
        )


def add_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm: ")
    )

    if find_product_by_id(product_id):
        print("Mã sản phẩm bị trùng")
        return

    product_name = input("Nhập tên sản phẩm: ").strip()

    price = input_positive_integer(
        "Nhập giá sản phẩm: "
    )
    if price is None:
        return

    quantity = input_positive_integer(
        "Nhập số lượng sản phẩm: "
    )
    if quantity is None:
        return

    product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }

    product_list.append(product)

    print("Thêm sản phẩm thành công")


def update_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần cập nhật: ")
    )

    product = find_product_by_id(product_id)

    if not product:
        print("Không tìm thấy mã sản phẩm cần cập nhật!")
        return

    product_name = input(
        "Nhập tên sản phẩm mới: "
    ).strip()

    price = input_positive_integer(
        "Nhập giá sản phẩm mới: "
    )
    if price is None:
        return

    quantity = input_positive_integer(
        "Nhập số lượng mới: "
    )
    if quantity is None:
        return

    product["product_name"] = product_name
    product["price"] = price
    product["quantity"] = quantity

    print("Cập nhật sản phẩm thành công")


def delete_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần xóa: ")
    )

    product = find_product_by_id(product_id)

    if not product:
        print("Không tìm thấy mã sản phẩm cần xoá!")
        return

    product_list.remove(product)

    print("Xóa sản phẩm thành công")


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        show_products()

    elif choice == "2":
        add_product()

    elif choice == "3":
        update_product()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
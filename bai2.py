# code
shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords = []
discount_codes = []

while True:
    print("\n========== HỆ THỐNG QUẢN LÝ SẢN PHẨM ==========")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:
        print("\n===== NHẬP THÔNG TIN SẢN PHẨM =====")

        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        product_description = input("Nhập mô tả sản phẩm: ").strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ").strip()

        keyword_input = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

        keywords = [word.strip() for word in keyword_input.split(",") if word.strip() != ""]

        formatted_product_name = product_name.title()

        description_length = len(product_description)

        formatted_category = category.lower()

        keyword_count = len(keywords)

        lowercase_description = product_description.lower()

        uppercase_description = product_description.upper()

        print("\n========== BÁO CÁO SẢN PHẨM ==========")

        print(f"Tên shop: {shop_name}")
        print(f"Tên sản phẩm chuẩn hóa: {formatted_product_name}")
        print(f"Mô tả sản phẩm: {product_description}")
        print(f"Độ dài mô tả: {description_length}")

        print(f"Danh mục sản phẩm: {formatted_category}")

        print(f"Danh sách từ khóa: {keywords}")
        print(f"Số lượng từ khóa: {keyword_count}")

        print(f"Mô tả chữ thường: {lowercase_description}")
        print(f"Mô tả chữ hoa: {uppercase_description}")

    elif choice == 2:
        raw_shop_name = input("Nhập tên shop: ")

        if raw_shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        normalized_shop = raw_shop_name.strip().lower()

        normalized_shop = normalized_shop.replace(" ", "-")

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print(f"Tên shop ban đầu: {raw_shop_name}")
        print(f"Tên shop chuẩn hóa: {normalized_shop}")

    elif choice == 3:
        discount_code = input("Nhập mã giảm giá: ").strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

        elif not discount_code.isupper():
            print("Mã giảm giá phải được viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")

            discount_codes.append(discount_code)

            print("Danh sách mã giảm giá hiện tại:")
            print(discount_codes)

    elif choice == 4:
        if product_description.strip() == "":
            print("Chưa có mô tả sản phẩm")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ")
        new_keyword = input("Nhập từ khóa thay thế: ")

        if old_keyword in product_description:
            count = product_description.count(old_keyword)

            product_description = product_description.replace(old_keyword, new_keyword)

            print(f"Số lần xuất hiện của từ khóa: {count}")

            print("Mô tả sau khi thay thế:")
            print(product_description)

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")
"""
================================================================================
(1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP - HỆ THỐNG KIỂM DUYỆT SẢN PHẨM SHOPEE
================================================================================

1. Phân tích Input/Output:
   - Chức năng 1 (Nhập dữ liệu & Xem báo cáo):
     + Input: Tên shop (str), Tên sản phẩm (str), Mô tả sản phẩm (str), Danh mục (str), Danh sách từ khóa (str - cách nhau bởi dấu phẩy).
     + Output: Báo cáo hiển thị các chuỗi đã chuẩn hóa khoảng trắng, tên sản phẩm Title Case, danh mục viết thường, danh sách từ khóa chuẩn hóa, độ dài/số từ của mô tả, mô tả dạng lower và UPPER.
   - Chức năng 2 (Chuẩn hóa tên Shop):
     + Input: Tên shop từ Chức năng 1.
     + Output: Tên shop viết thường, các khoảng trắng ở giữa đổi thành dấu "-", tự động thêm tiền tố "shop-" ở đầu nếu chưa có.
   - Chức năng 3 (Kiểm tra mã giảm giá):
     + Input: Mã giảm giá mới (str).
     + Output: Thông báo hợp lệ (thêm vào danh sách mã) hoặc báo lỗi cụ thể (độ dài 6-12, viết hoa hoàn toàn, chứa ký tự đặc biệt, không bắt đầu bằng SALE).
   - Chức năng 4 (Tìm kiếm & Thay thế):
     + Input: Từ khóa cần tìm (str), Từ khóa thay thế (str).
     + Output: Số lần xuất hiện và chuỗi mô tả mới sau khi thực hiện thay thế.

2. Đề xuất giải pháp (Không dùng hàm def):
   - Sử dụng một vòng lặp `while True` tổng để điều khiển Menu hệ thống, kết thúc khi chọn 5.
   - Sử dụng `.strip()` để bắt bẫy dữ liệu rỗng cho Tên shop (Bẫy 1) và Mô tả sản phẩm (Bẫy 2).
   - Sử dụng biến cờ hiệu `has_data = False` để chặn người dùng vào các chức năng xử lý 2, 3, 4 khi chưa có dữ liệu sản phẩm ở chức năng 1.
   - Xử lý lựa chọn menu bằng `.isdigit()` để chặn bẫy nhập ký tự chữ (Bẫy 4) và kiểm tra miền số để chặn bẫy nhập số ngoài khoảng 1-5 (Bẫy 3).
   - Sử dụng biểu thức chính quy `re.match(r"^SALE[A-Z0-9]{2,8}$", coupon)` hoặc chuỗi phương thức lồng nhau để kiểm tra toàn bộ 6 quy tắc của mã giảm giá Shopee.

3. Thiết kế thuật toán (Mô tả luồng chương trình / Pseudocode):
   Bước 1: Khởi tạo biến: shop_name, product_name, description, category, keywords, coupons_list = [], has_data = False.
   Bước 2: Triển khai vòng lặp hệ thống:
       Bước 2.1: Hiển thị giao diện Menu Shopee.
       Bước 2.2: Nhập choice_input và thực hiện .strip().
       Bước 2.3: Nếu không phải số -> Báo lỗi nhập lại (Bẫy 4).
       Bước 2.4: Đổi sang kiểu số nguyên. Nếu < 1 hoặc > 5 -> Báo lỗi nhập lại (Bẫy 3).
       Bước 2.5: Phân tách luồng xử lý:
           - Lựa chọn 1: Dùng vòng lặp ép nhập shop_name và description khác rỗng. Nhập tên sản phẩm, danh mục, từ khóa. In thống kê dữ liệu. Đặt has_data = True.
           - Lựa chọn 2: Kiểm tra has_data. Biến đổi tên shop: đưa về chữ thường, dùng `.split(" ")` tách từ rồi dùng `"-".join()` để gắn kết lại bằng dấu gạch ngang. Kiểm tra thêm tiền tố "shop-".
           - Lựa chọn 3: Kiểm tra has_data. Nhập mã coupon và kiểm định theo các quy tắc nghiêm ngặt đầu vào. Hợp lệ thì đưa vào danh sách lưu trữ.
           - Lựa chọn 4: Kiểm tra has_data. Nhập từ khóa tìm kiếm và thay thế. Dùng `.count()` để đếm tần suất và `.replace()` để cập nhật.
           - Lựa chọn 5: In thông báo thoát và ngắt vòng lặp bằng `break`.
================================================================================
"""

import re

# Khởi tạo các biến toàn cục cho phiên làm việc
shop_name = ""
product_name = ""
description = ""
category = ""
keywords = []
coupons_list = []  # Danh sách lưu trữ các mã giảm giá hợp lệ
has_data = False   # Cờ kiểm tra dữ liệu đầu vào của Chức năng 1

while True:
    # Hiển thị giao diện menu dòng lệnh CLI
    print("\n" + "="*45)
    print(" HỆ THỐNG KIỂM DUYỆT NỘI DUNG SẢN PHẨM SHOPEE")
    print("="*45)
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("="*45)

    choice_input = input("Mời đại ka chọn chức năng (1-5): ").strip()

    # Bẫy 4: Nhập lựa chọn menu không phải là số (abc, @, 2.5...)
    if not choice_input.isdigit():
        print("❌ Lỗi: Lựa chọn không hợp lệ (phải là số nguyên). Vui lòng nhập lại!")
        continue

    choice = int(choice_input)

    # Bẫy 3: Nhập lựa chọn menu không nằm trong khoảng từ 1 đến 5
    if choice < 1 or choice > 5:
        print("❌ Lỗi: Lựa chọn không nằm trong phạm vi từ 1 đến 5. Vui lòng nhập lại!")
        continue

    # CHỨC NĂNG 1: NHẬP DỮ LIỆU SẢN PHẨM VÀ XEM BÁO CÁO THỐNG KÊ
    if choice == 1:
        # Bẫy 1 — Tên Shop rỗng
        while True:
            shop_name = input("Nhập tên shop: ").strip()
            if not shop_name:
                print("❌ Tên shop không được bỏ trống")
            else:
                break

        product_name = input("Nhập tên sản phẩm: ").strip()

        # Bẫy 2 — Nhập mô tả sản phẩm rỗng hoặc chỉ chứa khoảng trắng
        while True:
            description = input("Nhập mô tả sản phẩm: ").strip()
            if not description:
                print("❌ Mô tả sản phẩm không được rỗng")
            else:
                break

        category = input("Nhập danh mục sản phẩm: ").strip()
        
        # Nhập và xử lý danh sách từ khóa tìm kiếm
        keyword_input = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
        if keyword_input.strip():
            keywords = [k.strip() for k in keyword_input.split(",") if k.strip()]
        else:
            keywords = []

        has_data = True

        # Hiển thị báo cáo chuẩn hóa và thống kê dữ liệu
        print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
        print(f"+ Tên shop (loại bỏ khoảng trắng): {shop_name}")
        print(f"+ Tên sản phẩm (Title Case): {product_name.title()}")
        print(f"+ Mô tả sản phẩm (loại bỏ khoảng trắng): {description}")
        print(f"+ Độ dài mô tả sản phẩm: {len(description)} ký tự")
        print(f"+ Danh mục sản phẩm (chữ thường): {category.lower()}")
        print(f"+ Danh sách từ khóa sau chuẩn hóa: {keywords}")
        print(f"+ Số lượng từ khóa tìm kiếm: {len(keywords)}")
        print(f"+ Mô tả sản phẩm dạng chữ thường: {description.lower()}")
        print(f"+ Mô tả sản phẩm dạng chữ hoa: {description.upper()}")

    # CHỨC NĂNG 2: CHUẨN HÓA TÊN SHOP
    elif choice == 2:
        if not has_data:
            print("⚠️ Đại ka cần nhập dữ liệu ở Chức năng 1 trước!")
            continue

        print("\n--- CHUẨN HÓA TÊN SHOP ---")
        print(f"Tên shop ban đầu: \"{shop_name}\"")

        temp_name = shop_name.lower()
        # Thay thế các khoảng trắng giữa các từ bằng dấu gạch ngang -
        words = [w for w in temp_name.split(" ") if w]
        normalized_shop = "-".join(words)

        # Thêm tiền tố shop- ở đầu nếu chưa có
        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print(f"Tên shop sau khi được chuẩn hóa: \"{normalized_shop}\"")

    # CHỨC NĂNG 3: KIỂM TRA MÃ GIẢM GIÁ HỢP LỆ
    elif choice == 3:
        if not has_data:
            print("⚠️ Đại ka cần nhập dữ liệu ở Chức năng 1 trước!")
            continue

        coupon = input("Nhập mã giảm giá cần kiểm tra: ").strip()

        # Kiểm tra tuần tự theo các quy tắc nghiệp vụ Shopee yêu cầu
        if not coupon:
            print("❌ Lỗi: Mã giảm giá không được rỗng")
        elif " " in coupon:
            print("❌ Lỗi: Mã giảm giá không được chứa khoảng trắng")
        elif len(coupon) < 6 or len(coupon) > 12:
            print("❌ Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not coupon.isupper():
            print("❌ Lỗi: Mã giảm giá phải được viết hoa toàn bộ")
        elif not coupon.isalnum():
            print("❌ Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif not coupon.startswith("SALE"):
            print("❌ Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("✅ Mã giảm giá hợp lệ")
            coupons_list.append(coupon)
            print(f"-> Danh sách mã giảm giá hiện tại: {coupons_list}")

    # CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ
    elif choice == 4:
        if not has_data:
            print("⚠️ Đại ka cần nhập dữ liệu ở Chức năng 1 trước!")
            continue

        search_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ khóa thay thế: ")

        # Kiểm tra sự tồn tại của từ khóa trong mô tả sản phẩm
        if search_word in description:
            count_appear = description.count(search_word)
            description = description.replace(search_word, replace_word)
            print("\n--- KẾT QUẢ THAY THẾ MÔ TẢ ---")
            print(f"Số lần xuất hiện của từ khóa: {count_appear}")
            print(f"Mô tả sau khi thay thế:\n{description}")
        else:
            print(f"❌ Không tìm thấy từ khóa \"{search_word}\" trong mô tả sản phẩm.")

    # CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH
    elif choice == 5:
        print("Thoát chương trình")
        break
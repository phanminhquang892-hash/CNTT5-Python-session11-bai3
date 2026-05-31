""" 
Input
Dữ liệu	Kiểu
Lựa chọn menu	string
Mã sản phẩm	string
Tên sản phẩm	string
Giá sản phẩm	int
Số lượng sản phẩm	int

Output
Danh sách sản phẩm
Thông báo thêm thành công
Thông báo cập nhật thành công
Thông báo xóa thành công
Thông báo lỗi dữ liệu
Thông báo thoát chương trình
"""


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

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    choice = int(input("Nhập lựa chọn: "))       
    match choice :
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")

            for index, product in enumerate(product_list, start=1):
                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                    )
        case 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()             
            flag = 0
            for product in product_list:
                if product['product_id'] == product_id:
                    flag = 1
                    print("Mã sản phẩm bị trùng")
                    continue
            if flag == 0:            
                product_name = input("Nhập tên sản phẩm: ")
                try:
                    price = int(input("Nhập giá sản phẩm: "))
                    quantity = int(input("Nhập số lượng sản phẩm: "))

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                    else:
                        new_product = {
                            "product_id": product_id,
                            "product_name": product_name,
                            "price": price,
                            "quantity": quantity
                        }
                        product_list.append(new_product)

                        print("Thêm sản phẩm thành công")

                except:
                    print("Giá/Số lượng không hợp lệ")
                
        case 3:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            flag = 0
            for product in product_list:
                if product['product_id'] == product_id:
                    flag = 1
                    product_name = input("Nhập tên sản phẩm mới: ")
                    try:
                        price = int(input("Nhập giá sản phẩm mới: "))
                        quantity = int(input("Nhập số lượng sản phẩm mới: "))

                        if price <= 0 or quantity <= 0:
                            print("Giá/Số lượng không hợp lệ")
                        else:
                            product['product_name'] = product_name
                            product['price'] = price
                            product['quantity'] = quantity
                            print("Cập nhật thông tin sản phẩm thành công")
                    except :
                        print("Giá/Số lượng không hợp lệ")
                        continue
            if flag == 0:
                print("Không tìm thấy sản phẩm.")
        case 4:
            del_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            flag = 0
            for product in product_list:
                if product['product_id'] == del_id:
                    flag = 1
                    product_list.remove(product)
                    print("Xóa sản phẩm thành công")
                    break
            if flag == 0:
                print("Không tìm thấy sản phẩm.")
        case 5:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

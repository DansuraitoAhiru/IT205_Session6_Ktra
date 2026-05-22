box_number = 1
box_count = 0
total_quantity = 0

while True:
    print(f"Thùng {box_number}")
    quantity = int(input("Nhập số lượng sản phẩm: "))

    if quantity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        box_number+=1
        continue
    elif quantity == 0:
        print("Chương trình đã kiểm đếm xong")
        break
    else:
        total_quantity+=quantity
        box_count+=1
        box_number+=1

print(f"Tổng số thùng hàng hợp lệ đã đếm: {box_count} thùng")
print(f"Tổng số lượng sản phẩm thu được: {total_quantity} sản phẩm")

price = int(input("Nhập đơn giá: "))
quantity = int(input("Nhập số lượng mua: "))

total_price = price * quantity

if total_price < 0:
    print("Tổng tiền ko thể < 0")
else:
    if total_price >= 1000000:
        total_price = int(total_price*0.9)

    print(f"Tổng só tiền cần thanh toán là: {total_price} VND")
password = "123456"
max_count = 3

for count in range(1, max_count+1):
    pass_input = input("Nhập mật khẩu: ").strip().lower()

    if count == max_count and pass_input != password:
        print("Tài khoản đã bị khóa!")
        break

    if pass_input != password:
        print("Mật khẩu sai, vui lòng nhập lại!")
    else:
        print("Đăng nhập thành công!")
        break
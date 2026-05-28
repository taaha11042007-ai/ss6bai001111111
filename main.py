
password="123456"
for user_password in range(1,3):
    user_password = input("Mời nhập mật khẩu của bạn")
    if  user_password == password:
        print("Bạn nhập đúng mật khẩu.Kết thúc chương trình")
    else:
        print("Bạn nhập sai mật khẩu. Xin mời nhập lại !")
        break
    
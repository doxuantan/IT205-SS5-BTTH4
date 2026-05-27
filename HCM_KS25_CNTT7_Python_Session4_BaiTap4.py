secret = 36
flag = 0
for i in range(5):
    number = int(input('Nhập vào số may mắn: '))
    if number == secret:
        print('Chúc mừng bạn đã trúng')
        flag = 1
        break
    elif number > secret:
        print('Số bạn nhân lớn hơn số may mắn')
    else:
        print('Số bạn nhập nhỏ hơn số may mắn')
if flag == 0:
    print('Bạn đã hết lượt')
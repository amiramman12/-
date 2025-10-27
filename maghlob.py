number = int(input('عدد دورقمی رو بنویس: '))
reverse_num = 0
while number > 0:
    temp = number % 10
    reverse_num = reverse_num * 10 + temp
    number = number // 10
print(reverse_num)
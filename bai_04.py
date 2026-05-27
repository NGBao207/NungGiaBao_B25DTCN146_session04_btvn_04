
secret_number = 79

is_correct = False

for turn in range(1, 6):
    guess = int(input(f"Lượt {turn} - Nhập số bạn dự đoán: "))

    if guess == secret_number:
        print("\nChúc mừng! Bạn đã đoán đúng mã số may mắn.")
        print("Bạn nhận được phần quà đặc biệt từ Rikkei Store!")
        is_correct = True
        break

    elif guess > secret_number:
        print("Số bạn nhập lớn hơn mã số may mắn.")

    else:
        print("Số bạn nhập nhỏ hơn mã số may mắn.")

if not is_correct:
    print("\nBạn đã hết 5 lượt đoán.")
    print("Chúc bạn may mắn lần sau!")
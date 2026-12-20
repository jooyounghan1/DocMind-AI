try:
    number = int(input("숫자를 입력하세요: "))
    print(100 / number)

except ValueError:
    print("숫자만 입력해 주세요.")

except ZeroDivisionError:
    print("0으로 나눌 수 없습니다.")

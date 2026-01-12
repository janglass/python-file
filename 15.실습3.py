# 조건문
"""id = input("아이디를 입력하세요.") 
password = int(input("비밀번호를 입력하세요."))


if password == 1234 :
    print("로그인이 완료되었습니다.")
else: print("로그인이나 비밀번호가 틀렸습니다.")"""

# 다중, 중첩 조건문
# 로그인을 하고, 
# 사용한 금액이 어느정도인가요? input
# 1천만원
# 5천만원
# 1억
# 등급 어떤 등급이고, 혜택은 어떤 게 있다.

'''id = input("아이디를 입력하세요.") 
password = int(input("비밀번호를 입력하세요."))

if password == 1234:
    print("로그인이 완료되었습니다.")
else: print("비밀번호가 틀렸습니다.")

use = int(input("사용한 금액을 입력해주세요."))

if use < 50000000 : 
    print("회원님의 등급은 C등급이며 혜택에는 10% 할인 쿠폰이 증정됩니다.")
elif use < 100000000 :
    print("회원님의 등급은 B등급이며 혜택에는 20% 할인 쿠폰이 증정됩니다.")
else: print("회원님의 등급은 A등급이며 혜택에는 30% 할인 쿠폰이 증정됩니다.")'''



'''id = "admin"
p = "1234"
if id == "admin" and p == '1234':
    print("로그인이 완료되었습니다.")
    p = input("고객님의 사용금액은 어느정도인가요?")
    if p >= 100000000:
    elif p >= 50000000:
    else: 
        print("혜택이")
else: 
    print("아이디와 비밀번호가 일치하지 않습니다.")'''

# 여러분의 지갑에 얼마 있나요?
t = "오늘 점심은..."
wallet = int(input("지갑에 얼마가 있나요?"))
if wallet >= 20000 :
    print(t,"치킨이다!")
elif wallet >= 10000 :
    print(t,"떡볶이이다!")
else:
    print(t,"굶는다!")
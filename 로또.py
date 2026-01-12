# 로또번호 추출기
import random
result = []
while True:
    menu = input("1) 추첨 2) 이력 보기 3) 종료 ")
    count = 0
    if menu == "1":
        lotto = []
        rd = print("추첨을 시작합니다.")
            
        while len(lotto) < 6:
            l = random.randint(1,45)
            if l not in lotto:
                lotto.append(l)
                lotto.sort()
        print(lotto)
        result.append(lotto)
    
    elif menu == "2":
        print("추출된 이력")
        for i in range(len(result)):
            print(f"{i+1}회: {result[i]}")
    
    elif menu == "3":
        print("번호 추출을 종료합니다.")
        break
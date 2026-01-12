## 로또번호 추출기
# 1) 추첨
import random
result = []
def lotto():
    count = 0
    if menu == "1":
        auto = input("추첨 방식을 입력해주세요. (자동/수동): ")
        if auto == "자동":
            lotto = []
            rd = print("추첨을 시작합니다.")
            
            while len(lotto) < 6:
                l = random.randint(1,45)
                if l not in lotto:
                    lotto.append(l)
                    lotto.sort()
            print(lotto)
            result.append(lotto)
        
        if auto == "수동":
            lotto = [] 
            for rd in range(0,6):
                rd = input("추첨을 시작합니다. 추가할 번호를 입력해주세요. : ")
                if rd != '': 
                    lotto.append(int(rd)) 
                    lotto.sort() 
                elif rd == '':
                    l = random.randint(1,45) 
                    lotto.append(l)

            while len(lotto) < 6: 
                l = random.randint(1,45) 
                if l not in lotto: 
                    lotto.append(l) 
                    lotto.sort() 
            print(lotto) 
            result.append(lotto)

# 2) 이력 보기
def save():
    print("추출된 이력")
    for i in range(len(result)):
        print(f"{i+1}회: {result[i]}")

# 메뉴 
while True:
    menu = input("1) 추첨 2) 이력 보기 3) 종료 ")

    if menu == "1":
        count = lotto()
    
    elif menu == "2":
        save()
    
    elif menu == "3":
        print("번호 추출을 종료합니다.")
        break
    else:
        print("1번부터 3번 중 하나를 선택해주세요.")
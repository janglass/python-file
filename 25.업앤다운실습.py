import random
# 난이도 설정
a = random.randint(1,50)
b = random.randint(1,100)
c = random.randint(1,500)
d = random.randint(1,10)
i = 0
ranks = []
while True:
    menu = input("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 ")
    count = 0
    
    if menu == "1":
        level = input("게임을 시작합니다. 상/중/하 중 난이도를 선택해주세요: ")
        if level == "하":
            count += 1 
            while True:
                answer = int(input("정답을 맞혀주세요: "))
                if answer > a :
                    count += 1
                    print("DOWN")
                
                elif answer < a :
                    count += 1 
                    print("UP")
                
                else :
                    print("정답")
                    name = input("이름을 입력해주세요: ")
                    ranks.append([count,name])
                    print(ranks)
                    break

        elif level == "중":
            count += 1 
            while True:
                answer = int(input("정답을 맞혀주세요: "))
                if answer > b :
                    count += 1 
                    print("DOWN")
                
                elif answer < b :
                    count += 1 
                    print("UP")
                
                else :
                    print("정답")
                    name = input("이름을 입력해주세요: ")
                    ranks.append([count,name])
                    print(ranks)
                    break
        else:
            count += 1 
            while True:
                answer = int(input("정답을 맞혀주세요: "))
                if answer > c :
                    count += 1
                    print("DOWN")
                
                elif answer < c :
                    count += 1 
                    print("UP")
                
                else :
                    print("정답")
                    name = input("이름을 입력해주세요: ")
                    ranks.append([count,name])
                    print(ranks)
                    break

    elif menu == "2":
        ranks.sort()
        if len(ranks) < 1:
            print("랭킹 기록이 존재하지 않습니다.")
        
        else:
            print("명예의 전당")
            for k in range(i+1):
                if k < 6:
                    print(f"{k+1}위 {ranks[k][1]} {ranks[k][0]}회")
    
    elif menu == "3":
        print("도움말 모드입니다.")
        help = input("게임에 대한 설명이 필요하십니까? (Y/N) :")
        if help == "Y":
            print("게임 시작을 누르고, 상/중/하 중 난이도를 선택한 후 정답을 맞혀주세요.")
            print("반복횟수가 적을수록 랭킹에서 상위권을 차지하실 수 있습니다.")
        
        else:
            print("도움말 모드를 종료합니다.")
            break
        
    elif menu == "4":
        re = input("관리자 모드입니다. 랭킹을 초기화하시겠습니까? (Y/N): ")
        if re == "Y":
            ranks.clear()
            print(ranks)

        else:
            easy = input("관리자를 위한 최하 난이도로 게임을 진행하시겠습니까? (Y/N): ")
            if easy == "Y":
                count += 1 
            while True:
                answer = int(input("정답을 맞혀주세요: "))
                if answer > d :
                    count += 1
                    print("DOWN")
                
                elif answer < d :
                    count += 1 
                    print("UP")
                
                else :
                    print("정답")
                    print("게임이 끝났으므로 관리자 모드를 종료합니다.")
                    break

    elif menu == "5":
        print("게임을 종료합니다.")
        break
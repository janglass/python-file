# 사용자가 입력을 하면 입력한 값과 랜덤으로 나온 값과 비교해서 승/패를 만듭니다.
# 1. 게임 시작
# 1. 3판 2선승제 - 단일 게임
# 2. 게임 종료
# 심화 3. 묵찌빠

import random
c = ["가위", "바위", "보"]

while True:
    start = int(input("게임을 시작합니다. 1. 3판 2선승제 2. 단일 게임 3. 묵찌빠 중 한 게임을 골라주세요.:"))
    win = 0 
    cwin = 0
    if start == 1:
        while True:
            a = random.choice(c)
            user = input("가위바위보 게임을 시작합니다. 가위/바위/보 중 값을 하나 입력해주세요.: ")
            if user == "가위" :
                if a == "가위" :
                    print("가위, 비겼습니다.")
                elif a == "보":
                    win += 1
                    print("보, 축하드립니다. 이겼습니다.")
                else:
                    cwin += 1
                    print("주먹, 아쉽습니다. 졌습니다.")
        
            elif user == "주먹":
                if a == "주먹":
                    print("주먹, 비겼습니다.")
                elif a == "보":
                    cwin += 1
                    print("보, 아쉽습니다. 졌습니다.")
                else:
                    win += 1
                    print("가위, 축하드립니다. 이겼습니다.")

            else:
                if a == "보":
                    print("보, 비겼습니다.")
                elif a == "가위":
                    cwin += 1
                    print("가위, 아쉽습니다. 졌습니다.")
                else:
                    win += 1
                    print("주먹, 축하드립니다. 이겼습니다.")
                    
            if win == 2:
                print("축하드립니다. 2판 먼저 이기셨습니다.")
                print("게임을 종료합니다.")
                break

            elif cwin == 2:
                print("아쉽습니다. 컴퓨터가 먼저 2판 승리했습니다.")
                print("게임을 종료합니다.")
                break

    if start == 2:
        while True:
            a = random.choice(c)
            user = input("가위바위보 게임을 시작합니다. 가위/바위/보 중 값을 하나 입력해주세요.: ")
            
            if user == "가위" :
                if a == "가위" :
                    print("가위, 비겼습니다.")
                elif a == "보":
                    print("보, 축하드립니다. 이겼습니다.")
                else:
                    print("주먹, 아쉽습니다. 졌습니다.")
        
            elif user == "주먹":
                if a == "주먹":
                    print("주먹, 비겼습니다.")
                elif a == "보":
                    print("보, 아쉽습니다. 졌습니다.")
                else:
                    print("가위, 축하드립니다. 이겼습니다.")

            else:
                if a == "보":
                    print("보, 비겼습니다.")
                elif a == "가위":
                    print("가위, 아쉽습니다. 졌습니다.")
                else:
                    print("주먹, 축하드립니다. 이겼습니다.")

                    
            notice = input("게임을 계속 진행하시겠습니까? (Y/N): ")
            if notice == "Y":
                print("게임을 이어서 진행합니다.")
            elif notice == "N":
                print("게임을 종료합니다.")
                break

    if start == 3:
        while True:
            a = random.choice(c)
            user = input("묵찌빠 게임을 시작합니다. 가위/바위/보 중 값을 하나 입력해주세요.: ")

            if user == a:
                print("비겼습니다. 다시 묵찌빠 게임을 시작합니다.")

            if user == "가위" :
                if a == "가위" :
                    print("가위, 비겼습니다.")
                elif a == "보":
                    print("보, 축하드립니다. 이겼습니다.")
                else:
                    print("주먹, 아쉽습니다. 졌습니다.")
        
            elif user == "주먹":
                if a == "주먹":
                    print("주먹, 비겼습니다.")
                elif a == "보":
                    print("보, 아쉽습니다. 졌습니다.")
                else:
                    print("가위, 축하드립니다. 이겼습니다.")

            else:
                if a == "보":
                    print("보, 비겼습니다.")
                elif a == "가위":
                    print("가위, 아쉽습니다. 졌습니다.")
                else:
                    print("주먹, 축하드립니다. 이겼습니다.")
                    
            notice = input("게임을 계속 진행하시겠습니까? (Y/N): ")
            if notice == "Y":
                print("게임을 이어서 진행합니다.")
            elif notice == "N":
                print("게임을 종료합니다.")
                break
    
    print("전체 게임을 종료합니다.")
    break
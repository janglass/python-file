import random                # 랜덤 숫자 생성을 위한 import
import os
import time
ranks = []                   # 랭킹 생성을 위한 리스트 생성
a = random.randint(1,50)     # 난이도 하 범위 설정               
b = random.randint(1,100)    # 난이도 중 범위 설정
c = random.randint(1,500)    # 난이도 상 범위 설정
d = random.randint(1,10)     # 난이도 최하 범위 설정
i = 0                        # 수 초기화
filename = "rank.txt"
## 게임 시작 
def game(count):
    def main(menu):
        count = 0
        level = input("게임을 시작합니다. 상/중/하 중 난이도를 선택해주세요: ")    # 난이도 선택을 위한 입력
        if level == "하":                                                   # 난이도 하
            count += 1                                                     # 횟수 측정을 위한 count 생성
            while True:
                print("게임을 시작합니다.")
                print("💥")
                time.sleep(0.7)
                answer = int(input("📌 정답을 맞혀주세요: "))       
                if answer > a :                                          # 사용자의 답이 정답보다 클 때
                    count += 1                                           # 횟수 측정을 위한 count 생성
                    print("DOWN")
                
                elif answer < a :                                        # 사용자의 답이 정답보다 작을 때
                    count += 1                                           # 횟수 측정을 위한 count 생성
                    print("UP")
                
                else :
                    def fireshow():
                        frames = [
                            "      ✨",
                            "   ✨      ✨",
                            "🎆    정답    🎇",
                            "   🎇      🎆",
                            "      🎉"]                 
                        for f in frames:
                            print(f)
                            time.sleep(0.3)    
                    fireshow()
                    print("축하드립니다~!! ✨")                            
                    name = input("이름을 입력해주세요: ")                   # 사용자 이름 입력 
                    ranks.append([count,name])                           # 기존 랭킹 생성 리스트에 횟수와 이름 추가                                      
                    f = open(filename, "a", encoding="utf-8")
                    f.write(f"{count}, {name}\n")
                    f.close()
                    
                    break

        elif level == "중":                                              # 난이도 중
            count += 1 
            while True:
                print("게임을 시작합니다.")
                print("💥")
                time.sleep(0.7) 
                answer = int(input("📌 정답을 맞혀주세요: "))                   # 사용자 답 입력
                if answer > b :                                           # 사용자의 답이 정답보다 클 때
                    count += 1 
                    print("DOWN")
                
                elif answer < b :                                         # 사용자의 답이 정답보다 작을 때
                    count += 1 
                    print("UP")
                
                else :
                    def fireshow():
                        frames = [
                            "      ✨",
                            "   ✨      ✨",
                            "🎆    정답    🎇",
                            "   🎇      🎆",
                            "      🎉"]                 
                        for f in frames:
                            print(f)
                            time.sleep(0.3)    
                    fireshow()
                    print("축하드립니다~!! ✨")                                         # 사용자의 답과 정답이 같을 때
                    name = input("이름을 입력해주세요: ")                   # 사용자 이름 입력 
                    ranks.append([count,name])                           # 기존 랭킹 생성 리스트에 횟수와 이름 추가
                    f = open(filename, "a", encoding="utf-8")
                    f.write(f"{count}, {name}\n")
                    f.close()                                             
                    break
        else:                                                          # 난이도 상
            count += 1 
            while True:
                print("게임을 시작합니다.")
                print("💥")
                time.sleep(0.7)
                if count > 5:                              # 사용자가 5번 이상 시도하며 정답을 못 맞추고 있을 때
                    ten = (c % 10)                         # 10으로 정답을 나누기 
                    print(f"힌트: {ten}입니다.")             # 일의 자리 힌트
                    if (c % 2) == 1 :                      # 홀수 (2로 나누었을 때 나머지가 1인 것)
                        print("힌트: 홀수입니다.")           # 맞으면 출력
                    elif (c % 2) == 0 :                    # 짝수 (2로 나누었을 때 나머지가 0인 것)
                        print("힌트: 짝수입니다.")           # 맞으면 출력

                answer = int(input("📌 정답을 맞혀주세요: "))      # 사용자 답 입력
                if answer > c :                              # 사용자의 답이 정답보다 클 때
                    count += 1
                    print("DOWN")
                
                elif answer < c :                           # 사용자의 답이 정답보다 작을 때
                    count += 1 
                    print("UP")
                
                elif answer == c:                           # 사용자의 답과 정답이 같을 때 
                    def fireshow():
                        frames = [
                            "      ✨",
                            "   ✨      ✨",
                            "🎆    정답    🎇",
                            "   🎇      🎆",
                            "      🎉"]                 
                        for f in frames:
                            print(f)
                            time.sleep(0.3)    
                    fireshow()
                    print("축하드립니다~!! ✨")
                    name = input("이름을 입력해주세요: ")      # 사용자 이름 입력
                    ranks.append([count,name])              # 기존 랭킹 생성 리스트
                    f = open(filename, "a", encoding="utf-8")
                    f.write(f"{count}, {name}\n")
                    f.close()
                    break
    main = main(menu)                                    # 메인 메뉴로 돌아오기

while True: 
    text = "hello up and down"                      # 제목
    print(text.title())                             # 제목 출력
    menu = input("1) 게임 시작 2) 랭킹 보기 3) 도움말 4) 관리자 모드 5) 게임 종료 ")    # 메뉴
    count = 0

    if menu == "1":                                 # 1) 게임 시작 선택 
        count = game(count)                         # def로 묶어둔 game 불러오기
    
    if menu == "2":                                 # 2) 랭킹 보기 선택
        ranks.sort()                                # ranks 내 수 정렬 
        if len(ranks) < 1:                    # 기록이 존재하지 않을 때
            print("랭킹 기록이 존재하지 않습니다.")     # 기록 존재하지 않는다는 멘트 출력
        
        else:
            print("명예의 전당")  
            top = ranks[:5]          
            for i in range(len(top)):                                                             # k 범위 지정
                    print(f"{i+1}위 {top[i][1]} {top[i][0]}회")     # 순위 이름 횟수 출력
    
    elif menu == "3":                               # 3) 도움말 선택
        print("도움말 모드입니다.")
        help = input("게임에 대한 설명이 필요하십니까? (Y/N) :")    # 게임 설명 필요 여부에 대한 입력
        if help == "Y":                                        # 게임 설명이 필요할 경우
            print("게임 시작을 누르고, 상/중/하 중 난이도를 선택한 후 정답을 맞혀주세요. 반복횟수가 적을수록 랭킹에서 상위권을 차지하실 수 있습니다.")
            print("도움말 모드를 종료합니다.")          # 도움말 모드 종료 멘트 출력
            break
        
    elif menu == "4":                              # 4) 관리자 모드 선택
        re = input("관리자 모드입니다. 랭킹을 초기화하시겠습니까? (Y/N): ")     # 랭킹 초기화 여부 
        if re == "Y":                           # 랭킹 초기화가 필요하다고 입력한 경우
            ranks.clear()                      # 랭킹 초기화 함수 clear 실행
            print(ranks)                       # 랭킹이 입력되어 있는 ranks 초기화 후 출력

        else:
            easy = input("관리자를 위한 최하 난이도로 게임을 진행하시겠습니까? (Y/N): ")    # 관리자 최하 난이도 모드 진행 여부
            if easy == "Y":                     # 최하 난이도로 게임 진행한다고 입력한 경우
                count += 1 
                while True:
                    answer = int(input("📌 정답을 맞혀주세요: "))  # 사용자 답 입력
                    if answer > d :                          # 사용자의 답이 정답보다 클 때
                        count += 1
                        print("DOWN")                       # 더 낮게 입력하라는 멘트 출력
                
                    elif answer < d :                       # 사용자의 답이 정답보다 작을 때
                        count += 1 
                        print("UP")                         # 더 높게 입력하려는 멘트 출력
                
                    else :                                  # 사용자의 답과 정답이 같을 때
                        print("정답 축하드립니다~!! ✨")                       # 정답 멘트 출력
                        print("게임이 끝났으므로 관리자 모드를 종료합니다.")    # 관리자 모드 종료 멘트 출력
                        break

    elif menu == "5":                                       # 5) 게임 종료 선택
        print("게임을 종료합니다.")                           # 게임 종료 멘트 출력
        break

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

# 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
ranks = []

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()  # 줄 끝 개행 제거
    if line == "":
        continue

    parts = line.split(",")   # ["3", "철수"]
    if len(parts) != 2:
        continue

    tries_str = parts[0].strip()
    name = parts[1].strip()

    # tries가 숫자인지 간단히 확인
    if tries_str.isdigit():
        tries = int(tries_str)
        ranks.append([tries, name])

# 3) 기존 TOP5 출력
ranks.sort()  # tries(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
print("\n===== 기존 랭킹 TOP 5 =====")
if len(ranks) == 0:
    print("아직 랭킹 기록이 없습니다.")
else:
    top = ranks[:5]
    for i in range(len(top)):
        print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================\n")
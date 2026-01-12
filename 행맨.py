import random
import os
ranks = []
i = 0
filename = "hang_rank.txt"

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()  # 줄 끝 개행 제거
    if line == "":
        continue

    parts = line.split(",")   # ["3", "철수", "쉬움"]
    if len(parts) != 3:
        continue

    tries_str = parts[0].strip()
    name = parts[1].strip()
    level = parts[2].strip()

    # tries가 숫자인지 간단히 확인
    if tries_str.isdigit():
        tries = int(tries_str)
        ranks.append([tries, name, level])

# 3) 기존 TOP5 출력
ranks.sort()  # tries(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
print("\n===== 기존 랭킹 TOP 5 =====")
if len(ranks) == 0:
    print("아직 랭킹 기록이 없습니다.")
else:
    top = ranks[:5]
    for i in range(len(top)):
        print(f"{top[i][1]} {top[i][2]} {top[i][0]}회")
print("==========================\n")

# 단어 목록
data = {"과일": ["banana", "apple","kiwi","orange","grape","strawberry"],
        "동물": ["tiger","lion","rabbit","horse","cat","elephant"],
        "음식": ["pizza","chicken","taco","pasta","steak"] }

# 단어 카테고리 선택
def game():
    count = 0
    category = input("단어 카테고리를 선택해주세요. (과일/동물/음식): ")

    if category not in data:
        print("잘못된 카테고리입니다. ")
        return

    word_list = data[category]

    # 난이도 선택
    level = input("난이도를 선택해주세요. (쉬움/보통/어려움): ")
    levelword = []

    if level == "쉬움":
        levelword = [ w for w in word_list if len(w) <= 4]
        count += 1

    elif level == "보통":
        levelword = [w for w in word_list if 5 <= len(w) <= 6]
        count += 1

    elif level == "어려움":
        levelword = [w for w in word_list if len(w) >= 7]
        count += 1
    
    else:
        print("잘못된 난이도입니다.")
        return

    # 난이도에 맞는 단어가 없을 경우
    if not levelword:
        print("해당 난이도에 맞는 단어가 없습니다.")
    

    word = random.choice(levelword)
    print(f"게임 시작! 선택된 단어의 길이는 {len(word)} 자입니다.")

    # 게임 기반 설정
    words = ["_"] * len(word) # 단어 _ 형태
    lives = 7 # 목숨 7개 
    guess_word = [] # 입력 글자 저장

    while "_" in words and lives > 0:
        print(f"[단어] {' '.join(words)}")
        print(f"[남은 목숨] {lives}")
        print(f"[시도한 글자] {guess_word}")
    
        # 게임 루프 시작
        while True:
            guess = input("글자 입력(1개): ").lower()

            if guess == '':
                print("다시 입력해주세요.")
            elif len(guess) == 1 and guess.isalpha() and guess.isascii():
                break
            elif len(guess) != 1:
                print("한 글자만 입력해주세요.")
            else:
                print("알파벳만 입력해주세요.")

        if guess in guess_word :
            print("이미 입력한 글자입니다.")
            continue
        guess_word.append(guess)

        if guess in word:
            print(f"정답! {guess} 가 단어에 포함되어 있습니다.")
            count += 1
            for i in range(len(word)):
                if word[i] == guess:
                    words[i] = guess
    
        else:
            print(f"오답! {guess} 는 단어에 존재하지 않습니다.")
            lives -= 1
            count += 1

    if "_" not in words:
        print(f"[최종 단어] {word} ")
        print("단어 맞추기에 성공하셨습니다. 축하드립니다 !")
        name = input("닉네임을 입력해주세요: ")                   # 사용자 이름 입력 
        ranks.append([count,name,level])                       # 기존 랭킹 생성 리스트에 횟수 이름 난이도 추가
        f = open(filename, "a", encoding="utf-8")
        f.write(f"{count}, {name}, {level}\n")
        f.close()           
        return                                           

    else:
        print(f"패배하셨습니다. 정답은 {word} 입니다. 다음 기회를 노려보세요 !")

# 메인 메뉴     
while True:
    text = "--- 행맨 게임 ---"   # 제목
    print(text.title())        # 제목 출력
    menu = input("1) 게임 시작 2) 랭킹 보기 3) 규칙 보기 4) 관리자 모드 5) 종료 ")    # 메뉴

    if menu == "1":                                 # 1) 게임 시작 선택
        game()
    
    elif menu == "2":                               # 2) 랭킹 보기 선택
        ranks.sort()                                # ranks 내 수 정렬 
        if len(ranks) < 1:                          # 기록이 존재하지 않을 때
            print("랭킹 기록이 존재하지 않습니다.")     # 기록 존재하지 않는다는 멘트 출력
        
        else:
            print("명예의 전당 Top 5")  
            top = ranks[:5]          
            for i in range(len(top)):                               # 범위 지정
                print(f"{top[i][1]} {top[i][2]} {top[i][0]}회")     # 순위 이름 횟수 출력
    
    elif menu == "3":                                           # 3) 규칙 보기 선택
        help = input("게임에 대한 설명이 필요하십니까? (Y/N) :")    # 게임 규칙 필요 여부에 대한 입력
        if help == "Y":                                        # 게임 규칙이 필요할 경우
            print("단어 카테고리와 난이도를 선택한 후 알파벳을 한 글자씩 입력하며 최종 단어를 유추해보세요.")
            print("단, 목숨은 7개이니 신중하게 입력해주시기를 바랍니다.")
            print("규칙 보기를 종료합니다.")                       # 종료 멘트 출력
            break

    elif menu == "4":                              # 4) 관리자 모드 선택
        re = input("관리자 모드입니다. 랭킹을 초기화하시겠습니까? (Y/N): ")     # 랭킹 초기화 여부 
        if re == "Y":                           # 랭킹 초기화가 필요하다고 입력한 경우
            ranks.clear()                      # 랭킹 초기화 함수 clear 실행
            print("랭킹이 초기화되었습니다.")      # 랭킹이 입력되어 있는 ranks 초기화 후 출력
    
    elif menu == "5":                           # 5) 종료 선택
        print("행맨 게임을 종료합니다.")
        break
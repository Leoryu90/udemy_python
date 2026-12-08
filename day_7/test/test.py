import random

word_list = [
    "apple", "banana", "orange", "grape", "melon",
    "python", "hangman", "computer", "keyboard", "monitor",
    "elephant", "giraffe", "tiger", "rabbit", "dolphin",
    "school", "teacher", "student", "pencil", "notebook",
]

# ===== 그림 =====
logo = r"""
 _
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                   |___/
"""

# stages[목숨] 으로 꺼내 쓰기 → 목숨 6 = 빈 교수대, 목숨 0 = 완성
stages = [
r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",  # 0
r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",  # 1
r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",  # 2
r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",  # 3
r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",  # 4
r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",  # 5
r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",  # 6
]

# ===== 문구 =====
msg_input = "알파벳 한 글자를 입력하세요: "
msg_invalid = "알파벳 한 글자만 입력해주세요."
msg_already = "이미 입력한 글자입니다: "
msg_correct = "정답! 단어에 있는 글자입니다: "
msg_wrong = "땡! 단어에 없는 글자입니다: "
msg_lives = "남은 목숨: "
msg_win = "축하합니다! 단어를 맞혔습니다!"
msg_lose = "게임 오버! 정답은: "

pick_word = random.choice(word_list)

game_over = False
lives = 6
your_choice = []
display = ["_"] * len(pick_word)

print(logo)

while not game_over:

    print(stages[lives])
    guess = input(msg_input).lower()

    # 입력 검증: 한 글자 + 문자(숫자/기호 X) 가 아니면 다시 입력받기
    if len(guess) != 1 or not guess.isalpha():
        print(msg_invalid)
        continue

    if guess in your_choice:
        print(msg_already + guess)
        print(" ".join(display))
    else:
        your_choice.append(guess)

        for i in range(len(pick_word)):
            if pick_word[i] == guess:
                display[i] = guess
            
        if guess not in pick_word:
            lives -= 1
        print(" ".join(display))
        
    if lives == 0:
        game_over = True
        print(stages[lives])
        print(msg_lose + pick_word)

    if "_" not in display:
        game_over = True
        print(msg_win)

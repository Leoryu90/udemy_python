from art import logo

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def caesar(text_input, shift_input, direction_state):
    change_text = ""

    # decode는 반대로 밀기 (반복문 전에 한 번만)
    if direction_state == "decode":
        shift_input *= -1

    for st in text_input:
        # 알파벳이 아니면(공백, 숫자, 기호) 그대로 붙이기
        if st not in alphabet:
            change_text += st
        else:
            shifted_position = alphabet.index(st) + shift_input
            shifted_position %= len(alphabet)
            change_text += alphabet[shifted_position]

    print(f"Here is the {direction_state}d result: {change_text}")


print(logo)

should_continue = True

while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(text_input=text, shift_input=shift, direction_state=direction)

    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
    if restart == "no":
        should_continue = False
        print("Goodbye")

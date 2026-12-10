alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

def encrypt(text_input, shift_input, direction_state):
    change_text = ""

    if direction_state == "encode":
        for st in text_input:
            change_text += alphabet[(alphabet.index(st) + shift_input) % 26]
    elif direction_state == "decode":
        for st in text_input:
            change_text += alphabet[(alphabet.index(st) - shift_input) % 26]

    print(change_text)

encrypt(text_input=text, shift_input=shift, direction_state=direction)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

def encrypt(text_input, shift_input):
    change_text = ""

    for st in text_input:
        shifted_position = alphabet.index(st) + shift_input
        shifted_position %= len(alphabet)
        change_text += alphabet[shifted_position]

    print(change_text)

def decrypt(text_input, shift_input):
    change_text = ""

    for st in text_input:
        shifted_position = alphabet.index(st) - shift_input
        shifted_position %= len(alphabet)
        change_text += alphabet[shifted_position]

    print(change_text)

if direction == "encode":
    encrypt(text_input=text, shift_input=shift)
elif direction == "decode":
    decrypt(text_input=text, shift_input=shift)
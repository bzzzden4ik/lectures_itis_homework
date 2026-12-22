KEY = 0x0F3112AB


def split_blocks(text):
    while len(text) % 4 != 0:
        text += ' '

    blocks = []
    for i in range(0, len(text), 4):
        blocks.append(text[i:i + 4])
    return blocks


def block_to_number(block):
    number = 0
    for char in block:
        number = (number << 16) | ord(char)
    return number


def number_to_block(number):
    block = ''
    for i in range(4):
        block = chr(number & 0xFFFF) + block
        number >>= 16
    return block


word = 'ИТИС чемпион'

encrypted = []
for block in split_blocks(word):
    encrypted.append(block_to_number(block) ^ KEY)

print('Зашифрованные числа:', *encrypted)

decrypted = ''
for number in encrypted:
    decrypted += number_to_block(number ^ KEY)

print('Расшифрованная строка:', decrypted)
def vigenere(message, key, direction=1):
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final_message = ''

    for char in message.lower():
        if not char.isalpha():
            final_message += char
        else:
            key_char = key[key_index % len(key)]
            key_index += 1

            offset = alphabet.index(key_char)
            index = alphabet.find(char)
            new_index = (index + offset * direction) % len(alphabet)
            final_message += alphabet[new_index]

    return final_message


def encrypt(message, key):
    return vigenere(message, key)


def decrypt(message, key):
    return vigenere(message, key, -1)


def get_valid_key(prompt):
    while True:
        key = input(prompt).strip().lower()
        if not key:
            print('  Key cannot be empty. Try again.')
        elif not key.isalpha():
            print('  Key must contain only letters. Try again.')
        else:
            return key


def get_mode():
    while True:
        mode = input('Mode — (e)ncrypt or (d)ecrypt: ').strip().lower()
        if mode in ('e', 'encrypt'):
            return 'encrypt'
        elif mode in ('d', 'decrypt'):
            return 'decrypt'
        else:
            print('  Enter "e" or "d".')


def main():
    print('\n=== Vigenère Cipher ===\n')

    mode = get_mode()
    message = input('Text: ').strip()

    if not message:
        print('  No text provided. Exiting.')
        return

    key = get_valid_key('Key: ')

    if mode == 'encrypt':
        result = encrypt(message, key)
        print(f'\n  Plaintext:  {message}')
        print(f'  Key:        {key}')
        print(f'  Ciphertext: {result}\n')
    else:
        result = decrypt(message, key)
        print(f'\n  Ciphertext: {message}')
        print(f'  Key:        {key}')
        print(f'  Plaintext:  {result}\n')


if __name__ == '__main__':
    main()

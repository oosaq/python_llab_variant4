def encryption(plainText, shift):
    cipherText = ""
    for ch in plainText:
        if ch.isalpha():
            if ch.islower():
                base = ord('a')
            else:
                base = ord('A')
            stayInAlphabet = (ord(ch) - base + shift) % 26 + base
            finalLetter = chr(stayInAlphabet)
            cipherText += finalLetter
        else:
            cipherText += ch
    return cipherText

shift = int(input("введи на скольео позиций будет смещен текст"))

with open("text.txt", "r", encoding="utf-8") as f:
    original_text = f.read()

encrypted_text = encryption(original_text, shift)

with open("cipher_text.txt", "w", encoding="utf-8") as f:
    f.write(encrypted_text)
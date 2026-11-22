# tamrin 1

def encrypt(plain_text, key):
    result = ""

    for char in plain_text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + key) % 26 + base)
            result += new_char
        else:
            result += char

    return result


def decrypt(cipher_text, key):
    return encrypt(cipher_text, -key)


text = input("Enter your text: ")
key = int(input("Enter the key: "))

encrypted = encrypt(text, key)
decrypted = decrypt(encrypted, key)

print("Encrypted text:", encrypted)
print("Decrypted text:", decrypted)


# tamrin 2

text = input("Enter a sentence: ")

words = text.lower().split()
print("Number of words:", len(words))

print("Number of characters:", len(text))

characters = {}

for char in text:
    if char != " ":
        if char in characters:
            characters[char] += 1
        else:
            characters[char] = 1

if characters:
    most_repeated = max(characters, key=characters.get)
    print("Most repeated character:", most_repeated)
    print("Repetition count:", characters[most_repeated])

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("Word repetitions:")

for word, count in word_count.items():
    print(word, ":", count)
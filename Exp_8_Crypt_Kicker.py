def decrypt(text, mapping):
    result = ""

    for ch in text:
        if 'A' <= ch <= 'Z':
            result += mapping[ch]
        else:
            result += ch

    return result


def main():
    print("Enter cipher mapping (26 letters for A-Z):")

    cipher = input().strip()

    mapping = {}

    for i in range(26):
        mapping[chr(ord('A') + i)] = cipher[i]

    reverse_mapping = {v: k for k, v in mapping.items()}

    print("Enter encrypted text:")
    text = input()

    decrypted = ""

    for ch in text:
        if ch in reverse_mapping:
            decrypted += reverse_mapping[ch]
        else:
            decrypted += ch

    print("\nDecrypted Text:")
    print(decrypted)


if __name__ == "__main__":
    main()

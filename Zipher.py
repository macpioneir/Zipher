def caesar_cipher_all(text, key, encrypt=True):
    result = ""
    shift = key if encrypt else -key
    for ch in text:
        if ch == " ":
            result += ch
        elif 32 <= ord(ch) <= 126:
            new_char = chr((ord(ch) - 32 + shift) % 95 + 32)
            result += new_char
        else:
            result += ch
    return result


def zigzag_convert(text, num_rows=3):
    if num_rows == 1 or num_rows >= len(text):
        return text

    rows = ['' for _ in range(num_rows)]
    cur_row, going_down = 0, False

    for ch in text:
        rows[cur_row] += ch
        if cur_row == 0 or cur_row == num_rows - 1:
            going_down = not going_down
        cur_row += 1 if going_down else -1

    return ''.join(rows)


def reverse_zigzag_convert(cipher_text, num_rows=3):
    if num_rows == 1 or num_rows >= len(cipher_text):
        return cipher_text

    zigzag_order = []
    cur_row, going_down = 0, False
    for _ in cipher_text:
        zigzag_order.append(cur_row)
        if cur_row == 0 or cur_row == num_rows - 1:
            going_down = not going_down
        cur_row += 1 if going_down else -1

    row_counts = [zigzag_order.count(i) for i in range(num_rows)]

    rows = {}
    idx = 0
    for i in range(num_rows):
        count = row_counts[i]
        rows[i] = cipher_text[idx:idx + count]
        idx += count

    result = ''
    row_cursors = [0] * num_rows
    for row in zigzag_order:
        result += rows[row][row_cursors[row]]
        row_cursors[row] += 1

    return result


def run_cipher():
    print("=== ZIPHER ENCRYPTION TOOL ===")
    DEFAULT_ROWS = 3

    while True:
        user_cipher = input("\nENTER TEXT: ")

        print("\nChoose an option:")
        print("1: Encrypt")
        print("2: Decrypt")
        print("0: Exit")

        try:
            choice = int(input("Your choice: "))
            if choice == 0:
                print("Goodbye!")
                break
            elif choice in (1, 2):
                key = int(input("Enter Caesar Cipher key (number): "))

                if choice == 1:
                    encrypted = caesar_cipher_all(user_cipher, key, encrypt=True)
                    twisted = zigzag_convert(encrypted, DEFAULT_ROWS)
                    print(f"\n🔒 Encrypted Output: {twisted}")
                else:
                    unzigzagged = reverse_zigzag_convert(user_cipher, DEFAULT_ROWS)
                    decrypted = caesar_cipher_all(unzigzagged, key, encrypt=False)
                    print(f"\n🔓 Decrypted Output: {decrypted}")
            else:
                print("Invalid choice. Please enter 1, 2, or 0.")
        except ValueError:
            print("Invalid input. Please enter numbers only.")

        while True:
            retry = input("\nWould you like to try again? (y/n): ").lower()
            if retry == 'y':
                break
            elif retry == 'n':
                print("Thank you for using ZIPHER. Goodbye!")
                return
            else:
                print("Invalid input. Please enter 'y' or 'n'.")


run_cipher()

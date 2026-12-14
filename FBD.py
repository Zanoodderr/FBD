from string import ascii_lowercase, ascii_uppercase

message = input()

frequencies = [
    8.08, 1.67, 3.18, 3.99, 12.56, 2.17,
    1.80, 5.27, 7.24, 0.14, 0.63, 4.04,
    2.60, 7.38, 7.47, 1.91, 0.09, 6.42,
    6.59, 9.15, 2.79, 1.00, 1.89, 0.21,
    1.65, 0.07
]


def decode(text, shift):
    result = ""

    for char in text:
        if char in ascii_lowercase:
            alphabet = ascii_lowercase
        elif char in ascii_uppercase:
            alphabet = ascii_uppercase
        else:
            result += char
            continue

        index = alphabet.index(char)
        new_index = (index - shift) % 26
        result += alphabet[new_index]

    return result


def calculate_score(text):
    text = text.lower()
    total_letters = sum(text.count(letter) for letter in ascii_lowercase)
    score = 0

    if total_letters == 0:
        return 0

    for index, letter in enumerate(ascii_lowercase):
        observed = text.count(letter)
        expected = total_letters * frequencies[index] / 100

        score += (observed - expected) ** 2 / expected

    return score


best_message = message
best_score = float("inf")

# Try every possible shift
for shift in range(26):
    decoded_message = decode(message, shift)
    score = calculate_score(decoded_message)

    # Remember the message with the lowest score
    if score < best_score:
        best_score = score
        best_message = decoded_message

print(best_message)
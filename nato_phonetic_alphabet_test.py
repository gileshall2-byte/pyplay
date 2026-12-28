"""Simple utility to test knowledge of the NATO phonetic alphabet by asking the user
to spell a random word using it."""

from random import choice, uniform
from utilities import NATO_PHONETIC_ALPHABET, common_words_from_texts

WORDS = common_words_from_texts(1000, ignore=['Les', 'war', 'brothers'])

def test_nato_phonetic_alphabet(goes:int=5):
    """Take a random word and ask user to spell it using the NATO phonetic alphabet."""
    correct_count = 0
    for __ in range(goes):
        if uniform(0, 1) < 0.3:
            # select a single random letter to test knowledge of the alphabet itself
            word = choice(list(NATO_PHONETIC_ALPHABET.keys()))
            expected = [NATO_PHONETIC_ALPHABET[word]]
            print(f'Please give the NATO phonetic equivalent of \"{word}\".')

        else:
            # select a random word and ask user to spell it using the NATO phonetic alphabet
            while True:
                word = choice(WORDS)[0]
                expected = [
                    NATO_PHONETIC_ALPHABET[letter.upper()] for letter in word
                        if letter.upper() in NATO_PHONETIC_ALPHABET]
                if len(expected) == len(word):
                    print(f'Please spell the word "{word}" using the NATO phonetic alphabet.')
                    break

        while True:
            user_input = input('Your answer: ').strip().split()
            if len(user_input) != len(expected):
                print(f'Expected {len(expected)} words, but got {len(user_input)}, try again.')
                continue

            for indx, word in enumerate(user_input):
                user_input[indx] = word.lower()

            if compare_phrase(user_input, expected):
                print('Correct!')
                correct_count += 1
            else:
                print(f'Expected: "{expected}",\nbut got : "{user_input}"')

            break

    print(f'You got {correct_count} out of {goes} correct: {correct_count/goes:.0%}')


def compare_phrase(user_input:list[str], expected:list[str|set]) -> bool:
    """Compare the user input with the expected answer, allowing for multiple correct answers."""
    for user_word, expected_word in zip(user_input, expected):
        if isinstance(expected_word, set):
            if user_word.lower() not in expected_word:
                return False
        else:
            if user_word.lower() != expected_word:
                return False

    return True

if __name__ == "__main__":
    test_nato_phonetic_alphabet()

'''Useful utilities'''
import os
import re
import logging
import pickle
from collections import Counter
from random import choice
from logging import info

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s:%(levelname)s: %(message)s')

NATO_PHONETIC_ALPHABET = {
    'A': {'alpha', 'alfa'},
    'B': 'bravo',
    'C': {'charlie', "charley"},
    'D': 'delta',
    'E': 'echo',
    'F': 'foxtrot',
    'G': 'golf',
    'H': 'hotel',
    'I': 'india',
    'J': 'juliet',
    'K': 'kilo',
    'L': 'lima',
    'M': 'mike',
    'N': 'november',
    'O': 'oscar',
    'P': 'papa',
    'Q': 'quebec',
    'R': 'romeo',
    'S': 'sierra',
    'T': 'tango',
    'U': 'uniform',
    'V': 'victor',
    'W': {'whiskey', 'whisky'},
    'X': {'x-ray', 'xray'},
    'Y': 'yankee',
    'Z': 'zulu'
}

BOOKS_ROOT = '../books'

def doubles_in_words(max_word_length:int|None=None) -> tuple[list, dict]:
    """Find words with double letters"""
    words = common_words_from_texts(1000, 5)
    double_counter = Counter()
    double_words = {}
    for word, _ in words:
        if max_word_length and len(word) > max_word_length:
            continue
        for i in range(len(word) - 1):
            if word[i] == word[i + 1]:
                double = f'{word[i]}{word[i]}'
                double_counter.update(double)
                if double not in double_words:
                    double_words[double] = []
                double_words[double].append(word)

    return double_counter.most_common(10), double_words

def fetch_text_word_counts() -> dict[str, Counter]:
    """Fetch a cached word count by text from a file"""
    file_path = os.path.join(BOOKS_ROOT, 'cache_word_count.pkl')
    if not os.path.exists(file_path):
        return {}

    with open(file_path, 'rb') as f:
        return pickle.load(f)

def store_cached_word_count(word_counts: dict[str, Counter]):
    """Store a cached word count by text to a file"""
    file_path = os.path.join(BOOKS_ROOT, 'cache_word_count.pkl')
    with open(file_path, 'wb') as f:
        pickle.dump(word_counts, f)

def common_words_from_texts(num_words:int=3000, num_texts:int|None=None, ignore:list[str]|None=None) -> list[str]:
    """Extract common words from all text files in the BOOKS_ROOT directory"""
    print(f'Finding the {num_words} most common words in the books directory: {BOOKS_ROOT}')

    # fetch cached word counts
    text_counter = 0
    text_word_counter = fetch_text_word_counts()
    word_count = Counter()

    if not os.path.exists(BOOKS_ROOT):
        raise FileNotFoundError(f"Books directory {BOOKS_ROOT} does not exist.")

    if ignore is not None and isinstance(ignore, str):
        ignore = [ignore]

    for root, __dirs, files in os.walk(BOOKS_ROOT):
        for file in files:
            if not file.endswith('.txt'):
                continue

            do_ignore = False
            for ignore_word in ignore or []:
                if re.search(rf'\b{re.escape(ignore_word.lower())}\b', file.lower(), re.IGNORECASE):
                    info('ignoring %s due to ignore word "%s"', file, ignore_word)
                    do_ignore = True
                    break

            if do_ignore:
                continue

            if file in text_word_counter:
                info('using cached word count for %s', file)
                word_count.update(text_word_counter[file])
                text_counter += 1
                continue

            with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                info('reading %s', file.split('.')[0])
                text = f.read()
                words = words_from_text(text)
                text_word_counter[file] = Counter(word.lower() for word in words if word.isalpha())
                word_count.update(text_word_counter[file])
                text_counter += 1
                if num_texts and text_counter >= num_texts:
                    break

        if num_texts and text_counter >= num_texts:
            break


    # store cached word counts
    store_cached_word_count(text_word_counter)

    info('Found %d different words in a total of %d commonly used words in %d texts',
         len(word_count), sum(word_count.values()), text_counter)

    result = word_count.most_common(num_words)

    return result

def word_streams_from_texts(words_per_stream:int|range, number_of_streams:int) -> tuple[int, list[str]]:
    """Create word streams from texts"""
    streams = []
    texts = []
    for root, dirs, files in os.walk(BOOKS_ROOT):
        for file in files:
            if not file.endswith('.txt'):
                continue
            texts.append(os.path.join(root, file))

    text = choice(texts)
    print(f'Creating word streams from {text}')
    with open(text, 'r', encoding='utf-8') as f:
        content = f.read()
        words = words_from_text(content)

    for _ in range(number_of_streams):
        num_words_per_stream = choice(words_per_stream) if isinstance(words_per_stream, range) else words_per_stream
        start_position = choice(range(0, len(words) - num_words_per_stream))
        stream_words = words[start_position:start_position + num_words_per_stream]
        streams.append((start_position, '.'.join(stream_words)))

    return streams

def remove_non_alpha_from_word(word: str) -> str:
    """Remove non-alphabetic characters from a word"""
    return ''.join(c for c in word if c.isalpha())

def words_from_text(text: str) -> list:
    """Extract words from a given text"""
    return [remove_non_alpha_from_word(word) for word in text.split()]

if __name__ == '__main__':
    # Example usage
    print(doubles_in_words(max_word_length=5))
    # print(common_words_from_texts(10))
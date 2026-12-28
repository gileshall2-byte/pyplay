"""Generate a random password with a given length and complexity."""
import random
from utilities import common_words_from_texts, word_streams_from_texts
WORDS = tuple(zip(*common_words_from_texts(3000)))

def passwd_from_num_words(num_words: int) -> str:
    """Generate a random password from a list of words"""
    pwd = ''
    while not (4*num_words < len(pwd) < 8 * num_words):
        pwd = '.'.join(random.choices(WORDS[0], weights=WORDS[1], k=num_words))

    return pwd

def passwd_from_common_words(length: int) -> str:
    """Generate a random password from a list of words"""
    pwd = ''
    while len(pwd) != length:
        pwd = ''
        pwd_parts = []
        while len(pwd) < length:
            pwd_parts.append(random.choices(WORDS[0], weights=WORDS[1], k=1)[0])
            pwd = '.'.join(pwd_parts)

    return pwd

# for i in range(5):
#     print('\t'.join(passwd_from_common_words(16) for _ in range(5)))

streams = word_streams_from_texts(range(4, 7), 20)
for s in streams:
    print(s)

# for i in range(5):
#     print(passwd_from_num_words(5))


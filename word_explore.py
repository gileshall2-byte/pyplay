"""Somewhere to explore properties of words."""
from utilities import common_words_from_texts

WORDS = tuple(zip(*common_words_from_texts(3000)))


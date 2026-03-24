"""
String Utilities Package
Handige functies voor string validatie, formatting en analyse.
"""
__version__ = "1.0.0"

# Het puntje voor de bestandsnaam betekent: "Kijk in DEZE map"
from .validators import is_email, is_palindrome, is_strong_password
from .formatters import title_case, snake_case, camel_case
from .analyzers import count_words, count_vowels, most_common_char

# __all__ vertelt Python welke functies beschikbaar zijn als iemand 'from string_utils import *' gebruikt
__all__ = [
    'is_email', 'is_palindrome', 'is_strong_password',
    'title_case', 'snake_case', 'camel_case',
    'count_words', 'count_vowels', 'most_common_char'
]
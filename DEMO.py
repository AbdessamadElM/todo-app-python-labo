"""Demo van string_utils package."""
from string_utils import *

print("=== Validators ===")
print(f"is_email('test@ap.be'): {is_email('test@ap.be')}")
print(f"is_palindrome('racecar'): {is_palindrome('racecar')}")

print("\n=== Formatters ===")
print(f"snake_case('Hello World'): {snake_case('Hello World')}")

print("\n=== Analyzers ===")
text = "Hello beautiful world"
print(f"count_vowels('{text}'): {count_vowels(text)}")
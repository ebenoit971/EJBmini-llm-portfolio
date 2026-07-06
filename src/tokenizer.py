"""
tokenizer.py

Provides a simple character-level tokenizer for the EJB Mini LLM.
"""

import string


class CharacterTokenizer:
    """
    A character-level tokenizer.

    The tokenizer creates a vocabulary containing characters from
    the training dataset, plus uppercase letters, lowercase letters,
    digits, and common punctuation.
    """

    def __init__(self, text):
        """
        Initialize the tokenizer.
        """

        # Start with characters found in the training text.
        characters = set(text)

        # Add common characters so user input is less likely to crash.
        characters.update(string.ascii_lowercase)
        characters.update(string.ascii_uppercase)
        characters.update(string.digits)
        characters.update(" .,!?;:'\"()-\n")

        # Build a sorted vocabulary.
        self.characters = sorted(list(characters))

        # Map each character to a unique integer.
        self.char_to_index = {
            char: index
            for index, char in enumerate(self.characters)
        }

        # Map each integer back to its character.
        self.index_to_char = {
            index: char
            for index, char in enumerate(self.characters)
        }

    def encode(self, text):
        """
        Convert text into integer token IDs.
        """
        return [self.char_to_index[c] for c in text]

    def decode(self, numbers):
        """
        Convert token IDs back into readable text.
        """
        return "".join(
            self.index_to_char[n]
            for n in numbers
        )

    def vocabulary_size(self):
        """
        Return the number of unique characters.
        """
        return len(self.characters)

"""
tokenizer.py

Provides a simple character-level tokenizer for the EJB Mini LLM.

The tokenizer is responsible for:
    - Building a vocabulary from the training dataset.
    - Converting text into integer token IDs (encoding).
    - Converting token IDs back into readable text (decoding).

This tokenizer serves as the foundation for the language model.
Future versions may replace it with a word-level or subword tokenizer.
"""


class CharacterTokenizer:
    """
    A character-level tokenizer.

    The tokenizer creates a vocabulary containing every unique
    character found in the training dataset.
    """

    def __init__(self, text):
        """
        Initialize the tokenizer.

        Args:
            text (str):
                Training text used to build the vocabulary.
        """

        # Build a sorted vocabulary of unique characters.
        self.characters = sorted(list(set(text)))

        # Map each character to a unique integer.
        self.char_to_index = {
            char: index
            for index, char in enumerate(self.characters)
        }

        # Map each integer back to its corresponding character.
        self.index_to_char = {
            index: char
            for index, char in enumerate(self.characters)
        }

    def encode(self, text):
        """
        Convert text into integer token IDs.

        Args:
            text (str):
                Text to encode.

        Returns:
            list[int]:
                Encoded token IDs.
        """
        return [self.char_to_index[c] for c in text]

    def decode(self, numbers):
        """
        Convert token IDs back into readable text.

        Args:
            numbers (list[int]):
                Encoded token IDs.

        Returns:
            str:
                Decoded text.
        """
        return "".join(
            self.index_to_char[n]
            for n in numbers
        )

    def vocabulary_size(self):
        """
        Return the number of unique characters.

        Returns:
            int:
                Vocabulary size.
        """
        return len(self.characters)

"""
main.py

Mini LLM Portfolio Project - v0.2.0

This script verifies that:
1. The training text loads correctly.
2. The tokenizer builds a character vocabulary.
3. Text can be encoded into integer tokens.
4. Integer tokens can be decoded back into readable text.
5. Users can enter their own text to test the tokenizer.
"""

from src.data_loader import TextDataset
from src.tokenizer import CharacterTokenizer


def main():
    # Load the training text
    dataset = TextDataset("data/input.txt")
    text = dataset.get_text()

    # Build the tokenizer
    tokenizer = CharacterTokenizer(text)

    # Display project header
    print("=" * 60)
    print("EJB Mini LLM - Version 0.2.0")
    print("=" * 60)
    print()

    # Display dataset information
    print("Training Dataset:")
    print(text)

    print("\nVocabulary Size:")
    print(tokenizer.vocabulary_size())

    # Encode and decode the full training dataset
    encoded = tokenizer.encode(text)
    decoded = tokenizer.decode(encoded)

    print("\nEncoded Training Text:")
    print(encoded)

    print("\nDecoded Training Text:")
    print(decoded)

    # Allow the user to test the tokenizer
    user_text = input("\nEnter text to encode: ")

    encoded_user = tokenizer.encode(user_text)
    decoded_user = tokenizer.decode(encoded_user)

    print("\nEncoded:")
    print(encoded_user)

    print("\nDecoded:")
    print(decoded_user)

    print("\n✓ Tokenization completed successfully!")


if __name__ == "__main__":
    main()

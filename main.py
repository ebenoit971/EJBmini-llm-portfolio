"""
main.py

This file serves as a simple test harness for Version 0.1.0 of the
EJB Mini LLM project.

Goal verify:
1. The training text is loaded correctly.
2. The tokenizer builds a character vocabulary.
3. Text can be encoded into integer tokens.
4. Integer tokens can be decoded back into the original text.
"""

# Import the dataset loader and tokenizer classes.
from src.data_loader import TextDataset
from src.tokenizer import CharacterTokenizer


# ------------------------------------------------------------
# Load the training dataset from the input text file.
# ------------------------------------------------------------
dataset = TextDataset("data/input.txt")
text = dataset.get_text()


# ------------------------------------------------------------
# Create a tokenizer using the loaded training text.
# The tokenizer builds a vocabulary of every unique character
# found in the dataset.
# ------------------------------------------------------------
tokenizer = CharacterTokenizer(text)


# ------------------------------------------------------------
# Select a small sample from the dataset to test the tokenizer.
# Using text directly from the dataset guarantees every
# character exists in the vocabulary.
# ------------------------------------------------------------
sample = text[:30]


# ------------------------------------------------------------
# Encode the sample into integer tokens, then decode those
# tokens back into readable text.
# ------------------------------------------------------------
encoded = tokenizer.encode(sample)
decoded = tokenizer.decode(encoded)


# ------------------------------------------------------------
# Display the results to verify that each component works
# correctly before building the language model.
# ------------------------------------------------------------
print("Dataset Preview:")
print(text[:100])

print("\nVocabulary Size:")
print(tokenizer.vocabulary_size())

print("\nEncoded Sample:")
print(encoded)

print("\nDecoded Sample:")
print(decoded)
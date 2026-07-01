"""
data_loader.py

Provides a simple text loader for the EJB Mini LLM.

This module is responsible for reading the training dataset
from disk and making it available to the tokenizer and model.
"""

from pathlib import Path


class TextDataset:
    """
    Loads the training dataset from a text file.
    """

    def __init__(self, file_path):
        """
        Initialize the dataset loader.

        Args:
            file_path (str):
                Path to the training text file.
        """

        self.file_path = Path(file_path)
        self.text = self.load_text()

    def load_text(self):
        """
        Read the contents of the training file.

        Returns:
            str:
                Complete contents of the text file.
        """

        with open(self.file_path, "r", encoding="utf-8") as file:
            return file.read()

    def get_text(self):
        """
        Return the loaded training text.

        Returns:
            str:
                Training dataset.
        """

        return self.text

# EJB Mini LLM Portfolio

A miniature GPT-style character-level language model built from scratch using **Python**. This project is being developed incrementally to demonstrate the core components of a modern Large Language Model (LLM), from data preprocessing to text generation.

> **Current Version:** v0.2.0

---

# Project Goal

The purpose of this project is to learn how Large Language Models work by implementing each major component from scratch rather than relying on high-level libraries.

Each version introduces one new capability, allowing the project to grow into a complete character-level language model.

---

# Current Features

### ✅ Version 0.1.0

- Project structure
- Training dataset loader
- Character-level tokenizer
- Text encoding
- Text decoding

### ✅ Version 0.2.0

- Interactive command-line interface
- Expanded vocabulary
- Uppercase letter support
- Lowercase letter support
- Numeric digit support
- Common punctuation support
- Full training dataset verification

---

# Project Structure

```
EJBmini-llm-portfolio/
│
├── data/
│   └── input.txt
│
├── src/
│   ├── data_loader.py
│   └── tokenizer.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Example Output

```text
============================================================
EJB Mini LLM - Version 0.2.0
============================================================

Training Dataset:
Artificial intelligence is changing the way people learn...

Vocabulary Size:
75

Enter text to encode:
Artificial Intelligence

Encoded:
[23, 66, 68, 57, 54, ...]

Decoded:
Artificial Intelligence

✓ Tokenization completed successfully!
```

---

# Technologies Used

- Python 3
- Git
- GitHub

**Coming Soon**

- PyTorch

---

# Development Roadmap

## Completed

- [x] Dataset Loader
- [x] Character Tokenizer
- [x] Interactive Tokenizer

## In Progress

- [ ] Training Sequence Generator

## Planned

- [ ] PyTorch Dataset
- [ ] Neural Network
- [ ] Training Loop
- [ ] Loss Visualization
- [ ] Text Generation
- [ ] Model Checkpoint Saving

---

# Version History

## v0.2.0

- Added interactive tokenizer
- Expanded tokenizer vocabulary
- Added uppercase support
- Added digit support
- Improved console output

## v0.1.0

- Initial project structure
- Character tokenizer
- Dataset loader

---

# Future Goals

By version **1.0.0**, this project will include:

- Character-level tokenizer
- Neural network built with PyTorch
- Model training
- Text generation
- Configurable hyperparameters
- Saved model checkpoints

---

# Author

**Edward Benoit**

Bachelor of Science in Computer Science  
Southern New Hampshire University

GitHub:
https://github.com/ebenoit971

# CodeNova Task 1 - Cryptographic Hash Utility

## Overview

This project is a Python-based cryptographic utility that provides hashing, secure salt generation, password-based key derivation, HMAC authentication, and file integrity verification.

## Features

- Generate SHA-256 and SHA-512 hashes for text.
- Calculate hashes for files.
- Generate a secure random salt using Python's secrets module.
- Derive keys using PBKDF2-HMAC-SHA256.
- Generate and verify HMAC-SHA256.
- Verify file integrity using SHA-256 checksums.

## Technologies Used

- Python
- hashlib
- secrets
- hmac
- unittest

## Project Structure

```text
CodeNova_Task1/
├── samples/
│   └── sample.txt
├── reports/
├── main.py
├── test_crypto.py
└── README.md
```

## How to Run

1. Open the project folder in VS Code.
2. Activate the Python virtual environment.
3. Run the program:

```bash
python main.py
```

4. Select an option from the menu.

## Run Automated Tests

Run the following command in the terminal:

```bash
python -m unittest -v test_crypto.py
```

## Security Notes

- Secure random salts are generated using Python's secrets module.
- PBKDF2 uses SHA-256 with 600,000 iterations.
- HMAC verification uses constant-time comparison.
- File integrity is checked using SHA-256.

## Author

CodeNova Task 1

## Project Screenshot

![GitHub Repository](screenshots/github_repository.png)

## Test Results

All 6 unit tests passed successfully.

![Unit Test Results](screenshots/test_results.png)

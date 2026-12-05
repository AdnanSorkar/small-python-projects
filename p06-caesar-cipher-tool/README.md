# Caesar Cipher Tool

A Python-based command-line application for encrypting and decrypting text using the Caesar cipher algorithm.

## Features

- Encrypts and decrypts text using a shift key.
- Supports both uppercase and lowercase letters.
- Preserves spaces, numbers, and special characters.
- Handles alphabet wrap-around.
- Validates user input and shift key values.
- Provides an interactive menu for selecting operations.

## Project Structure

```text
p06-caesar-cipher-tool/
├── docs/
│   └── test_cases.md
├── .gitignore
├── cipher.py
├── main.py
└── README.md
```

| File | Description |
|---|---|
| `main.py` | Handles the application workflow, user interaction, and input validation. |
| `cipher.py` | Implements the encryption and decryption functions. |
| `docs/test_cases.md` | Contains test cases for verifying application functionality. |
| `.gitignore` | Specifies files and directories excluded from version control. |

## Requirements

- Python 3.x

No third-party packages are required.

## Getting Started

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project directory**

```bash
cd p06-caesar-cipher-tool
```

**3. Run the application**

```bash
python main.py
```

## Usage

After launching the application, select an operation from the menu:

| Option | Operation |
|---|---|
| 1 | Encrypt text |
| 2 | Decrypt text |
| 3 | Exit |

Enter the message and a shift key between 1 and 25 when prompted.

## Example

**Encryption**

```text
Enter message to encrypt: Hello, Dhaka!
Enter shift key (1-25): 3
Encrypted message: Khoor, Gkdnd!
```

**Decryption**

```text
Enter message to decrypt: Khoor, Gkdnd!
Enter shift key (1-25): 3
Decrypted text: Hello, Dhaka!
```

## Algorithm Overview

The Caesar cipher is a substitution cipher that shifts each alphabetic character by a fixed number of positions.

For encryption, the shift key is added to each character's alphabet position. For decryption, the same key is subtracted.

The modulo operator (`% 26`) ensures that characters wrap around the alphabet when a shift exceeds the end of the alphabet.

Non-alphabetic characters remain unchanged.

## Concepts Applied

- Python functions and modules
- String manipulation and iteration
- Conditional statements
- User input and validation
- Exception handling
- Character encoding and conversion (`ord()` and `chr()`)
- Modulo arithmetic
- String methods

## Testing

Test cases covering encryption, decryption, alphabet wrap-around, input validation, and other expected behaviors are documented in [`docs/test_cases.md`](docs/test_cases.md).

## Security Notice

The Caesar cipher is a classical encryption technique intended for educational purposes. It provides no meaningful protection for sensitive information and should not be used in production security systems.
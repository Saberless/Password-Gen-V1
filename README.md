# Password Generator

A secure, command-line password generation tool that creates strong, randomized passwords with customizable options.

## Features

- **Cryptographically Secure**: Uses Python's `secrets` module for secure random generation
- **Customizable Options**:
  - Adjustable password length (1-256 characters)
  - Optional special characters (!#$*()?)
  - Optional numeric inclusion
  - Full alphabet coverage (uppercase and lowercase)
- **File Management**: Save generated passwords directly to `.txt` files
- **Interactive CLI**: User-friendly command-line interface with validation

## Installation

### Requirements
- Python 3.6+
- No external dependencies (uses only Python standard library)

### Setup

1. Clone or download this repository
2. Install the project in editable mode from the `PasswordGenV1` folder:
  ```bash
  python -m pip install -e .
  ```
3. The password save directory is created automatically the first time you save a password.

## Usage

Run the program from the project folder:
```bash
python password_generator.py
```

Or run it from any terminal after installation without relying on PATH:
```bash
python -m password_generator
```

If your Python Scripts directory is on PATH, you can also use:
```bash
password-generator
```

### Commands

- **`new` or `n`**: Generate a new password with your specified preferences
- **`save` or `s`**: Save the current password to a file
- **`quit` or `q`**: Exit the program

### Example Workflow

```
PASSWORD GENERATOR
==================================================
Generate secure, random passwords with custom options.

--------------------------------------------------
Available Commands:
  'new'  - Generate a new password
  'save' - Save the current password to a file
  'quit' - Exit the program
--------------------------------------------------

Enter command: new

==================================================
Generating New Password
==================================================
Enter desired password length (1-256): 16
Include special characters !#$*()? (yes/no): yes
Include numbers (0-9)? (yes/no): yes

✓ Password generated successfully!
Generated password: aB3c!De*Fg9Hi#Jk

--------------------------------------------------
Available Commands:
  'new'  - Generate a new password
  'save' - Save the current password to a file
  'quit' - Exit the program
--------------------------------------------------

Current password: aB3c!De*Fg9Hi#Jk

Enter command: save
Enter filename (without extension): my_password
Save password as 'my_password.txt'? (yes/no): yes
✓ Password saved successfully to: D:\Wokstation\Python Tools\pswd\my_password.txt

Password cleared from memory.
```

## Security Considerations

- Passwords are cleared from program memory after saving
- Uses `secrets.choice()` for cryptographic randomness
- Save files containing passwords should be stored securely
- Never share generated passwords over insecure channels

## Code Quality

- Full type hints for better code maintainability
- Comprehensive docstrings following Google style
- Proper exception handling
- Input validation for all user inputs
- Constants clearly defined at module level

## Author

Jean-Luc Vienneau (2025-04-04)

## License

MIT License - Feel free to use for personal or commercial projects.

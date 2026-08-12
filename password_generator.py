"""
Password Generator - A secure password generation tool.

This module provides a command-line interface for generating strong,
customizable passwords with options for special characters and numbers.
Generated passwords can be saved to files for later reference.

Author: Jean-Luc Vienneau
Date: 2025-04-04
"""

import secrets
import string
from pathlib import Path
from typing import Optional

# Configuration
SAVE_DIR = Path(__file__).parent / "pswd"  # Resolves to script directory
SPECIAL_CHARS = "!#$*()?"
MIN_PASSWORD_LENGTH = 12
MAX_PASSWORD_LENGTH = 256


def get_int(prompt: str = "Please enter a number: ") -> Optional[int]:
    """
    Prompt user for integer input with validation.

    Args:
        prompt: The message to display to the user.

    Returns:
        The integer entered by the user, or None if user enters 'q'.

    Raises:
        ValueError: If input cannot be converted to integer.
    """
    while True:
        try:
            user_input = input(prompt).strip()
            if user_input.lower() == 'q':
                return None
            value = int(user_input)
            return value
        except ValueError:
            print("Error: Please enter a valid integer (or 'q' to quit).\n")


def get_bool(prompt: str = "Enter 'yes' or 'no': ") -> Optional[bool]:
    """
    Prompt user for yes/no confirmation.

    Args:
        prompt: The message to display to the user.

    Returns:
        True for yes, False for no, or None if user enters 'q'.
    """
    while True:
        user_input = input(prompt).strip().lower()
        if user_input == 'q':
            return None
        if user_input in ('yes', 'y'):
            return True
        if user_input in ('no', 'n'):
            return False
        print("Error: Please enter 'yes'/'y' or 'no'/'n' (or 'q' to quit).\n")



def print_commands() -> None:
    """Display available commands to the user."""
    print("\n" + "-" * 50)
    print("Available Commands:")
    print("  'new'  - Generate a new password")
    print("  'save' - Save the current password to a file")
    print("  'quit' - Exit the program")
    print("-" * 50)


def generate_new_password() -> str:
    """
    Interactively generate a new password based on user preferences.

    Returns:
        A randomly generated password string.

    Raises:
        SystemExit: If user enters 'q' at any prompt.
    """
    print("\n" + "=" * 50)
    print("Generating New Password")
    print("=" * 50)

    # Get password length
    while True:
        password_len = get_int(f"Enter desired password length ({MIN_PASSWORD_LENGTH}-{MAX_PASSWORD_LENGTH}): ")
        if password_len is None:
            raise SystemExit("Password generation cancelled.")
        if MIN_PASSWORD_LENGTH <= password_len <= MAX_PASSWORD_LENGTH:
            break
        print(f"Error: Password length must be between {MIN_PASSWORD_LENGTH} and {MAX_PASSWORD_LENGTH}.\n")

    # Build character pool
    char_pool = list(string.ascii_letters + string.digits)

    # Ask about special characters
    include_special = get_bool(
        f"Include special characters {SPECIAL_CHARS}? (yes/no): "
    )
    if include_special is None:
        raise SystemExit("Password generation cancelled.")
    if include_special:
        char_pool.extend(list(SPECIAL_CHARS))

    # Ask about numbers (already included, just confirm)
    include_numbers = get_bool("Include numbers (0-9)? (yes/no): ")
    if include_numbers is None:
        raise SystemExit("Password generation cancelled.")
    if not include_numbers:
        char_pool = [c for c in char_pool if not c.isdigit()]

    # Generate password using cryptographically secure random
    password = ''.join(secrets.choice(char_pool) for _ in range(password_len))
    print(f"\n✓ Password generated successfully!")
    return password



def save_password(password: Optional[str], filename: str) -> bool:
    """
    Save a password to a file.

    Args:
        password: The password to save.
        filename: The filename (without extension) to save to.

    Returns:
        True if save was successful, False otherwise.
    """
    if password is None:
        print("Error: No password to save. Please generate a password first.\n")
        return False

    try:
        # Ensure directory exists
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
        filepath = SAVE_DIR / filename

        with open(filepath, 'w') as f:
            f.write(password)

        print(f"✓ Password saved successfully to: {filepath}\n")
        return True
    except IOError as e:
        print(f"Error: Could not save password to file. {e}\n")
        return False


def get_filename() -> Optional[str]:
    """
    Prompt user for a filename to save password to.

    Returns:
        The filename with .txt extension, or None if cancelled.
    """
    while True:
        filename = input("Enter filename (without extension): ").strip()
        if not filename:
            print("Error: Filename cannot be empty.\n")
            continue

        # Sanitize filename
        filename = filename.replace('/', '_').replace('\\', '_')
        full_filename = filename + ".txt"

        confirm = get_bool(f"Save password as '{full_filename}'? (yes/no): ")
        if confirm is None:
            return None
        if confirm:
            return full_filename
        print("")



def main() -> None:
    """Main program loop for the password generator."""
    print("\n" + "=" * 50)
    print(" " * 10 + "PASSWORD GENERATOR")
    print("=" * 50)
    print("Generate secure, random passwords with custom options.\n")

    password: Optional[str] = None

    while True:
        print_commands()

        if password is not None:
            print(f"\nCurrent password: {password}")

        command = input("\nEnter command: ").strip().lower()

        if command in ('new', 'n'):
            try:
                password = generate_new_password()
                print(f"Generated password: {password}\n")
            except SystemExit as e:
                print(f"\n{e}\n")
                continue

        elif command in ('save', 's'):
            if password is None:
                print("Error: No password to save. Please generate a password first (use 'new').\n")
            else:
                filename = get_filename()
                if filename:
                    if save_password(password, filename):
                        password = None
                        print("Password cleared from memory.\n")

        elif command in ('quit', 'q', 'exit'):
            print("\n✓ Goodbye!\n")
            break

        else:
            print("Error: Unknown command. Please try again.\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ Program interrupted by user. Goodbye!\n")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}\n")
        raise
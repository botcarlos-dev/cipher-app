"""
Playfair Cipher Module
---------------------

This module provides functions to perform Playfair cipher encryption or decryption
using a table-based substitution system. It includes:

- Input validation (ASCII characters, table consistency)
- Digraph construction according to Playfair rules
- Encryption and decryption operations
- Safe file I/O using FileManager
- Exception handling with ValidationError

Functions
---------
run_playfair(operation_type, message_file, table_file, output_file)
    Encrypts or decrypts a message using Playfair cipher.

parse_table(lines)
    Parses a table file into a list of rows, removing empty lines.

validate_table(table)
    Validates the Playfair table: row length, uniqueness, visible ASCII.

build_alphabet_from_table(table)
    Constructs the alphabet string from the table.

normalize_case_to_table(message, table)
    Normalizes message case to match table casing.

build_playfair_digraphs(message, filler="X")
    Builds digraphs from message according to Playfair rules.

all_visible_ascii(strings)
    Checks that all characters in strings are visible ASCII.
"""

from src.io.file_manager import FileManager
from src.io.validators import ValidationError


def run_playfair(operation_type, message_file, table_file, output_file):
    """
    Encrypt or decrypt a message using the Playfair cipher.

    Parameters
    ----------
    operation_type : str
        "encrypt" or "decrypt".
    message_file : str
        Path to the input message file (plaintext or ciphertext).
    table_file : str
        Path to the Playfair table file.
    output_file : str
        Path to save the result.

    Returns
    -------
    str
        The encrypted or decrypted message.

    Raises
    ------
    ValidationError
        If the table or message contains invalid characters, duplicates, or inconsistent rows.
    ValueError
        If the operation_type is invalid.
    """
    # 1. Read input files
    table_lines = FileManager.read_file(table_file).splitlines()
    message = FileManager.read_file(message_file).strip()
    message = message.replace(' ', '')

    # 2. Parse and validate table
    table = parse_table(table_lines)
    validate_table(table)

    # 3. Validate visible ASCII only
    if not all_visible_ascii([message] + table):
        raise ValidationError("Files must contain only visible ASCII characters.")

    # 4. Normalize message case to match table
    message = normalize_case_to_table(message, table)

    # 5. Validate message characters exist in table
    alphabet = build_alphabet_from_table(table)
    for c in message:
        if c not in alphabet:
            raise ValidationError(f"Character '{c}' not found in Playfair table.")

    # 6. Build digraphs
    pairs = build_playfair_digraphs(message, filler="X")

    # 7. Prepare mapping from char to (row, col)
    num_rows = len(table)
    num_cols = len(table[0])
    pos = {table[r][c]: (r, c) for r in range(num_rows) for c in range(num_cols)}

    # 8. Process each digraph
    output_chars = []
    for (a, b) in pairs:
        ra, ca = pos[a]
        rb, cb = pos[b]

        # Same row
        if ra == rb:
            if operation_type == "encrypt":
                ca2 = (ca + 1) % num_cols
                cb2 = (cb + 1) % num_cols
            else:
                ca2 = (ca - 1) % num_cols
                cb2 = (cb - 1) % num_cols

            output_chars.append(table[ra][ca2])
            output_chars.append(table[rb][cb2])

        # Same column
        elif ca == cb:
            if operation_type == "encrypt":
                ra2 = (ra + 1) % num_rows
                rb2 = (rb + 1) % num_rows
            else:
                ra2 = (ra - 1) % num_rows
                rb2 = (rb - 1) % num_rows

            output_chars.append(table[ra2][ca])
            output_chars.append(table[rb2][cb])

        # Rectangle rule
        else:
            output_chars.append(table[ra][cb])
            output_chars.append(table[rb][ca])

    # 9. Save result
    result = "".join(output_chars)
    FileManager.write_file(output_file, result)
    return result


# ---------------------------------------------------------
# HELPERS
# ---------------------------------------------------------
def parse_table(lines):
    """
    Parse table lines into a clean row list.

    Parameters
    ----------
    lines : list[str]
        Lines read from table file.

    Returns
    -------
    list[str]
        Parsed table rows.

    Raises
    ------
    ValidationError
        If the table has fewer than 2 rows.
    """
    rows = [line.strip() for line in lines if line.strip()]
    if len(rows) < 2:
        raise ValidationError("Playfair table must have at least 2 rows.")
    return rows


def validate_table(table):
    """
    Validate the Playfair table.

    Checks:
    - All rows have same length.
    - No duplicate characters.
    - Only visible ASCII characters.

    Parameters
    ----------
    table : list[str]
        Playfair table rows.

    Raises
    ------
    ValidationError
        If any validation fails.
    """
    row_len = len(table[0])
    for row in table:
        if len(row) != row_len:
            raise ValidationError("Playfair table rows must be the same length.")

    allchars = "".join(table)
    if len(set(allchars)) != len(allchars):
        raise ValidationError("Playfair table must not have duplicate characters.")

    if not all_visible_ascii([allchars]):
        raise ValidationError("Playfair table contains non-visible ASCII characters.")


def build_alphabet_from_table(table):
    """
    Build the alphabet string from the Playfair table.

    Parameters
    ----------
    table : list[str]

    Returns
    -------
    str
        Concatenated characters of the table.
    """
    return "".join(table)


def normalize_case_to_table(message, table):
    """
    Normalize the case of the message to match the table's case.

    Parameters
    ----------
    message : str
        Input message.
    table : list[str]
        Playfair table rows.

    Returns
    -------
    str
        Case-normalized message.
    """
    alphabet = build_alphabet_from_table(table)
    if all(c.isupper() for c in alphabet):
        return message.upper()
    return message


def build_playfair_digraphs(message, filler="X"):
    """
    Build digraphs from the message according to Playfair rules.

    Rules:
    - Split message into pairs.
    - Duplicate letters in a pair are separated by filler.
    - Add filler if message length is odd.

    Parameters
    ----------
    message : str
        Input message.
    filler : str, optional
        Character to insert between duplicates or at the end.

    Returns
    -------
    list[tuple[str, str]]
        List of digraph tuples.
    """
    pairs = []
    i = 0
    while i < len(message):
        a = message[i]

        if i + 1 >= len(message):
            pairs.append((a, filler))
            i += 1
            continue

        b = message[i + 1]

        if a == b:
            pairs.append((a, filler))
            i += 1
        else:
            pairs.append((a, b))
            i += 2

    return pairs


def all_visible_ascii(strings):
    """
    Check that all characters in all strings are visible ASCII (32-126).

    Parameters
    ----------
    strings : list[str]
        List of strings to check.

    Returns
    -------
    bool
        True if all characters are visible ASCII, False otherwise.
    """
    for s in strings:
        for ch in s:
            if not (32 <= ord(ch) <= 126):
                return False
    return True


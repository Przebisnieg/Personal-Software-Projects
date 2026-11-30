# Caesar Cipher

A simple Python implementation of the Caesar cipher, adapted to support the Polish alphabet, including Polish diacritical characters.

The program reads text from a file, encrypts it using a configurable character shift, and saves the encrypted message to a separate text file.

## Project Background

This project was created as a small programming exercise exploring basic encryption algorithms, string manipulation, and file handling in Python.

Unlike a standard Caesar cipher using only the English alphabet, this implementation includes Polish characters such as ą, ć, ę, ł, ń, ó, ś, ź, and ż.

## Features

- **Caesar cipher encryption** — shift letters by a configurable number of positions.
- **Polish alphabet support** — encrypt text containing Polish diacritical characters.
- **Case preservation** — handle uppercase and lowercase letters separately.
- **File-based processing** — read plaintext from a text file and save encrypted output.
- **Configurable settings** — modify the input filename, output filename, and encryption key.
- **Character preservation** — leave spaces, punctuation, and unsupported characters unchanged.

## Technologies

- Python 3
- Standard Python libraries only

## Running the Project

1. Download or clone the repository.
2. Open the `caesar-cipher` directory.
3. Edit `wiadomosc.txt` to enter the message you want to encrypt.
4. Open `szyfr.py` and configure the encryption key using `KLUCZ_SZYFRUJACY`.
5. Run the program:

```bash
python szyfr.py
```

6. Open `zaszyfrowana.txt` to view the encrypted message.

No additional packages are required.

## Example Files

- **`szyfr.py`** — Python encryption script.
- **`wiadomosc.txt`** — example plaintext message.
- **`zaszyfrowana.txt`** — example encrypted output.

## Limitations

The Caesar cipher is a basic substitution cipher and is not suitable for protecting sensitive information.

The implementation focuses on encryption and does not provide a separate decryption interface.

## Project Status

Small educational Python project demonstrating basic cryptography concepts and text file processing.

This project was developed with the assistance of AI tools.

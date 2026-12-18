
# String Encryption / Decryption

**Python course project — String Processing**

A command-line application that encrypts and decrypts English text using two classical educational ciphers: Caesar and Vigenere.

> **Security note:** These are historical ciphers for learning. They are not suitable for protecting real confidential information.

## Video and presentaion
- **20-minute video URL:**[ (https://drive.google.com/drive/folders/1I8c4j4Eb11dJOLT-7zAKDcK-eYTBof3M?hl=ru)](https://drive.google.com/file/d/10tAtYvt_Tlb6oH-pNc9yI8i_L1-tHmg6/view?usp=drive_link)
- **presentation:** [presentation (3).pptx](https://github.com/user-attachments/files/36531747/presentation.3.pptx)

## Features
- Caesar encryption and decryption with a numeric key.
- Vigenere encryption and decryption with a repeating keyword.
- Interactive command-line menu.
- Preserves uppercase/lowercase, spaces, punctuation, digits, and non-English characters.
- Supports negative and large Caesar shifts.
- Validates Vigenere keys.
- 14 file-based test cases with separate input and expected-output files.

## Requirements
- Python 3.8 or newer.
- No external packages.

## Project structure
```text
String-Encryption-Decryption/
├── main.py
├── cipher.py
├── test_runner.py
├── tests/
│   ├── input/       # test01.txt ... test12.txt
│   └── output/      # matching expected results
├── presentation/
│   └── presentation.pptx
├── screenshots/
└── README.md
```

## Run the application
```bash
python main.py
```
Choose an operation, enter a message, and provide the key.

Example — Caesar:
```text
Choose an option (1-5): 1
Enter your message: HELLO WORLD
Enter the numeric shift key: 3
Encrypted result: KHOOR ZRUOG
```

Example — Vigenere:
```text
Choose an option (1-5): 3
Enter your message: HELLO
Enter the Vigenere keyword: KEY
Encrypted result: RIJVS
```

## Run tests
```bash
python test_runner.py
```
The test runner reads each input `.txt` file, applies the requested operation, and compares the result with the matching file in `tests/output/`. A successful run reports `14/14 tests passed`.

## Algorithms
### Caesar Cipher
Letters are represented by indexes 0–25. Encryption adds the numeric key; decryption subtracts it.
- Encryption: `E(x) = (x + k) mod 26`
- Decryption: `D(x) = (x - k) mod 26`

### Vigenere Cipher
The keyword repeats across English letters. Each key letter provides a shift from 0–25.
- Encryption: `E(x) = (x + y) mod 26`
- Decryption: `D(x) = (x - y) mod 26`

Spaces and punctuation do not consume a keyword character.

## Architecture and functions
- `cipher.py`: `normalize_shift`, `is_english_letter`, `get_alphabet_base`, `shift_character`, `caesar_encrypt`, `caesar_decrypt`, `validate_vigenere_key`, `get_vigenere_shift`, `vigenere_transform`, `vigenere_encrypt`, `vigenere_decrypt`, `process_message`.
- `main.py`: `display_menu`, `get_user_choice`, `get_message`, `get_key`, `get_operation`, `show_result`, `run_cli`.
- `test_runner.py`: `load_test_input`, `load_expected_output`, `find_test_files`, `run_one_test`, `print_test_result`, `run_all_tests`.

The project contains more than the required 10 functions and separates cipher logic, user interface, and testing.

## Test coverage
The 14 tests cover Caesar and Vigenere encryption/decryption, negative and large shifts, alphabet wrap-around, case preservation, punctuation, spaces, digits, a key longer than the message, an empty message, and invalid Caesar/Vigenere keys.

## Design decisions
- Only English A–Z/a–z characters are encrypted.
- Character case is preserved.
- Other characters are copied unchanged.
- Caesar shifts are normalized modulo 26.
- Vigenere keys must be non-empty English letters.
- The Vigenere key advances only when an English letter is processed.

## Challenges
- Converting letters to numbers with `ord()` and back with `chr()`.
- Handling alphabet wrap-around with modulo arithmetic.
- Repeating the Vigenere key correctly.
- Preserving punctuation and letter case.
- Designing normal and edge-case tests.

## Possible improvements
- Add a graphical or web interface.
- Add another classical cipher.
- Support additional alphabets using explicit mappings.
- Add more automated tests.
- Build a separate extension using modern authenticated encryption for real-world security.

## Screenshots
Add real screenshots after running the application and test runner. The folder is
currently a placeholder; screenshots are still required for a complete submission.
Suggested filenames:
- `program-menu.png`
- `caesar-example.png`
- `vigenere-example.png`
- `test-results.png`

## Author
- **Name:** _Add your full name before submission_
- **Project:** String Encryption / Decryption
- **Language:** Python

## License
Educational coursework project.

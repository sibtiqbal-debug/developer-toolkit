# Developer Toolkit

A collection of lightweight, practical Python utilities designed to improve developer productivity and simplify everyday development tasks.

The project focuses on simplicity, usability, and reliability, with automated unit testing through GitHub Actions.

## Available Tools

### 1. Text Analyzer
Analyze text and extract useful statistics.
- Word and character counting
- Sentence and paragraph detection
- Reading-time estimation
- Most frequently used words
- UTF-8 text file support

### 2. JSON Formatter
Format and organize JSON data for improved readability.
- JSON formatting and indentation
- JSON minification
- Optional key sorting
- JSON validation

### 3. Password Generator
Generate random passwords for general account security.
- Random password generation
- Customizable password length

### 4. Password Checker
Evaluate password strength.
- Password strength assessment
- Basic password security checks

### 5. File Organizer
Organize files into directories based on file types.
- Automatic file categorization
- Extension-based organization

### 6. CSV Analyzer
Analyze CSV files and generate useful statistics.
- Row and column counting
- Missing value detection
- Duplicate row detection
- Numeric column statistics
- Average, minimum, and maximum calculations

### 7. Markdown Converter
Convert basic Markdown syntax into HTML.
- Heading and paragraph conversion
- Bold and italic formatting
- Ordered and unordered lists
- Inline code and fenced code blocks
- Link conversion with unsafe URL handling
- HTML escaping

## Project Structure

```text
developer-toolkit/
│
├── tools/
│   ├── text_analyzer.py
│   ├── json_formatter.py
│   ├── password_generator.py
│   ├── password_checker.py
│   ├── file_organizer.py
│   ├── csv_analyzer.py
│   └── markdown_converter.py
│
├── tests/
│   ├── test_text_analyzer.py
│   ├── test_json_formatter.py
│   ├── test_password_generator.py
│   ├── test_password_checker.py
│   ├── test_file_organizer.py
│   ├── test_csv_analyzer.py
│   └── test_markdown_converter.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── LICENSE
└── README.md
```

## Running the Tests

Run all unit tests locally using:

```bash
python -m unittest discover -s tests -v
```

The repository also uses GitHub Actions to automatically execute tests when changes are pushed.

## Requirements

- Python 3.11+
- No external dependencies for the core utilities.

## License

MIT License.

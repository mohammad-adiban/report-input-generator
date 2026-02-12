REPORT INPUT GENERATOR

A production-quality Python utility for parsing and normalizing two differently
delimited text inputs and extracting their common elements in a deterministic,
testable, and extensible way.

This project focuses strictly on text input processing. Report generation and
downstream consumption are intentionally out of scope.

======================================================================

KEY GUARANTEES (CURRENT PROJECT STATUS)

- Deterministic output (always sorted)
- Exact token matching only (no partial matches)
- Case-insensitive comparison
- Config-driven extensibility
- Clear and explicit error handling
- Professional packaging and test structure
- README-aligned default behavior
- Scalable, maintainable test suite

======================================================================

PROBLEM DESCRIPTION

Given two string inputs with different delimiter conventions, determine the
unique set of common elements between them.

Example:

Input A (comma-delimited):
Dog,caTfish,Frog,FIsh,apple  ,    Monkey,appLe,fox

Input B (whitespace-delimited):
Frog  apple    fox cat fish fish

Output:
["apple", "fish", "fox", "frog"]

======================================================================

MATCHING RULES

- Matching is case-insensitive
- Output values are lowercase
- Output contains unique values only
- Exact token matches only
  - "apple" does not match "pineapple"
  - "cat" does not match "catfish"
- Output is always sorted alphabetically

======================================================================

INSTALLATION

From the project root:

pip install -e .

======================================================================

COMMAND-LINE USAGE

After installation, you can run the utility directly from the terminal:

reportinput "Dog,Frog" "frog"

Output:
["frog"]

The CLI delegates directly to the same core logic used by the Python API
and guarantees identical behavior.

======================================================================

PUBLIC API

common_elements(input_a, input_b, cfg_a=None, cfg_b=None) -> list[str]

Default Parsing Contract:
- Input A -> comma-delimited
- Input B -> whitespace-delimited

Output Contract:
- lowercase strings
- unique values
- exact matches only
- sorted list (deterministic)

======================================================================

BASIC USAGE (PYTHON API)

from reportinput import common_elements

result = common_elements(
    "Dog,caTfish,Frog,FIsh,apple,fox",
    "frog apple fox fish"
)

Result:
["apple", "fish", "fox", "frog"]

======================================================================

PARSING CONFIGURATION (ParseConfig)

Fields:
- split_on_commas       : split tokens on commas
- split_on_whitespace   : split tokens on whitespace
- strip_tokens          : strip leading/trailing whitespace
- lowercase             : normalize tokens to lowercase
- drop_empty            : ignore empty tokens

Robust Parsing (Mixed Delimiters):

cfg = ParseConfig(split_on_commas=True, split_on_whitespace=True)

common_elements(
    "dog, cat  fish",
    "cat,fish dog",
    cfg_a=cfg,
    cfg_b=cfg,
)

Result:
["cat", "dog", "fish"]

Strict Per-Input Parsing:

cfg_a = ParseConfig(split_on_commas=True, split_on_whitespace=False)
cfg_b = ParseConfig(split_on_commas=False, split_on_whitespace=True)

common_elements(
    "dog,cat fish",
    "cat fish dog",
    cfg_a=cfg_a,
    cfg_b=cfg_b,
)

Result:
["dog"]

======================================================================

ORDERING CONTRACT

The output is always sorted alphabetically.
Ordering is not configurable by design.

======================================================================

ERROR HANDLING

common_elements(123, "frog apple")
TypeError: input_a must be a str

common_elements("a,b", "a", cfg_a="bad")
TypeError: cfg_a must be a ParseConfig

======================================================================

TESTING

Tests are written using pytest.

Run all tests:
pytest -q

Test characteristics:
- Deterministic assertions
- pytest.mark.parametrize for scalability
- Explicit error tests

======================================================================

PROJECT STRUCTURE

.
├── src/
│   └── reportinput/
│       ├── __init__.py
│       ├── report_params.py
│       └── cli.py
├── tests/
│   └── test_report_params.py
├── README.md
├── pyproject.toml
└── setup.py

======================================================================

DESIGN PRINCIPLES

- Explicit over implicit behavior
- Deterministic output
- Config-driven extensibility
- Clear failure modes
- Readable, testable code

======================================================================

OUT OF SCOPE

- Report generation
- Persistence or I/O

# from __future__ import annotations

# import re
# from dataclasses import dataclass
# from typing import Iterable, Optional, Pattern, Set, List


# # Configuration
# @dataclass(frozen=True)
# class ParseConfig:
#     """
#     Configuration controlling tokenization + normalization.

#     Design notes:
#     - Parsing behavior is configured per parser instance.
#     - Ordering of output is defined by CommonElementsFinder (always sorted).
#     """

#     split_on_commas: bool = True
#     split_on_whitespace: bool = True
#     strip_tokens: bool = True
#     lowercase: bool = True
#     drop_empty: bool = True


# # - input_a: comma-delimited
# # - input_b: whitespace-delimited
# DEFAULT_CFG_A = ParseConfig(split_on_commas=True, split_on_whitespace=False)
# DEFAULT_CFG_B = ParseConfig(split_on_commas=False, split_on_whitespace=True)


# # Core classes
# class TextParser:
#     """
#     Parses text into normalized tokens based on ParseConfig.

#     Responsibilities:
#     - Build and cache a delimiter regex (once per instance)
#     - Tokenize input text
#     - Normalize tokens (strip/lowercase/drop empty)
#     - Provide token iterables / sets
#     """

#     def __init__(self, cfg: ParseConfig) -> None:
#         if not isinstance(cfg, ParseConfig):
#             raise TypeError("cfg must be a ParseConfig")
#         self.cfg = cfg
#         self._split_pattern = self._compile_split_pattern(cfg)

#     @staticmethod
#     def _compile_split_pattern(cfg: ParseConfig) -> Optional[Pattern[str]]:
#         parts: list[str] = []
#         if cfg.split_on_commas:
#             parts.append(",")
#         if cfg.split_on_whitespace:
#             parts.append(r"\s+")

#         if not parts:
#             return None

#         return re.compile("|".join(parts))

#     def tokenize(self, text: str) -> List[str]:
#         if not isinstance(text, str):
#             raise TypeError("text must be a str")

#         if self._split_pattern is None:
#             return [text]

#         return self._split_pattern.split(text)

#     def normalize_token(self, token: str) -> Optional[str]:
#         t = token

#         if self.cfg.strip_tokens:
#             t = t.strip()

#         if self.cfg.lowercase:
#             t = t.lower()

#         if self.cfg.drop_empty and not t:
#             return None

#         return t

#     def normalized_tokens(self, text: str) -> Iterable[str]:
#         for raw in self.tokenize(text):
#             n = self.normalize_token(raw)
#             if n is not None:
#                 yield n

#     def as_set(self, text: str) -> Set[str]:
#         return set(self.normalized_tokens(text))


# class CommonElementsFinder:
#     """
#     Computes common normalized tokens between two inputs, using two TextParsers.

#     Output contract:
#     - exact token matches only (because we compare tokens, not substrings)
#     - unique values (set intersection)
#     - sorted list (deterministic ordering)
#     """

#     def __init__(self, parser_a: TextParser, parser_b: TextParser) -> None:
#         if not isinstance(parser_a, TextParser):
#             raise TypeError("parser_a must be a TextParser")
#         if not isinstance(parser_b, TextParser):
#             raise TypeError("parser_b must be a TextParser")

#         self.parser_a = parser_a
#         self.parser_b = parser_b

#     def find(self, input_a: str, input_b: str) -> List[str]:
#         if not isinstance(input_a, str):
#             raise TypeError("input_a must be a str")
#         if not isinstance(input_b, str):
#             raise TypeError("input_b must be a str")

#         set_a = self.parser_a.as_set(input_a)
#         set_b = self.parser_b.as_set(input_b)

#         return sorted(set_a & set_b)


# # Convenience factory + public function
# def make_default_finder(
#     cfg_a: ParseConfig | None = None,
#     cfg_b: ParseConfig | None = None,
# ) -> CommonElementsFinder:
#     """
#     Factory for creating a CommonElementsFinder with README-aligned defaults.

#     This is the preferred way to create reusable instances if you're making many calls.
#     """
#     cfg_a = cfg_a or DEFAULT_CFG_A
#     cfg_b = cfg_b or DEFAULT_CFG_B

#     if not isinstance(cfg_a, ParseConfig):
#         raise TypeError("cfg_a must be a ParseConfig")
#     if not isinstance(cfg_b, ParseConfig):
#         raise TypeError("cfg_b must be a ParseConfig")

#     return CommonElementsFinder(TextParser(cfg_a), TextParser(cfg_b))


# def common_elements(
#     input_a: str,
#     input_b: str,
#     cfg_a: ParseConfig | None = None,
#     cfg_b: ParseConfig | None = None,
# ) -> List[str]:
#     """
#     Public convenience API.

#     Default behavior (README-aligned):
#     - input_a is comma-delimited
#     - input_b is whitespace-delimited

#     Returns:
#     - lowercase strings
#     - unique values
#     - exact matches only
#     - sorted list (deterministic)
#     """
#     finder = make_default_finder(cfg_a=cfg_a, cfg_b=cfg_b)
#     return finder.find(input_a, input_b)


"""
report_params.py

This module provides functionality to extract common elements from two
differently formatted string inputs.

Overview:
The primary goal is to:
    1. Parse raw string inputs into tokens.
    2. Normalize tokens (strip, lowercase, remove empties).
    3. Compute the exact intersection between the two token sets.
    4. Return a deterministic, sorted list of unique results.

Default Behavior:
- input_a is interpreted as comma-delimited.
- input_b is interpreted as whitespace-delimited.
- Matching is case-insensitive.
- Partial matches are not supported (token equality only).
- Output is sorted to ensure deterministic results.

Design Principles:
- Separation of concerns:
    * ParseConfig controls parsing behavior.
    * TextParser handles tokenization and normalization.
    * CommonElementsFinder performs set intersection.
- Extensibility:
    Parsing behavior can be customized per input via ParseConfig.
- Deterministic output:
    Results are always sorted.

Typical Usage:
common_elements("Dog,Frog,FIsh", "frog fish")
["fish", "frog"]
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Optional, Pattern, Set, List


# Configuration
@dataclass(frozen=True)
class ParseConfig:
    """
    Configuration for tokenization and normalization behavior.

    This configuration controls:
    - Which delimiters are used for splitting.
    - Whether tokens are stripped of whitespace.
    - Whether tokens are lowercased.
    - Whether empty tokens are discarded.

    Instances are immutable to ensure predictable behavior.
    """

    split_on_commas: bool = True
    split_on_whitespace: bool = True
    strip_tokens: bool = True
    lowercase: bool = True
    drop_empty: bool = True


# README-aligned defaults:
# - input_a: comma-delimited
# - input_b: whitespace-delimited
DEFAULT_CFG_A = ParseConfig(split_on_commas=True, split_on_whitespace=False)
DEFAULT_CFG_B = ParseConfig(split_on_commas=False, split_on_whitespace=True)



# Core classes
class TextParser:
    """
    Parses and normalizes tokens from input text.

    Responsibilities:
    - Compile delimiter pattern based on ParseConfig.
    - Split text into tokens.
    - Normalize tokens according to configuration.
    - Provide normalized tokens as iterables or sets.
    """

    def __init__(self, cfg: ParseConfig) -> None:
        if not isinstance(cfg, ParseConfig):
            raise TypeError("cfg must be a ParseConfig")
        self.cfg = cfg
        self._split_pattern = self._compile_split_pattern(cfg)

    @staticmethod
    def _compile_split_pattern(cfg: ParseConfig) -> Optional[Pattern[str]]:
        parts: list[str] = []

        if cfg.split_on_commas:
            parts.append(",")
        if cfg.split_on_whitespace:
            parts.append(r"\s+")

        if not parts:
            return None

        return re.compile("|".join(parts))

    def tokenize(self, text: str) -> List[str]:
        if not isinstance(text, str):
            raise TypeError("text must be a str")

        if self._split_pattern is None:
            return [text]

        return self._split_pattern.split(text)

    def normalize_token(self, token: str) -> Optional[str]:
        t = token

        if self.cfg.strip_tokens:
            t = t.strip()

        if self.cfg.lowercase:
            t = t.lower()

        if self.cfg.drop_empty and not t:
            return None

        return t

    def normalized_tokens(self, text: str) -> Iterable[str]:
        for raw in self.tokenize(text):
            n = self.normalize_token(raw)
            if n is not None:
                yield n

    def as_set(self, text: str) -> Set[str]:
        return set(self.normalized_tokens(text))


class CommonElementsFinder:
    """
    Computes the intersection of normalized tokens from two inputs.

    Guarantees:
    - Exact token matching (no substring comparison).
    - Unique results.
    - Sorted output for deterministic behavior.
    """

    def __init__(self, parser_a: TextParser, parser_b: TextParser) -> None:
        if not isinstance(parser_a, TextParser):
            raise TypeError("parser_a must be a TextParser")
        if not isinstance(parser_b, TextParser):
            raise TypeError("parser_b must be a TextParser")

        self.parser_a = parser_a
        self.parser_b = parser_b

    def find(self, input_a: str, input_b: str) -> List[str]:
        if not isinstance(input_a, str):
            raise TypeError("input_a must be a str")
        if not isinstance(input_b, str):
            raise TypeError("input_b must be a str")

        set_a = self.parser_a.as_set(input_a)
        set_b = self.parser_b.as_set(input_b)

        return sorted(set_a & set_b)


# Convenience factory + public API-
def make_default_finder(
    cfg_a: ParseConfig | None = None,
    cfg_b: ParseConfig | None = None,
) -> CommonElementsFinder:
    """
    Create a CommonElementsFinder using README-aligned defaults.

    Defaults:
    - input_a: comma-delimited
    - input_b: whitespace-delimited

    Intended for reuse when multiple comparisons are required.
    """
    cfg_a = cfg_a or DEFAULT_CFG_A
    cfg_b = cfg_b or DEFAULT_CFG_B

    if not isinstance(cfg_a, ParseConfig):
        raise TypeError("cfg_a must be a ParseConfig")
    if not isinstance(cfg_b, ParseConfig):
        raise TypeError("cfg_b must be a ParseConfig")

    return CommonElementsFinder(TextParser(cfg_a), TextParser(cfg_b))


def common_elements(
    input_a: str,
    input_b: str,
    cfg_a: ParseConfig | None = None,
    cfg_b: ParseConfig | None = None,
) -> List[str]:
    """
    Return common normalized elements between two inputs.

    Default parsing:
    - input_a: comma-delimited
    - input_b: whitespace-delimited

    Returns:
        Sorted list of unique, lowercase tokens present in both inputs.
    """
    finder = make_default_finder(cfg_a=cfg_a, cfg_b=cfg_b)
    return finder.find(input_a, input_b)

import pytest

from reportinput import ParseConfig, common_elements, make_default_finder


# Fixtures (reusable setup)
@pytest.fixture
def mixed_cfg() -> ParseConfig:
    """Opt-in parsing that splits on both commas and whitespace."""
    return ParseConfig(split_on_commas=True, split_on_whitespace=True)


@pytest.fixture
def strict_cfgs() -> tuple[ParseConfig, ParseConfig]:
    """README-style: A is comma-only, B is whitespace-only."""
    cfg_a = ParseConfig(split_on_commas=True, split_on_whitespace=False)
    cfg_b = ParseConfig(split_on_commas=False, split_on_whitespace=True)
    return cfg_a, cfg_b


# Default behavior (README-aligned)
@pytest.mark.parametrize(
    "input_a,input_b,expected",
    [
        (
            "Dog,caTfish,Frog,FIsh,apple  ,    Monkey,appLe,fox",
            "Frog  apple    fox cat fish fish",
            ["apple", "fish", "fox", "frog"],
        ),
        ("apple,pineapple", "apple", ["apple"]),  # no partial matches
        ("fish,fish,fish", "fish fish", ["fish"]),  # duplicates removed
        (
            "  Frog ,   APPLE  ",
            "frog apple",
            ["apple", "frog"],
        ),  # whitespace/case normalization
        ("apple,   , , fox", "fox", ["fox"]),  # empty tokens ignored
    ],
)
def test_common_elements_default(
    input_a: str, input_b: str, expected: list[str]
) -> None:
    assert common_elements(input_a, input_b) == expected


# Config-driven behavior (extensibility)
def test_common_elements_mixed_delimiters_opt_in(mixed_cfg: ParseConfig) -> None:
    input_a = "dog, cat  fish"
    input_b = "cat,fish dog"
    assert common_elements(input_a, input_b, cfg_a=mixed_cfg, cfg_b=mixed_cfg) == [
        "cat",
        "dog",
        "fish",
    ]


def test_common_elements_strict_per_input(
    strict_cfgs: tuple[ParseConfig, ParseConfig],
) -> None:
    cfg_a, cfg_b = strict_cfgs

    input_a = "dog,cat fish"  # comma-only => ["dog", "cat fish"]
    input_b = "cat fish dog"  # whitespace-only => ["cat", "fish", "dog"]

    assert common_elements(input_a, input_b, cfg_a=cfg_a, cfg_b=cfg_b) == ["dog"]


# OOP path (lightweight coverage)
def test_default_finder_matches_common_elements() -> None:
    a = "Dog,Frog,FIsh,apple,fox"
    b = "Frog apple fox cat fish fish"

    finder = make_default_finder()  # uses README defaults
    assert finder.find(a, b) == common_elements(a, b)


# Error handling contract
@pytest.mark.parametrize(
    "bad_a,bad_b",
    [
        (123, "frog apple"),
        ("frog", None),
    ],
)
def test_common_elements_rejects_non_string_inputs(bad_a, bad_b) -> None:
    with pytest.raises(TypeError):
        common_elements(bad_a, bad_b)


def test_common_elements_rejects_bad_config_type() -> None:
    with pytest.raises(TypeError):
        common_elements("a,b", "a", cfg_a="bad")


def test_make_default_finder_rejects_bad_config_type() -> None:
    with pytest.raises(TypeError):
        make_default_finder(cfg_a="bad")  # not ParseConfig

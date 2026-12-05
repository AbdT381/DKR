"""Tests for the translator module."""

from src.translator import translate


def test_decl_and_eval():
    """Test that constants are translated and expressions are evaluated silently."""
    ast = [("decl", "x", 5), ("eval", ("sum", "x", 1))]
    result = translate(ast)
    assert "x = 5" in result
    assert "# result = 6" not in result

def test_dict_output():
    ast = [("decl", "d", ("dict", {"a": 1, "b": 2}))]
    result = translate(ast)
    assert "d = { a = 1, b = 2 }" in result

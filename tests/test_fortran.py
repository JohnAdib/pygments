"""
    Fortran Tests
    ~~~~~~~~~~~~~

    :copyright: Copyright 2006-present by the Pygments team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import pytest

from pygments.lexers.fortran import FortranLexer, FortranFixedLexer
from pygments.token import Error, Keyword, String


@pytest.mark.parametrize('lexer_class', [FortranLexer, FortranFixedLexer])
@pytest.mark.parametrize('value', [False, 'false'])
@pytest.mark.parametrize('quote', ["'", '"'])
def test_literal_backslashes(lexer_class, value, quote):
    literal = quote + 'C:\\path\\' + quote
    source = f'      path = {literal}\n      WRITE(*,*) path\n'
    tokens = list(lexer_class(backslash_escapes=value).get_tokens(source))
    string_type = String.Single if quote == "'" else String.Double
    assert [(t, v) for t, v in tokens if t in String] == [(string_type, literal)]
    assert (Keyword, 'WRITE') in tokens
    assert not any(token is Error for token, _ in tokens)


@pytest.mark.parametrize('lexer_class', [FortranLexer, FortranFixedLexer])
def test_escaped_backslashes_by_default(lexer_class):
    source = r'''      path = 'it\'s' // "a\"b"'''
    tokens = list(lexer_class().get_tokens(source))
    assert tokens == list(lexer_class(backslash_escapes=True).get_tokens(source))
    assert (String.Single, r"'it\'s'") in tokens
    assert (String.Double, r'"a\"b"') in tokens


def test_option_is_local_to_the_instance():
    source = "path = '\\'\nWRITE(*,*) path\n"
    literal = FortranLexer(backslash_escapes=False)
    assert (String.Single, "'\\'") in list(literal.get_tokens(source))
    assert (String.Single, "'\\'") not in list(FortranLexer().get_tokens(source))

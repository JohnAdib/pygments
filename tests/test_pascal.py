"""
    Pascal Tests
    ~~~~~~~~~~~~

    :copyright: Copyright 2006-present by the Pygments team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import pytest

from pygments.lexers import DelphiLexer
from pygments.token import Name


@pytest.mark.parametrize('code', ['procedure i', 'function Foo',
                                  'class procedure A.B'])
def test_delphi_input_ends_after_function_name(code):
    tokens = list(DelphiLexer(ensurenl=False).get_tokens(code))
    assert ''.join(value for _, value in tokens) == code
    assert tokens[-1][0] is Name.Function

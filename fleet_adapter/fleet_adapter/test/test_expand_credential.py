import pytest

from ..fleet_adapter import expand_credential


def test_variable_is_read_from_the_environment(monkeypatch):
    monkeypatch.setenv('LIONSBOT_USER', 'user@example.com')
    assert expand_credential('$LIONSBOT_USER') == 'user@example.com'
    assert expand_credential('${LIONSBOT_USER}') == 'user@example.com'


def test_unset_variable_stops_the_adapter(monkeypatch):
    monkeypatch.delenv('LIONSBOT_PASSWORD', raising=False)
    with pytest.raises(ValueError, match='LIONSBOT_PASSWORD'):
        expand_credential('$LIONSBOT_PASSWORD')


def test_literal_value_is_kept_even_with_a_dollar_sign():
    assert expand_credential('pa$$word') == 'pa$$word'

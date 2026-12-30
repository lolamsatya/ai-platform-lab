from cost import cost


def test_one_million_of_each():
    assert cost("claude-sonnet-5-6", 1_000_000, 1_000_000) == 12.0


def test_no_tokens_is_free():
    assert cost("claude-haiku-5-5", 0, 0) == 0
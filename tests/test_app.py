def test_placeholder():
    assert 1 + 1 == 2

def test_flashcard_format():
    text = "Q: What is Python?\nA: A programming language"
    assert "Q:" in text
    assert "A:" in text

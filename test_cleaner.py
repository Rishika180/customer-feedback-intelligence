from cleaner import clean_text

def test_clean_text_remove_extra_spaces():
    assert clean_text(" Very late  delivery ")== "Very late delivery"

def test_clean_text_empty_review():
    assert clean_text("  ") == ""
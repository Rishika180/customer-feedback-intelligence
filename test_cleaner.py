from cleaner import clean_text, is_valid_rating, remove_duplicate_reviews

def test_clean_text_remove_extra_spaces():
    assert clean_text(" Very late  delivery ")== "Very late delivery"

def test_clean_text_empty_review():
    assert clean_text("  ") == ""

def test_is_valid_rating_number():
    assert is_valid_rating("4") == True

def test_is_valid_rating_not_number():
    assert is_valid_rating("def") == False

def test_is_valid_rating_out_of_range():
    assert is_valid_rating("7") == False

def test_is_valid_rating_rejects_empty():
    assert is_valid_rating("") == False

def test_is_valid_rating_limits():
    assert is_valid_rating("0") == False
    assert is_valid_rating("1") == True
    assert is_valid_rating("5") == True
    assert is_valid_rating("6") == False


def test_remove_duplicate_reviews():
    reviews = ["great product", "Not Good", "Great Product", "not  Good"]
    expected = ["great product", "Not Good"]
    assert remove_duplicate_reviews(reviews) == expected



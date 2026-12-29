def clean_text(text):
    #remove spaces from reviews
    words = text.split()
    return " ".join(words)

def is_valid_rating(rating):
    #check if rating is valid
    try:
        number = int(rating)
    except ValueError:
        return False
    return 1<= number <=5


def remove_duplicate_reviews(reviews):
    #remove duplicates
    seen = set()
    unique_reviews = []
    for review in reviews:
        key = clean_text(review).lower()
        if key not in seen:
            seen.add(key)
            unique_reviews.append(review)
    return unique_reviews

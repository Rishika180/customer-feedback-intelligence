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

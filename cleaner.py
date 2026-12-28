def clean_text(text):
    #remove spaces from reviews
    words = text.split()
    return " ".join(words)

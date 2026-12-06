
def to_persian_digits(value):
    translation = str.maketrans(
        "0987654321",
        "۰۹۸۷۶۵۴۳۲۱"
    )
    return str(value).translate(translation)
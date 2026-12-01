from django import template

register = template.Library()

@register.filter
def persian_digits(value):
    """
    Convert english digits to persian digits.
    """
    persian_numbers = "۰۹۸۷۶۵۴۳۲۱"
    english_numbers = "0987654321"
    
    tranlation_table = str.maketrans(
        english_numbers,
        persian_numbers
    )
    
    return str(value).translate(tranlation_table)
    
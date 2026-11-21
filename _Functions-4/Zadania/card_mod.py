# Moduł zawierający funkcję hide(card_number) maskującą numer karty kredytowej gwiazdkami.
def hide(card_number):
    return card_number[:2] + "*" * 10 + card_number[-4:]

# Moduł wczytywania danych z klawiatury: input_string, input_integer, input_real oraz input_boolean.
def input_string(message):
    return input(message)

def input_integer(message):
    return int(input(message))

def input_real(message):
    return float(input(message))

def input_boolean(message):
    val = input(message).strip().lower()
    return val == 'y'

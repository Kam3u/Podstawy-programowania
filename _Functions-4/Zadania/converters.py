# Moduł konwersji długości: m_to_cm, cm_to_m, cm_to_inch oraz feet_inch_to_cm.
def m_to_cm(n):
    return n * 100

def cm_to_m(n):
    return n / 100

def cm_to_inch(n):
    return n / 2.54

def feet_inch_to_cm(feet, inches):
    return (feet * 12 + inches) * 2.54

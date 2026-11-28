# Zadanie 9/1.3: Słownik opisujący telefon (6 par klucz-wartość) wypisany metodą items().
# Metoda items() zwraca pary (klucz, wartość), co pozwala wygodnie iterować po całym słowniku w pętli for.
mobile = {
    "OS": "Android",
    "Brand": "Samsung",
    "Model": "Galaxy S24",
    "RAM_GB": 8,
    "Storage_GB": 256,
    "Dual_SIM": True
}

for key, value in mobile.items():
    print(f"{key} : {value}")

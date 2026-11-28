# Zadanie 8/2.5: Tworzenie listy zakupów w pliku shopping_list.txt aż do wpisania '0'.
# add_product() otwiera plik w trybie dopisywania ('a'), aby nie kasować wcześniejszych pozycji z listy.
shopping_list = 'shopping_list.txt'


def add_product(file_name, product_name):
    with open(file_name, 'a', encoding='utf-8') as file:
        file.write(f"{product_name}\n")


product = ""
while product != "0":
    product = input('Enter product name (0 stops): ')
    if product == '0':
        break
    add_product(shopping_list, product)

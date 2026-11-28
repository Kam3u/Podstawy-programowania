# Zadanie 9/2.6: Sprawdzanie, czy użytkownik posiada wszystkie wymagane uprawnienia (issubset()).
# Metoda issubset() zwraca True tylko wtedy, gdy wszystkie wymagane uprawnienia znajdują się w zbiorze użytkownika.
required_permissions = {"read", "write", "execute"}
user_permissions = {"read", "write"}

has_permissions = required_permissions.issubset(user_permissions)
print(has_permissions)

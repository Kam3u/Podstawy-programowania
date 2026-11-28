# Zadanie 9/2.4: Wyszukiwanie adresów spamowych za pomocą części wspólnej zbiorów (operator '&').
# Operator '&' zwraca elementy występujące jednocześnie w obu zbiorach.
emails_received = {"john@example.com", "spam1@example.com", "spam2@example.com", "jane@example.com"}
spam_list = {"spam1@example.com", "spam2@example.com"}

spam_emails = emails_received & spam_list
print("Spam emails:", spam_emails)

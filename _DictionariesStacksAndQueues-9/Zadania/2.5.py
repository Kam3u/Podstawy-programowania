# Zadanie 9/2.5: Łączenie dwóch list kontaktów i usuwanie duplikatów sumą zbiorów (operator '|').
# Operator '|' (union) łączy elementy obu zbiorów bez powtórzeń.
contacts_A = {"john@example.com", "alice@example.com", "bob@example.com"}
contacts_B = {"bob@example.com", "michael@example.com", "sara@example.com"}

merged_contacts = contacts_A | contacts_B
print("Merged contacts:", merged_contacts)

# Zadanie 8/4.5: Wyciąganie danych z surowego e-maila (nadawca, odbiorca, temat, treść) z użyciem modułu re.
# Funkcje email_sender(), email_recipient(), email_subject() i email_body() wyszukują odpowiednie fragmenty wzorcami regex.
import re


def read_email(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        return file.read()


def email_sender(content):
    match = re.search(r'^From:.*<([^>]+)>', content, re.MULTILINE)
    if match:
        return match.group(1).strip()
    match_plain = re.search(r'^From:\s*(.+)$', content, re.MULTILINE)
    return match_plain.group(1).strip() if match_plain else ''


def email_recipient(content):
    match = re.search(r'^To:.*<([^>]+)>', content, re.MULTILINE)
    if match:
        return match.group(1).strip()
    match_plain = re.search(r'^To:\s*(.+)$', content, re.MULTILINE)
    return match_plain.group(1).strip() if match_plain else ''


def email_subject(content):
    match = re.search(r'^Subject:\s*(.+)$', content, re.MULTILINE)
    return match.group(1).strip() if match else ''


def email_body(content):
    parts = re.split(r'\r?\n\r?\n', content, maxsplit=1)
    return parts[1].strip() if len(parts) > 1 else ''


email_content = read_email('email.txt')
print('Sender:', email_sender(email_content))
print('Recipient:', email_recipient(email_content))
print('Subject:', email_subject(email_content))
print('Body:')
print(email_body(email_content))

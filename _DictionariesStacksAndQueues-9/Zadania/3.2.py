# Zadanie 9/3.2: Symulacja przycisku Wstecz (Back) w przeglądarce internetowej z użyciem stosu.
# Odwiedzane strony trafiają na stos (append), a cofnięcie zdejmuje ostatnią stronę (pop).
visited_websites = []

while True:
    website = input('Enter website name (0 to go back, q to quit): ')
    if website == 'q':
        break
    elif website == '0':
        if len(visited_websites) > 0:
            last_site = visited_websites.pop()
            print(f"Going back from: {last_site}")
            if len(visited_websites) > 0:
                print(f"Current website: {visited_websites[-1]}")
            else:
                print("No previous websites in history.")
        else:
            print("History is empty.")
    else:
        visited_websites.append(website)
        print(f"Current website: {website}")

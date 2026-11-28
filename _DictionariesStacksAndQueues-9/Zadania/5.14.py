# Zadanie 9/5.14: Obsługa klientów w urzędzie z kolejką FIFO i automatyczną numeracją biletów.
# Kolejni klienci dostają kolejny numer biletu i wchodzą na koniec kolejki, a obsługiwani są od początku.
import queue

customer_queue = queue.Queue()
ticket_number = 1

while True:
    print("1. Take a ticket")
    print("2. Serve next customer")
    print("0. Quit")
    choice = input("Select option: ").strip()

    if choice == '1':
        customer_queue.put(ticket_number)
        print(f"Ticket #{ticket_number} issued. Please wait.")
        ticket_number += 1
    elif choice == '2':
        if not customer_queue.empty():
            served = customer_queue.get()
            print(f"Serving customer with ticket #{served}.")
        else:
            print("No customers waiting in queue.")
    elif choice == '0':
        break
    else:
        print("Invalid option.")

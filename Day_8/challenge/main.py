import ticket_taker


def ask():
    print("Welcome to Darren's Drug Store!")

    while True:
        print("[P] - Perfume\n[M] - Medicine\n[C] - Cosmetics")

        try:
            answer = input("Choose your Department: ").upper()
            ["P", "M", "C"].index(answer)
        except ValueError:
            print("That is not an acceptable department")
        else:
            break
    ticket_taker.message_decorator(answer)


def start():

    while True:
        ask()
        try:
            another_ticket = input("Would you like another Ticket? [Y] [N]").upper()
            ['Y', 'N'].index(another_ticket)
        except ValueError:
            print('That is not an acceptable answer')
        else:
            if another_ticket == 'N':
                print("Thank you for visiting Darren's Drug Store")
                break

start()

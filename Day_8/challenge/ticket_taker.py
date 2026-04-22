

def purfume_tickets():
    for n in range(1, 10000):
        yield f"P - {n}"


def medicine_tickets():
    for n in range(1, 10000):
        yield f"M - {n}"


def cosmetic_tickets():
    for n in range(1, 10000):
        yield f"C - {n}"


p = purfume_tickets()
m = medicine_tickets()
c = cosmetic_tickets()

def message_decorator(product):
    print('\n' + '*' * 23)
    print('Your Number is: ')
    if product == 'P':
        print(next(p))
    elif product == 'M':
        print(next(m))
    elif product == "C":
        print(next(c))

    print('Please wait in line for your turn.')
    print('*' * 23 + '\n')


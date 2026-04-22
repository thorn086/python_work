def prime_numbers(number):

    prime_list = [2]
    iteration = 3

    if number < 2:
        return 0

    while iteration <= number:
        for n in range(3, iteration, 2):
            if iteration %n == 0:
                iteration += 2
                break
        else:
            prime_list.append(iteration)
            iteration += 2
    print(prime_list)
    return len(prime_list)

print(prime_numbers(50))
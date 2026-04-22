def neightbor_zeros(*args):
    index = 0

    for arg in args:
        if index + 1 == len(args):
            return False
        elif args[index] == 0 and args[index + 1] == 0:
            return True
        else:
            index += 1

    return False

print(neightbor_zeros(1, 2, 3,7,8,0,3,6,0,0,4,5))
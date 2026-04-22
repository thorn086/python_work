def return_distincts(*args):
    arg_totals = 0
    highest = 0
    lowest = float('inf')

    for arg in args:
        arg_totals = arg_totals + arg
        highest = max(highest, arg)
        lowest = min(lowest, arg)

    if arg_totals > 15:
        return highest
    elif 10 < arg_totals < 15:
        return arg_totals - (lowest + highest)
    elif arg_totals < 10:
        return lowest

print(return_distincts(4,2,1))

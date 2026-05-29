mass = [1, 7, 3, 4, 12, 6, 50, 8, 9, 10]


def minimax(mass, start=0, end=None):
    if end == None:
        end = len(mass) - 1
    if len(mass) == 0:
        return None

    if start == end:
        return mass[start], mass[start]
    else:
        mid = (start + end) // 2
        left_min, left_max = minimax(mass, start, mid)
        right_min, right_max = minimax(mass, mid + 1, end)
        if left_min < right_min:
            all_min = left_min
        else:
            all_min = right_min
        if left_max > right_max:
            all_max = left_max
        else:
            all_max = right_max
        return all_min, all_max


print(minimax(mass))

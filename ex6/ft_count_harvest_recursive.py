def print_days(day, limit) -> None:
    print("Day", day)
    if day < limit:
        print_days(day + 1, limit)


def ft_count_harvest_recursive() -> None:
    limit = input("Days until harvest: ")
    print_days(1, int(limit))
    print("Harvest time!")

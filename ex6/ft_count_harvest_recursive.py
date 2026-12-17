def print_days(day, limit):
	print("Day",day)
	if (day < limit):
		print_days(day + 1, limit)


def ft_count_harvest_recursive():
	limit = input("Days until harvest:")
	print_days(0, int(limit))
	print("Harvest time!")

#ft_count_harvest_recursive()
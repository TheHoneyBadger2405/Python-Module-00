def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	if unit == "packets":
		print(seed_type, "seeds:", quantity, "packets available")
	if unit == "grams":
		print(seed_type, "seeds:", quantity, "grams total")
	if unit == "area":
		print(seed_type, "seeds: covers", quantity, "square meters")

ft_seed_inventory("tomato", 42, "packets")
ft_seed_inventory("carrot", 250, "grams")
ft_seed_inventory("potato", 10, "area")
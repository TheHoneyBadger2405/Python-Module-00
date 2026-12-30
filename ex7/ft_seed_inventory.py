def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    if unit == "packets":
        print(seed_type, "seeds:", quantity, "packets available")
    if unit == "grams":
        print(seed_type, "seeds:", quantity, "grams total")
    if unit == "area":
        print(seed_type, "seeds: covers", quantity, "square meters")

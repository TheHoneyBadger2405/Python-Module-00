def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        print(seed_type.capitalize(), "seeds:", quantity, "packets available")
    if unit == "grams":
        print(seed_type.capitalize(), "seeds:", quantity, "grams total")
    if unit == "area":
        print(seed_type.capitalize(), "seeds: covers", quantity, "square meters")

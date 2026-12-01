"""A reflex agent chooses an action using its current percept."""
def choose_action(location, status):
    if status == "Dirty":
        return "Suck"
    return "Right" if location == "A" else "Left"


if __name__ == "__main__":
    rooms = {"A": "Dirty", "B": "Dirty"}
    location = "A"
    for step in range(1, 5):
        action = choose_action(location, rooms[location])
        print(f"Step {step}: {location} is {rooms[location]} -> {action}")
        if action == "Suck":
            rooms[location] = "Clean"
        else:
            location = "B" if action == "Right" else "A"
    print("Final rooms:", rooms)

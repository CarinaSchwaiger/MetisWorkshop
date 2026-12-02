def greet(name: str, role: str = "attendee") -> str:
    """Return a welcome message for a workshop participant."""
    return f"Welcome to the Git & GitHub workshop, {name} ({role})!"


def main() -> None:
    participants = [
        ("Priscilla", "attendee"),
        ("Carina", "mentor"),
    ]
    for name, role in participants:
        print(greet(name, role))


if __name__ == "__main__":
    main()
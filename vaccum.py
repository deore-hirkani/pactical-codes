ROOM_A = "Dirty"
ROOM_B = "Clean"

rooms = {"A": ROOM_A, "B": ROOM_B}

location = "A"
steps = 6

suck_count = 0
move_count = 0

print("Vacuum Cleaner World - Simple Reflex Agent")
print("Initial Environment: Room A = Dirty, Room B = Clean")
print("Initial Location: Room A\n")

print(f"{'Step':<6}{'Location':<11}{'Status':<11}{'Action':<14}{'Room A':<11}{'Room B'}")
print("-" * 63)

for step in range(1, steps + 1):

    current_location = location
    status = rooms[current_location]

    if status == "Dirty":
        action = "Suck"
        rooms[current_location] = "Clean"
        suck_count += 1

    elif current_location == "A":
        action = "Move Right"
        location = "B"
        move_count += 1

    else:
        action = "Move Left"
        location = "A"
        move_count += 1

    print(f"{step:<6}{current_location:<11}{status:<11}{action:<14}{rooms['A']:<11}{rooms['B']}")

clean_rooms = sum(status == "Clean" for status in rooms.values())

print(f"\nFinal Envirionment: Room A =", rooms['A'],", Room B =", rooms['B'])
print("Final Vaccum Location:", "Room " + location)
print(f"Clean Rooms:", clean_rooms, "/2")
print("Suck Actions:", suck_count)
print("Move Actions:", move_count)
print("Total Actions:", suck_count + move_count)

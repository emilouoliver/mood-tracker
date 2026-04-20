moods = []

while True:
    print("\n=== MOOD TRACKER ===")
    print("1 - Add mood")
    print("2 - See moods")
    print("3 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        mood = input("How are you feeling today? ")
        emoji = input("Add an emoji (🙂😢🔥 etc): ")

        entry = {
            "mood": mood,
            "emoji": emoji
        }

        moods.append(entry)
        print("Saved ✔️")

    elif choice == "2":
        print("\n--- Your moods ---")
        if len(moods) == 0:
            print("No moods yet 😭")
        else:
            for i, m in enumerate(moods):
                print(f"{i+1}. {m['emoji']} {m['mood']}")

    elif choice == "3":
        print("Bye 👋")
        break

    else:
        print("Invalid option")
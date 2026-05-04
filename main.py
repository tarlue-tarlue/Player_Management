import json
import time

def authenticate_admin():
    """Check admin login"""
    try:
        name = input("Enter admin name: ")
        password = input("Enter password: ")

        with open("admin.json", "r") as f:
            for line in f:
                if line.strip():
                    admin = json.loads(line)
                    if admin["name"] == name and admin["password"] == password:
                        print("Login successful!")
                        return True

        print("Invalid name or password.")
        return False

    except FileNotFoundError:
        print("admin.json not found.")
        return False


def load_players():
    players = []
    try:
        with open("players.json", "r") as f:
            for line in f:
                if line.strip():
                    players.append(json.loads(line))
    except FileNotFoundError:
        pass
    return players


def save_player(player):
    with open("players.json", "a") as f:
        json.dump(player, f)
        f.write("\n")


# ---------- Main Features ----------

def add_player():
    print("\n--- Add Player ---")
    if not authenticate_admin():
        return

    name = input("Player Name: ")
    age = input("Player Age: ")
    number = input("Player Number: ")

    save_player({"name": name, "age": age, "number": number})
    print("Player added successfully!")


def view_players():
    print("\n--- View Players ---")
    if not authenticate_admin():
        return

    players = load_players()
    if not players:
        print("No players found.")
        return

    for p in players:
        print(f"Name: {p['name']}, Age: {p['age']}, Number: {p['number']}")


def search_player():
    print("\n--- Search Player ---")

    name = input("Enter player name: ")
    number = input("Enter player number: ")

    players = load_players()

    for p in players:
        if p["name"] == name and p["number"] == number:
            print(f"Found: {p}")
            return

    print("Player not found.")


def remove_player():
    print("\n--- Remove Player ---")
    print("Feature coming soon.")



def main():
    while True:
        print("\n=== All Stars F.C. ===")
        print("1. Add Player")
        print("2. View Players")
        print("3. Remove Player")
        print("4. Search Player")
        print("5. Exit")

        choice = input(">> ")

        if choice == "1":
            add_player()
        elif choice == "2":
            view_players()
        elif choice == "3":
            remove_player()
        elif choice == "4":
            search_player()
        elif choice == "5":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
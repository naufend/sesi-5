pokemon = {
    "name": "Bulbasaur",
    "type": "Water",
    "hp": 50
}

while True:
    action = input("\nWhat would you like to do? (view, lookup, edit, add, quit): ").lower()

    if action == "view":
        print(pokemon)

    elif action == "lookup":
        stat = input("What stat do you want to see? ").lower()
        if stat in pokemon:
            print(f"{pokemon['name']}'s {stat} is {pokemon[stat]}")
        else:
            print("Stat not found.")

    elif action == "edit":
        stat = input("What stat do you want to edit? ").lower()
        if stat in pokemon:
            new_value = input(f"What is the new value for {stat}? ")
            
            if stat == "hp":
                new_value = int(new_value)
            
            pokemon[stat] = new_value
            print(f"{stat} has been updated to {new_value}.")
        else:
            print("Stat not found.")

    elif action == "add":
        new_stat = input("Enter new stat name: ").lower()
        new_value = input("Enter value: ")
        
        if new_value.isdigit():
            new_value = int(new_value)
        
        pokemon[new_stat] = new_value
        print(f"{new_stat} has been added.")

    elif action == "quit":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")

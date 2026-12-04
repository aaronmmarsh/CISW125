import random
import time

player={
    "xp":0,
    "health":20,
    "atk":20,
    "gold":0,
}

monster ={
    "Slime": {"name": "Slime","health": 15, "atk": 5, "xp": 10},
    "Goblin Scout": {"health": 35, "atk": 18, "xp": 25},
    "Giant Rat": {"health": 25, "atk": 12, "xp": 15},
    "Skeleton Archer": {"health": 45, "atk": 28, "xp": 40},
    "Dire Wolf": {"health": 65, "atk": 35, "xp": 55},
    "Bandit Marauder": {"health": 80, "atk": 42, "xp": 75},
    "Swamp Troll": {"health": 130, "atk": 55, "xp": 120},
    "Wraith": {"health": 95, "atk": 78, "xp": 135},
    "Stone Golem": {"health": 210, "atk": 65, "xp": 180},
    "Fire Elemental": {"health": 120, "atk": 115, "xp": 210},
    "Minotaur": {"health": 175, "atk": 130, "xp": 260},
    "Wyvern": {"health": 195, "atk": 155, "xp": 320},
    "Vampire Lord": {"health": 220, "atk": 180, "xp": 400},
    "Abyssal Demon": {"health": 260, "atk": 225, "xp": 520},
    "Ancient Dragon": {"health": 400, "atk": 285, "xp": 750},
    "Shadow Stalker": {"health": 110, "atk": 95, "xp": 165},
    "Iron Basilisk": {"health": 235, "atk": 145, "xp": 350},
    "Frost Giant": {"health": 275, "atk": 195, "xp": 460},
    "Storm Griffin": {"health": 185, "atk": 170, "xp": 340},
    "Elder Lich": {"health": 245, "atk": 250, "xp": 640},
}

turns=0


def menu():
    global turns
    
    while turns < 100:

        print("1. Hunt"),
        print("2. Mine"),
        print("3. Shop"),
        print("4. Quit"),
        print("Current Turn: {turns}"),
        choice = input("?:")

        if choice == "1":
            hunt()
        elif choice == 2:
            mine()
        elif choice == 3:
            shop()
        elif choice == 4:
            quit()
        else:
            print("Invalid Selection!")

def mine():
    global turns

    gold_found = random.randint(1, 10)
    player["gold"] += gold_found
    turns += 1
    print(f"You mined {gold_found} gold!")

def hunt():
    global turns
    global monster
    global player
if turns < 5:
        monster_name = random.choice(list(monster)[:3])
        current_monster = monster[monster_name]
        print(f"You encounter a {monster_name}!") #used this for extracting random keys https://stackoverflow.com/questions/4859292/how-can-i-get-a-random-key-value-pair-from-a-dictionary
        time.sleep(2)
        if player["atk"]>=current_monster["health"]:
            print("succuess!") 

menu()
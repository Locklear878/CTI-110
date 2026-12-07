# Locklear, C
# 12/7/26
# Final Project - Sports Card Collector
# Text base game where the player can open packs and build a card collection

import random
import time

cards = [
    {"name": "Shohei Othani", "team": "Los Angeles Dodgers", "rarity": "Legend"},
    {"name": "Roman Anthony", "team": "Boston RedSoxs", "rarity": "Rare"},
    {"name": "Aaron Judge", "team": "New York Yankees", "rarity": "Common"},
    {"name": "Bobby Witt Jr.", "team": "Kansas City Royals", "rarity": "Rare"},
    {"name": "Juan Soto", "team": "New York Mets", "rarity": "Common"},
    {"name": "Paul Skenes", "team": "Pittsburgh Pirates", "rarity": "Legend"},
    {"name": "Mookie Betts", "team": "Los Angeles Dodgers", "rarity": "Rare"},
    {"name": "Chipper Jones", "team": "Atlanta Braves", "rarity": "Throwback"},
    {"name": "Elly De La Cruz", "team": "Cincinnati Reds", "rarity": "Common"},
    {"name": "Bryce Harper", "team": "Philadelphia Phillies", "rarity": "Legend"},
    {"name": "Gunnar Henderson", "team": "Baltimore Orioles", "rarity": "Rare"},
    {"name": "Hank Aaron", "team": "Atlanta Braves", "rarity": "Throwback"},
    {"name": "Fernando Tatis Jr.", "team": "San Diego Padres", "rarity": "Common"},
    {"name": "Ken Griffery Jr.", "team": "Seattle Mariners", "rarity": "Throwback"},
    {"name": "Derek Jeter", "team": "New York Yankees", "rarity": "Throwback"}
]
# player dictionary
player = {
    "name": "Rookie Collector",
    "coins": 300,
    "packs_opened": 0,
}
# collection dictionary
collection = {}

def open_pack(player, collection, cards):
    pack_cost = 20
    
    if player["coins"] < pack_cost:
        print("Not enough coins to open a pack!")
        return
        
    player["coins"] -= pack_cost
    player["packs_opened"] += 1
    print("Opening pack...")
    time.sleep(1)
    
    pulled = random.choice(cards)
    card_name = pulled["name"]
    if card_name in collection:
        collection[card_name] += 1
    else:
        collection[card_name] = 1
        
    print("You pulled:", card_name, "|", pulled["team"], "|", pulled["rarity"])
    print("Copies owned:", collection[card_name])
    
def show_collection(collection):
    if len(collection) == 0:
        print("Your card binder is empty! Open a pack first.")
        return
    print("--- Your MLB Card Collection ---")
    for card_name, count in collection.items():
        print(card_name, "-Copies:", count)

def main():
    print(" Welcome to the MLB Card Colletor!")
    
    while True:
        print("\nPlayer:", player["name"], "| Coins:", player["coins"], "| Packs Opened:", player["packs_opened"])
        print("[1] Open Pack")
        print("[2] View Collection")
        print("[3] Quit")
    
        choice = input("Choose an option (1-3): "). strip()
        if choice == "1":
            open_pack(player, collection, cards)
        elif choice == "2":
            show_collection(collection)
        elif choice == "3":
            print("Thanks for playing! Good luck with your collection.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
main()


def introduction():
    print("Welcome to adventure game!")
    print("Your boat gets tipped over and you have to swim to an island")
    print("You have arrived at the island with your 5 friends you only have the clothes on your back and the stuff in your backpack thats salvageable")
    print("You will start with health 100")
    print("Lose or gain health with the actions you make, lose all points and it's game over!")

# test
player = {"name": "", "health": 100}
def set_player_name():
    player["name"] = input("\nEnter your character's name: ")


def show_stats():
    print(f'\nName entered: {player['name']}')
    print(f"Health: {player['health']}\n")

def first_decsion():
    print("you are on the beach collecting your throughts")
    print("To your right there is a deeply wooded jungle")
    print("To your left theres a swamp according to your map theres a watering hole on the other side of the swamp")
    choice=input("Choose option 1 or 2\n")

    if choice.lower()=="1":
        print('You have chosen the jungle adventure!')
        return jungle_adventure()
    elif choice.lower()=="2":
        print('You have chosen the swamp adventure!')
        return swamp_adventure()
    else:
        print("Try again pick 1 or 2")
        return introduction()
    
#used in first decision
#Grace
def jungle_adventure():
    print("\nYou push through thick vines as crickets are chirping")
    print("A branch then falls on your head")
    print("Luckily the branch was small so you keep trucking on")
    print("You spot a small abandon manmade structure to the right\n")
    print("A: approach the structure to make a habitat")
    print("B: keep hiking along the rocky narrow trail")

#used in first decision
#Jacob
def swamp_adventure():
    print("\nYou sludge through the muck, misquitos are buzzing around your head.")
    print("You spot the watering hole you saw on the map orginally")
    print("We dont know if the water is still in the hole or if its drinkable\n")
    print("A:continue through the swamp in hopes of something better")
    print("B walk to the watering hole for the night and get some water")



def events(player):
    events=[
        ("Branch hits you",-10,"Bonk"),
        ("You find flint",+20,None),
        ("Cockroaches enter your backpack and eat your food",-15,None),
        ("You find coconuts",+10,"You now have water."),
        ("You find trashbags washed up on the shore",+10,"Make a Hut!")]
    

introduction()
set_player_name()
show_stats()
first_decsion()
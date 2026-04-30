#CIS 121 Final Project
#By Silas Pederson, Jacob Ryba, and Grace Metzger
import random
#for write_final_stats
import csv
print("Welcome to adventure game!")
#intro
def introduction():
    print("\nYour boat gets tipped over and you have to swim to an island")
    print("You have arrived at the island withonly have the clothes on your back and the stuff in your backpack thats salvageable")
    print("You will start with health 100")
    print("Lose or gain health with the actions you make, lose all points and it's game over!")

#Player Management
class Player:
    def __init__(self):
        self.name=""
        self.health=100
        self.inventory=[]
    
    def set_name(self):
        self.name=input("Enter your character's name: ")
    
    def show_stats(self):
        print(f"\nName: {self.name}")
        print(f"Health: {self.health}")
        print(f"Items in inventory:")
        if len(self.inventory) == 0:
            print("Empty")
        else:
            for item in self.inventory:
                print(f"- {item}")
        print()
    
    def add_item(self, item):
        self.inventory.append(item)
        print(f"You obtained: {item}")

    def change_health(self,amount):
        self.health += amount

p1=Player()
def set_player_name():
    p1.set_name()
def show_stats():
    p1.show_stats()

#game mechanics
def choices():

    while True:
        print('\nChoose option A or B')
        print('To show your stats press C:')
        chosen = input('Enter input:')
        if chosen.lower() == 'a':
            return 'A'

        elif chosen.lower() == 'b':
            return 'B'

        elif chosen.lower() == 'c':
            show_stats()

        else:   
            print('Not an option, try again.')
    
#this mechanic was created with the help of AI.
#it essentially just writes the final stats of the player into a csv
#file at the end of the game.
#plugs into game over mechanic
def write_final_stats():
    file_exists = False

    try:
        with open('final_stats.csv', 'r'):
            file_exists = True
    except:
        file_exists = False

    with open('final_stats.csv', 'a', newline='') as file:
        writer = csv.writer(file)

        # Delimiter 
        # Write Header if File is New:
        if not file_exists:
            writer.writerow(["Name", "Health", "Inventory"])

        # Convert inventory list to string
        inventory_str = ", ".join(p1.inventory) if p1.inventory else "Empty"

        writer.writerow([p1.name, p1.health, inventory_str])

#game over mechanic, closes game and uses write final stats function
def game_over():
    print('GAME OVER')
    #adds final stats into a supportive txt file, almost like a recipt for the player after
    #the game is over..
    write_final_stats()
    quit()

#battle mechanic, used in multiple choices throughout the game
def battle(target):
    enemy_num_A= random.randint(7,18)
    enemy_num_B= random.randint(22,29)
    print('\nFIGHTING MECHANIC:\n' \
    'To defeat the enemy, you must guess a number that falls inside a hidden range.' \
    'The range is always somewhere between 1 and 100.' \
    '\nIf your guess lands inside the range, you win the fight. If not… the enemy will attack you.')
    attack = int(input('Guess your number: '))
    if enemy_num_A < attack < enemy_num_B:
        print(f'You defeated the {target}!')
        return 'Win'
    else:
        print('Attack failed!')
        print(f'The {target} attacks you!')
        print(p1.health)
        print('Take 10 damage!')
        p1.change_health(-10)
        show_stats()
        if p1.health <= 0:
            game_over()
        return battle(target)
        

#beginning of game, all functions below will fall underneath this function here.
def first_decision():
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
        return first_decision()
    
#used in first decision
def jungle_adventure():
    print("\nYou push through thick vines as crickets are chirping")
    print("A branch then falls on your head")
    print("Luckily the branch was small so you keep trucking on")
    print("You spot a small abandon manmade structure to the right\n")
    print("The structure is small and humid may not be the best place to sleep but it may be better than the beach")
    print("Do you want to risk it and sleep in the structure press A or keep hiking and find a better place to sleep press B")
    print("A:you chose to stay in the stucture")
    print("B:you chose to keep hiking")

    choice = choices()
    if choice == "A":
        print("You decided to stay in the structure.")
            #if choice=="a":
        print("the safe choice is not always the best you the roof caved in and your stuck")
        game_over()
    
    elif choice == "B":
        print("You decided to keep hiking.")
        print("You come across a dirt path made by someone who was here before you. Maybe you aren't alone on this island?")
        print('Following the path, it splits into two directions.')
        print('On the right you see it leads to a shallow river, on the left you see a slippery hill.')
            #if choice==b
        #second decision
        print("A: Cross the shallow river")
        print("B: Climb the slippery hill")
        choice=choices()

        #if choice==A
        if choice == "A":
            print("You cross the river but you get bit by a snake and lose 20 health")
            p1.change_health(-20)
            show_stats()
            print('After the encounter with the snake, you see a boar approaching you.')
            print('You have two options')
            print('A: Fight the boar(risk) and possibly get food out of it.')
            print('B: Run Away from the boar.')
            chosen = choices()
            if chosen == 'A':
                battle('boar')
                print('You salvage food to eat from the boar +10 health!')
                p1.add_item("Boar Meat")
                p1.change_health(10)
                show_stats()
                print('After the battle and eating, you see a helicopter in the distance.')
                print("You're saved! You can finally escape the island!")
                game_over()




        elif choice == "B":        
            print("You climb the hill and find a cave to sleep in for the night +5 health")
            if p1.health >= 100:
                print('At maximum health')
            elif p1.health < 100:
                p1.change_health(5)
            print("You see a helicopter in the distance.")
            print("You're saved! You can finally leave this island!")
            game_over()
            
        
            #final decision 
            print("Do you want to A stay in the cave for the remainder of the game or B keep hiking to find the boat and escape the island")
            choice = choices()
            if choice == "A":
                print("You decide to sleep in the cave but you get bit by a spider and lose 10 health")
                p1.change_health(-10)
                show_stats()
                print("You are now stranded you failed to escape the island and you lose")
                game_over()
            if choice == "B":
                print("You decide to keep hiking but you get bit by a snake and lose 20 health")
                p1.change_health(-20)
                show_stats()
                print("You found the boat you escape the island and win the game!")
                game_over()



#used in first decision
def swamp_adventure():
    print("\nYou sludge through the muck, misquitos are buzzing around your head.")
    print("You spot the watering hole you saw on the map orginally")
    print("We dont know if the water is still in the hole or if its drinkable\n")
    print("A:continue through the swamp in hopes of something better")
    print("B: walk to the watering hole for the night and get some water")

    choice = choices()
    if choice == 'A':
        swamp_continued()
    elif choice == 'B':
        waterhole_continued()


#for swamp_adventure
def swamp_continued():
     print("\nYou continue walking through swamp in hopes of finding something better.")
     print("You hike your way all the way through the swamp and don't find anything better.")
     print("You enter into a jungle in hopes of finding clean water")
     print("You stumble upon a dark cave and you hear moving water coming from inside the cave.")
     print("A: You enter the cave to get water and shelter")
     print("B: You do not go in the cave and keep searching in hopes of finding something better")
     
     choice=choices()
     if choice == 'A':
        cave_adventure()
     elif choice == 'B':
        continued_walking()

#for swamp_adventure
def waterhole_continued():
     print("\nYou walk to the watering hole.")
     print("As you get closer and closer, the water starts to look cleaner and you see herbivore animals at the waterhole")
     print("The animals see you and run off into the tall swamp grass.")
     print("You reach the waterhole and it looks appear to be clean.")
     print("You drink some water from the hole and it is clean and refreshing.")
     print("Night is coming. You decide to stay by the waterhole for the night.")
     print("A: You go out into the jungle at dusk to get firefood and create a fire")
     print("B: You decided to stay by the waterhole for the night with no fire.")

     choice = choices()
     if choice == 'A':
        waterhole_fire()
     elif choice == 'B':
        waterhole_no_fire()
#for swamp_continued
def cave_adventure():
     print("\nYou enter the dark cave in hopes of finding clean water.")
     print("You keep walking farther and farther into the cave, it keeps on getting darker and darker the farther you go.")
     print("You reach the moving water inside the cave.")
     print("You drink some of the water and it is cold and refreshing")
     p1.add_item("Cave Water")
     print("You are exhausted from all the traveling you did today, you sit down near the moving water")
     print("You slowing dose off and eventually fall asleep.")
     print("You suddenly wake up to sound of something else walking in the cave. You do not know how long feel asleep for. Maybe 4-6 hours.")
     print("You hear the creature get closer and closer, the footsteps are getting louder and louder")
     print("And then all of a sudden they stop.")
     print("You know it is watching you.")
     print("You can't see anything.")
     print("All of a sudden the creature lunges at you.")
     print("It is a jaguar!")
     battle('Jaguar')
     print('After defeating the Jaguar you found a route to a boat and escaped the island!')
     game_over()


#for swamp_continued
def continued_walking():
     print("\nYou pass by the cave and continue on your journey to find shelter and clean water.")
     print("You make your make your way through the jungle. It is starting to get dark out.")
     print("The farther and farther you go into the jungle, the more dense it gets.")
     print("You decided to climb up a tall tree and stay there for the night. You are exhausted")
     print("You are about to dose off.")
     print("Then suddenly you see something in the distance.")
     print("It looks almost like a fire.")
     print("It is a fire!")
     print("A: You get out of the tree right now and go towards the fire in the dark.")
     print("B: You wait until morning when it is safer to go in the direction of the fire")
     choice = choices()
     if choice == 'A':
        go_towards_fire()
     elif choice == 'B':
        wait_until_morning()


#for waterhole_continued
def waterhole_fire():
     print("\nYou go out into the jungle and collect firewood.")
     p1.add_item("Firewood")
     print("You feel like you are being watched.")
     print("You collect as much firewood as possible and hurry back to the waterhole before anything bad happens.")
     print("You make your fire.")
     print("The fire scares off any predators that are watching you.")
     print("You fall asleep.")
     print("Suddenly you wake up to a very bright light being shined at you.")
     print("Its a helicopter!!")
     print("They were able to spot you because of the fire you made!")
     print("The helicopter lowers itself and lands in the swamp.")
     print("Its a rescue team.")
     print("You get in the helicopter and survive safely!")
     game_over()


#for waterhole_continued
def waterhole_no_fire():
     print("\nYou decide to not get firefood and to just sleep by the waterhole.")
     print("You fall asleep.")
     print("You wake up to the grass around you moving")
     print("You get up and look around")
     print("The moonlight shows soemthing in the grass moving towards you.")
     print("It gets closer and closer.")
     print("It stands up and lets out a roar.")
     print("It is a giant Sloth Bear.")
     battle("Sloth Bear")
     print('After the fight, you decide to eat the remains\n without any food, you are unable to cook the meat, this makes you very sick.')
     print("You die.")
     game_over()



#for continued_walking
def go_towards_fire():
     print("\nYou decide it is best to go towards the fire now.")
     print("You climb down from the tree and start heading towards the fire.")
     print("The jungle is getting very dense and it is getting harder and harder to see the fire.")
     print("You keep on moving towards the fire.")
     print("Out of no where you feel a sharp sting on your right calf.")
     print("You fall down.")
     print("A viper has bit you, Take 10 damage.")
     p1.change_health(-10)
     result = battle('Viper')
     if result != 'Win':
        print("After the fight, You start feeling the vemon slowing down your body.")
        print("You no longer are able to move or feel your right leg.")
        print("Soon you can no longer move and pass out")
        print("You never wake up.")
        game_over()
     else:
        print("You managed to fight off the viper and reach the fire.")
        print("It belongs to a group of researchers who help you escape the island!")
        game_over()



#for contined_walking
def wait_until_morning():
     print("\nYou decide to wait until morning when it is safer to go towards the location of the fire.")
     print("Once the sun rises, you make your way down the tree and head towards the direction of the fire.")
     print("The jungle is very dense but you know you are close.")
     print("You look up in the sky and are able to see the smoke from the fire from the night before.")
     print("You contine making your way closer and closer.")
     print("As you get closer you start to hear voices.")
     print("You feel relieved and start running towards the voices.")
     print("You make your final push out of the brush.")
     print("It is a group of people making a documentary about the jungle.")
     print("You are saved!!")
     game_over()




    
#starts the game and follows this order
set_player_name()
introduction()
show_stats()
#the entire game falls within the function below...
first_decision()
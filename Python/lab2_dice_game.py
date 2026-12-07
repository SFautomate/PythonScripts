# This is a script from SFautomate
# create random number
import random
print('Welcome to Casino Humber')
print('You will throw two dices after filling the pot')
print('You will win 5$ if your dices add up to 7')
print('You will winn the game if your pot doubled')
print('one round will cost you 1$')

# counter for rounds played
rounds = 0

# asking for the starting amount
starting_pot = int(input('How much $ will you put in the pot? '))

# setting a second variable for pot, to be able to later check if the pot doubled
pot = starting_pot

while True:

    # counting rounds played
    rounds = rounds + 1

    # rolling two dices with numbers from 1 to 6, 1 and 6 included
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    # calculating the sum of two dices amount
    dice_sum = dice1 + dice2
    #printing what the user rolled with the dices and the sum of both
    print('You rolled a:', dice1, 'and a:', dice2, 'which adds up to: ', dice_sum)

    # adding 5 dollar to the pot if the user rolls a 7
    if dice_sum == 7:
        pot = pot + 5
        print('You rolled a 7 / Nice 1')
    # deducting 1 dollar user rolls something else than a 7
    else:
        pot = pot + -1

    #checking if the pot doubled or reached zero to stop execution
    if pot >= starting_pot * 2 or pot <= 0:
        break

    #print win if pot doubled
if pot >= starting_pot * 2:
    print("You doubled to:", pot, "$ and win!!!")
    # print lost if pot empty
elif pot <= 0:
    print("You lost all")

# print how many rounds played
print('you played:',rounds,'rounds')
print("The End")
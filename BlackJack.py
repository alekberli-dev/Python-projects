print("---BlackJack---\n")

while True:
    #Making cards list and their scores
    def king():
        return + 10
    def queen():
        return + 10
    def jack():
        return + 10

    cards_list = [2, 3, 4, 5, 6, 7, 8, 9, 10, king(), queen(), jack()]

    #Giving 2 cards to both of the players
    import random

    bot = 0
    player = 0

    def deal(card):
        for cards in range(2):
            cards = random.choice(cards_list)
            card += cards
        return card

    player = deal(player)
    bot = deal(bot)
    print(f"Your score: {player}")
    print(f"Bot`s score: {bot}\n")

    #Creating hit function
    def hit(score):
        card = 0
        card += random.choice(cards_list)
        return card + score

    #Entering cycle while to calculate the final score
    while True:
        print("\n")
        input1 = input("Hit or stand (h/s): ")
        if input1 == "h":
            if player <= 21:
                player = hit(player)
                print(player)
                if bot < 17:
                    bot = hit(bot)
            else:
                print("Your score is more than 21 that means you can`t hit")
                continue
        elif input1 == "s":
            print("You standed or lost, bot hits while his score will be more than 17")
            if bot < 17:
                while bot < 17:
                    bot = hit(bot)
            break
        else:
            print("Enter 'h' or 's' ")
            continue

    print(f"This is your final score {player}")
    print(f"This is bot`s final score {bot}\n")

    #Defining who got blackjack
    if player == 21:
        print("You got BlackJack")
    elif bot == 21:
        print("Your opponent got BlackJack\n")

    #Defing winner and loser
    if player > bot:
        print("You win!\n")
    elif bot > player:
        print("You lose.\n")
    else:
        print("Draw\n")

    #Creating function that starts the game again
    print("Do you want to start again?")
    start = input("y/n: ")
    if start == "y":
        continue
    elif start == "n":
        break
    else:
        print("Error")
        break
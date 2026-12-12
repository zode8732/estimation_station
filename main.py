print("started game")

game_state = True
if input("play game? (y/n) : ") == "n":
    game_state = False

while game_state:
    import terminal_game
    terminal_game.run()
    if input("play again? (y/n) : ") == "n":
        game_state = False

print("gg")

# done
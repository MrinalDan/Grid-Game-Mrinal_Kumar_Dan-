import random

import pandas as pd

grid_size = int(input("Enter grid size"))

max_total = grid_size * grid_size

player_dict = {'Player 1': [], 'Player 2': [],'Player 3': [],'Player 4': []}
dice_roll_history = {'Player 1': [], 'Player 2': [],'Player 3': [],'Player 4': []}
latest_dice_value = 0

n = 1
winner = None
while True:
    dice_value = random.randint(1,6)
    if not len(player_dict[f'Player {n}']):
        player_dict[f'Player {n}'].append(dice_value)
        dice_roll_history[f'Player {n}'].append(dice_value)

    else:
#       print("In")
        if player_dict[f'Player {n}'][-1] + dice_value > max_total:
            player_dict[f'Player {n}'].append(player_dict[f'Player {n}'][-1])
            dice_roll_history[f'Player {n}'].append(dice_value)

        else:
            player_dict[f'Player {n}'].append(player_dict[f'Player {n}'][-1] + dice_value)
            dice_roll_history[f'Player {n}'].append(dice_value)
            if player_dict[f'Player {n}'][-1] == max_total:
                winner = n
                break

#    print(player_dict[f'Player {n}'])
    if n == 4:
        n = 1
    else:
        n += 1
winner_list = []
for i in range(1,5):
    if i == n:
        winner_list.append(1)
    else:
        winner_list.append(0)
list_value = {
    "Players": ["Player 1","Player 2", "Player 3", "Player 4"],
    "Dice Roll History":[i for i in dice_roll_history.values()],
    "Position History":[i for i in player_dict.values()],
"Win Status":winner_list}





df = pd.DataFrame(list_value)
print(df)
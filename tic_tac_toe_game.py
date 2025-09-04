############## ХРЕСТИКИ-НУЛИКИ  #################

import random
import time

#   #   #   #   #   Функції  #   #   #   #   #


def print_board(board):                 #   виведення робочого поля
    print("=" * 50)
    print("\n")
    print(f"\033[36m {board[0]} | {board[1]} | {board[2]} \033[0m")
    print(f"\033[36m---+---+---\033[0m")
    print(f"\033[36m {board[3]} | {board[4]} | {board[5]} \033[0m")
    print(f"\033[36m---+---+---\033[0m")
    print(f"\033[36m {board[6]} | {board[7]} | {board[8]} \033[0m")
    print("\n")
    print("=" * 50)

def check_win(board, mark):             #   функція перевірки виграшу
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],             #  це виграшні комбінації по горизонталі
        [0, 3, 6], [1, 4, 7], [2, 5, 8],             #   по вертикалі
        [0, 4, 8], [2, 4, 6]                         #   по діагоналі
    ]

    for combination in win_combinations:
        if all(board[i] == mark for i in combination):
            return True

    return False

def is_board_full(board):              #    функція для перевірки нічиї (чи заповнене ігрове поле)
    return " " not in board



def find_winning_move(current_board, mark):            #   функція, за якою буде шукати ймовірний виграш комп.
    for i in range(9):
        if current_board[i] == " ":
            current_board[i] = mark
            if check_win(current_board, mark):
                current_board[i] = " "
                return i
            current_board[i] = " "
    return None

#   #   #   #   #   вибір знаку та рівня складності #   #   #   #   #


def play_tic_tac_toe(pet_info = None):
    board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]

    pet_name = pet_info['name'].title() if pet_info else "Улюбленець"
    print(f"\n\033[35mРозпочинаємо гру в Хрестики-нулики з {pet_name}! \033[0m")

    player_mark = ""
    while True:
        choice = input("\033[35mОберіть ваш знак: 1 - 'X' (хрестик) | 2 - '0' (нулик):\033[0m").upper().strip()
        if (choice in ["1", "2"]):
            if (choice == "1"):
                print("Ви обрати 'X'")
                player_mark = "X"
            else:
                print("Ви обрати '0'")
                player_mark = "0"
            break
        else:
            print("\033[31mНекоректний вибір! Будь ласка, введіть '1' або '2'.\033[0m")

##########  рівні складності

    difficulty = ""                                  # 2 рівня складності
    while True:
        difficulty = input("\033[36mОберіть рівень складності для улюбленця: 1 - легкий | 2 - складний: \033[0m").strip()
        if difficulty in ["1", "2"]:
            break
        else:
            print("\033[31mНекоректний ввід! Оберіть 1 або 2!\033[0m")

########

    pet_mark = "0" if player_mark == "X" else "X"
    print("\033[36mКлітинки нумеруються від 1 до 9, зліва направо, зверху вниз.\033[0m")

    current_move = "X"        # X - завжди ходить першим
    print_board(board)
    time.sleep(1)

    #   #   #   #   #   ІГРОВИЙ цикл    #   #   #   #   #


    while True:
        if (current_move == player_mark):           # хід гравця
            try:
                move = int(input("\033[32mВаш хід! Введіть номер клітинки (1-9): \033[0m")) - 1
                if (0 <= move <= 8 and board[move] == " "):
                    board[move] = player_mark
                    current_move = pet_mark
                else:
                    print("\033[31mНекоректний хід або клітинка вже зайнята! Спробуйте ще раз в діапазоні (1-9)\033[0m")
                    continue

            except ValueError:
                print("\033[31mБудь ласка, введіть число від 1 до 9!\033[0m")
                continue
        else:
            print(f"\033[35m{pet_name} думає...\033[0m")
            time.sleep(1)

            move_make = None                        #   змінна для збереження індексу клітинки, куди походить улюбленець

            if (difficulty == "1"):                 #    легкий рівень
                available_moves = []                #   це буде список можливих ходів
                for i, cell in enumerate(board):
                    if (cell == " "):
                        available_moves.append(i)

                if available_moves:
                    move_make = random.choice(available_moves)     # рандомний вибір для копм. із наявних варіантів

            else:                               # складний рівень
                move_make = find_winning_move(board, pet_mark)

                if move_make is None:                            # якщо він не може виграти, то пробує заблокувати гравця
                    move_make = find_winning_move(board, player_mark)

                if move_make is None and board[4] == " ":        #   пробує зайняти центр
                    move_make = 4

                if move_make is None:                            #   займає кути
                    corners = [0, 2, 6, 8]
                    random.shuffle(corners)                 # роблю перемішування, щоб кути не повторювались
                    for i in corners:
                        if board[i] == " ":
                            move_make = i
                            break

                if move_make is None:                      # якщо немає куди піти, обираю простий спосіб
                    available_moves = [i for i, cell in enumerate(board) if cell == " "]
                    if available_moves:
                        move_make = random.choice(available_moves)

            if move_make is not None:           #   якщо хід знайдено то робимо його
                board[move_make] = pet_mark
                current_move = player_mark

        print_board(board)

    ######################## перевірка виграшу

        if check_win(board, player_mark):
            print("\033[32mВітаємо! Ви перемогли!🥳\033[0m")
            if pet_info:
                pet_info["happiness"] = min(100, pet_info["happiness"] + 15)
                pet_info["energy"] = max(0, pet_info["energy"] - 10)
            break

        elif check_win(board, pet_mark):
            print(f"\033[31m{pet_name} переміг(ла)!👏\033[0m")
            if pet_info:
                pet_info["happiness"] = min(100, pet_info["happiness"] + 12)
                pet_info["energy"] = max(0, pet_info["energy"] - 12)
            break

        elif is_board_full(board):
            print("\033[33mНічия! Це була гарна гра!🤝\033[0m")
            if pet_info:  # Оновлюємо показники
                pet_info["happiness"] = min(100, pet_info["happiness"] + 10)
                pet_info["energy"] = max(0, pet_info["energy"] - 10)
            break

    print("\033[35mГра в хрестики-нулики завершена!\033[0m")
    time.sleep(2)
























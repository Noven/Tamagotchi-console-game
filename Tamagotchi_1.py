#_________My_first_GAME_________

import time       #   інпортую для затримки часу

import tic_tac_toe_game

# змінні, які будуть друкувати улюбленця.

pic_dog = r"""
      /^ ^\
     / 0 0 \
     V\ Y /V
      / - \
     /    |
    V__) ||
"""

pic_cat = r"""
      /\_/\  (
     ( ^.^ ) _)
       \"/  (
     ( | | )
    (__d b__)
"""



def display_pet_data(pet_info):                 # функція для відображення даних улюбленця
    print()
    print("=" * 50)
    print(f"Ваш {pet_info['type']}: \033[34m'{pet_info['name'].title()}'\033[0m")

    if (pet_info["type"].lower() == "пес"):
        print(f"\033[33m{pic_dog}\033[0m")
    elif (pet_info["type"].lower() == "кіт"):
        print(f"\033[33m{pic_cat}\033[0m")
    else:
        print("\033[31mНевідомий тип улюбленця\n(оберіть 'кіт' або 'пес')\033[0m")

    print(f"\033[35mСитість: {pet_info['hunger']}%\n\tЩастя: {pet_info['happiness']}%\033[0m")
    print(f"\t\t\033[35mЕнергія: {pet_info['energy']}%\n\t\t\t\033[36mСтан: {pet_info['state']}\033[0m")
    print("=" * 50)

    # повідомлення про кількість ходів до кінця гри
    soon_over = None

    if (pet_info["warning_hunger"] > 0):
        soon_over = pet_info["limit_warning"] - pet_info["warning_hunger"]
        if (0 < soon_over <= 2):
            print(f"\033[31mУвага! Залишилося {soon_over} дія(ї) до загибелі від голоду!\033[0m")
            if (soon_over == 1):
                print("\033[31mЦе може бути останній хід! Нагодуйте тваринку!\033[0m")


    if (pet_info["warning_happiness"] > 0):
        soon_over = pet_info["limit_warning"] - pet_info["warning_happiness"]
        if (0 < soon_over <= 2):
            print(f"\033[31mУвага! Залишилося {soon_over} дія(ї) до втечі через засмучення!\033[0m")
            if (soon_over == 1):
                print("\033[31mЦе може бути останній хід! Розвеселіть тваринку!\033[0m")

    if (pet_info["warning_energy"] > 0):
        soon_over = pet_info["limit_warning"] - pet_info["warning_energy"]
        if (0 < soon_over <= 2):
            print(f"\033[31mУвага! Залишилося {soon_over} дія(ї) до виснаження!\033[0m")
            if (soon_over == 1):
                print("\033[31mЦе може бути останній хід! Вкладіть спатки улюбленця!\033[0m")
    print()


#   функції для дій з улюбленцем



def feed_pet(pet_info):                  #  годувати тваринку
    pet_info["hunger"] += 20
    if (pet_info["hunger"] > 100):
        pet_info["hunger"] = 100
    pet_info["happiness"] += 1.5

    if (pet_info["happiness"] > 100):
        pet_info["happiness"] = 100

    if (pet_info["type"] == "пес"):
        print(f"\033[35m{pet_info['name'].title()} із задоволенням поїв(ла)!\nГав-Гав!:)\033[0m")
    else:
        print(f"\033[35m{pet_info['name'].title()} із задоволенням поїв(ла)!\nМ-р-р-р М-р-р-р-р!:)\033[0m")

    time.sleep(2)


def play_pet(pet_info):                  #  гратись з тваринкою
    print(f"\n\033[35mЯк граємось з улюбленцем?\033[0m")

    if (pet_info["type"] == "пес"):
        print("\033[32m1 - Кинути м'ячик ⚾️\n2 - Почухати за вушком 🐶\n3 - Хрестики-нулики ❌/⭕️\033[0m")
    elif (pet_info["type"] == "кіт"):
        print("\033[32m1 - Гра з лазерною указкою 🔴\n2 - Погладити 🐈\n3 - Хрестики-нулики ❌/⭕️\033[0m")

    while True:
        choice_game = input("Оберіть дію (1-3): ").strip()
        if (choice_game in ["1", "2", "3"]):
            break
        else:
            print("\033[31mБудь ласка, оберіть від 1 до 3!\033[0m")

    if (pet_info["type"] == "пес"):
        if (choice_game == "1"):
            pet_info["happiness"] += 12
            pet_info["energy"] -= 11
            print(f"\033[35m{pet_info['name'].title()} побіг за м'ячиком, грається з ним)\033[0m⚾️")

        elif (choice_game == "2"):
            pet_info["happiness"] += 8
            pet_info["energy"] += 4
            print(f"\033[35m{pet_info['name'].title()} Мило гавкає, коли чешуть за вушком!\033[0m🐶")

        elif (choice_game == "3"):
            print(f"\033[35mЧас зіграти в хрестики-нулики!)\033[0m❌/⭕️")
            tic_tac_toe_game.play_tic_tac_toe(pet_info)

    elif (pet_info["type"] == "кіт"):
        if (choice_game == "1"):
            pet_info["happiness"] += 12
            pet_info["energy"] -= 11
            print(f"\033[35m{pet_info['name'].title()} весело ганяється з лазером!\033[0m🔴")

        elif (choice_game == "2"):
            pet_info["happiness"] += 8
            pet_info["energy"] += 4
            print(f"\033[35m{pet_info['name'].title()} муркоче від задоволення!\033[0m😻")

        elif (choice_game == "3"):
            print(f"\033[35mЧас зіграти в хрестики-нулики!)\033[0m❌/⭕️")
            tic_tac_toe_game.play_tic_tac_toe(pet_info)

    if (pet_info["energy"] <= 10):
        print(f"\033[31m{pet_info['name'].title()}(у) потрібно відпочити, дуже втомлений(а)...\n\033[0m")

    time.sleep(2)


def sleep_pet(pet_info):                  #  відпочинок тваринки
    print(f"\n\033[35mТ-с-с-с!{pet_info['name'].title()} відпочиває...\033[0m")
    if (pet_info["type"] == "пес"):
        print('\033[33m' r"""
                /^--^\     _,,,---,,_
          Zzz  / - -  `.-'    -.  ;-;;,_
               |  .-.  ) )-,_. ,\ (  `'-'
              '---''(_/--'  `-'\_)   
               
           """'\033[0m')
    else:
        print('\033[33m' r"""
        
               |\      _,,,---,,_
        ZZZzz /,`.-'`'    -.  ;-;;,_
             |,4-  ) )-,_. ,\ (  `'-'
            '---''(_/--'  `-'\_)   
        
           """'\033[0m')

    pet_info["energy"] += 30
    if (pet_info["energy"] > 100):
        pet_info["energy"] = 100

# # # # # # # # # коли тваринка голодна, то прокидається одразу

    hunger_per_sec = 1.5          # втрата голоду в секунду сну
    total_sleep = 5             # загальна тривалість сну
    sleep_interval = 0.5        # інтервал перевірки

    sleep_time = 0
    while (sleep_time < total_sleep):
        time.sleep(sleep_interval)

        sleep_time += sleep_interval

        pet_info["hunger"] -= hunger_per_sec * sleep_interval
        if (pet_info["hunger"] < 0):
            pet_info["hunger"] = 0

        if (pet_info["hunger"] <= 10):
            pet_info["energy"] -= 5
            print(f"\033[31m{pet_info['name'].title()} прокинувся, бо дуже голодний(а)...\n\033[0m")
            return

    print(f"\033[35m{pet_info['name'].title()} чудово поспав(ла)!\033[0m")


def update_state_pet(pet_info):             # зміна статусу

####### нормалізація показників

    if (pet_info["hunger"] > 100):
        pet_info["hunger"] = 100
    if (pet_info["happiness"] > 100):
        pet_info["happiness"] = 100
    if (pet_info["energy"] > 100):
        pet_info["energy"] = 100

    if (pet_info["hunger"] < 0):
        pet_info["hunger"] = 0
    if (pet_info["happiness"] < 0):
        pet_info["happiness"] = 0
    if (pet_info["energy"] < 0):
        pet_info["energy"] = 0

    # # # # # # # лічильники завершення # # # # # # #
    if (pet_info["hunger"] == 0):
        pet_info["warning_hunger"] += 1
    else:
        pet_info["warning_hunger"] = 0

    if (pet_info["happiness"] == 0):
        pet_info["warning_happiness"] += 1
    else:
        pet_info["warning_happiness"] = 0

    if (pet_info["energy"] == 0):
        pet_info["warning_energy"] += 1
    else:
        pet_info["warning_energy"] = 0
    # # # # # # # # # # # # # # # # # # #

    if (pet_info["warning_hunger"] >= pet_info["limit_warning"] - 1 and pet_info["hunger"] == 0):
        pet_info["state"] = f"\033[31mПОМИРАЄ з голоду _х_х_\033[0m"

    elif (pet_info["warning_happiness"] >= pet_info["limit_warning"] - 1 and pet_info["happiness"] == 0):
        pet_info["state"] = f"\033[31mДуже сумує:( може втекти!\033[0m"

    elif (pet_info["warning_energy"] >= pet_info["limit_warning"] - 1 and pet_info["energy"] == 0):
        pet_info["state"] = f"\033[31mДуже втомлений:(\033[0m"


    elif (pet_info["hunger"] < 20):
        pet_info["state"] = "голодний :0"

    elif (pet_info["happiness"] < 20):
        pet_info["state"] = "сумний :("

    elif (pet_info["energy"] < 20):
        pet_info["state"] = "втомлений :/"

    elif (pet_info["hunger"]  >= 90 and pet_info["happiness"] >= 90 and pet_info["energy"] >= 90):
        pet_info["state"] = "неймовірний :D лю<З"

    elif (pet_info["hunger"] >= 70 and pet_info["happiness"] >= 70 and pet_info["energy"] >= 70):
        pet_info["state"] = "чудовий :)"

    else:
        pet_info["state"] = "нормальний"


############# інтерактивна частина  ################

while True:

    try:
        choice_user = int(input("Оберіть свого улюбленця ('1'- кіт / '2' - пес): "))

        if (choice_user in [1, 2]):
            break
        else:
            print("\033[31mВведіть '1' або '2'!\033[0m")

    except ValueError:
        print("\033[31mВведіть число\033[0m")

pet_type_choice = "кіт" if choice_user == 1 else "пес"

pet_name_choice = input("Введіть ім'я Вашого улюбленця: ")

#  словник з інформацією про улюбленця

my_pet = {
    "name": pet_name_choice,
    "type": pet_type_choice.lower(),
    "hunger": 50,
    "happiness": 70,
    "energy": 60,
    "state": "",
    "warning_hunger": 0,            # лічильники, щоб тваринка не одразу помирала (або тікала)
    "warning_happiness": 0,
    "warning_energy": 0,
    "limit_warning": 3
}

update_state_pet(my_pet)
display_pet_data(my_pet)
magic_potion = True

while True:

    print("\n\033[32mМожливі дії: 'годувати', 'гратись', 'спати', 'пропуск', 'вийти'.\033[0m")
    command = input("Введіть дію: ").lower().strip()

    # # # # #   зміна показників     # # # # #

    my_pet["hunger"] -= 4
    if (my_pet["hunger"] < 0):
        my_pet["hunger"] = 0

    my_pet["happiness"] -= 4
    if (my_pet["happiness"] < 0):
        my_pet["happiness"] = 0

    my_pet["energy"] -= 3
    if (my_pet["energy"] < 0):
        my_pet["energy"] = 0

    # # # # #   виконання команд    # # # # #

    if (command == "годувати"):
        feed_pet(my_pet)
    elif (command == "гратись"):
        play_pet(my_pet)
    elif (command == "спати"):
        sleep_pet(my_pet)
    elif (command == "пропуск"):
        print(f"\n\033[33m{my_pet['name'].title()} чекає на ваші дії, нудьгує та голодніє...\033[0m")
    elif (command == "вийти"):
        print("\n\033[34mДякуємо за гру! \n\033[33mДо зустрічі:)\033[0m")
        break
    else:
        print("\033[31mНевідома команда! Будь ласка, оберіть зі списку.\033[0m")

    update_state_pet(my_pet)
    display_pet_data(my_pet)

    will_lose = False
    if (my_pet["warning_hunger"] == my_pet["limit_warning"] - 1 and my_pet["hunger"] == 0):
        will_lose = True
    elif (my_pet["warning_happiness"] == my_pet["limit_warning"] - 1 and my_pet["happiness"] == 0):
        will_lose = True
    elif (my_pet["warning_energy"] == my_pet["limit_warning"] - 1 and my_pet["energy"] == 0):
        will_lose = True

    if will_lose:
        print("\n\033[31mУВАГА! Наступний хід може призвести до завершення гри!\033[0m")

        while True:
            chose = input("Ви впевнені, що хочете продовжити? (так/ні): ").lower().strip()
            if (chose == "так"):
                break
            elif (chose == "ні"):
                print("\033[33mДія скасована. Будь ласка, оберіть іншу, щоб врятувати свого улюбленця!\033[0m")
                break
            else:
                print("\033[31mБудь ласка, введіть 'так' або 'ні'.\033[0m")

        if (chose == "ні"):
            continue

    # # # # #   умови програшу     # # # # #

    if (my_pet["warning_hunger"] >= my_pet["limit_warning"]):
        print(f"\n\033[31m{my_pet['name'].title()} був(ла) дуже голодний(а) і пішов у кращий світ!\033[0m")
        print(r"""
               <***>
            _  //^\\  _ 
           / \/('_')\/ \
           |  \/`-'\/  |
           |  /  ,  \  |
           | ( -.!.- ) |
           |  './_\.'  |
           |   |   |   |
           |   |   |   |
           |  /|   |\  |
           |/' |   | `\|
           '  /     \  '
             /       \
             `"""""""`
        """)
        break

    if (my_pet["warning_happiness"] >= my_pet["limit_warning"]):
        print(f"\n\033[31m{my_pet['name'].title()} так засумував(ла), що втік(ла) від вас!\033[0m\n")
        print("На підлозі ви знаходите записку: 'Я більше не можу так жити. Прощавай!'")

        if (my_pet["type"] == "пес"):
            print('\033[33m'r"""
                 /^ ^\
                ( •ᴥ• )   гав-гав, я втік(ла)!
                /   づ
            """'\033[0m')

        else:
            print('\033[33m'r"""
                (\__/)
                ( •ㅅ•)   мяу, я втік(ла)!
               / 　 づ
            """'\033[0m')
        break

    if (my_pet["warning_energy"] >= my_pet["limit_warning"]):
        print(f"\n\033[31m{my_pet['name'].title()} дуже виснажений(а) і заснув!\033[0m")

        if (my_pet["type"] == "пес"):
            print('\033[33m'r"""
                 /^ ^\
                ( x_x )  *падає без сил*
                /  |  \  ...zzZ
                 || ||
            """'\033[0m')

        else:
            print('\033[33m'r"""
                (\__/)
                ( x_x )     *лежить без руху*
                (  --  )つ   ...zzZ
            """'\033[0m')

        if (magic_potion):
            while True:
                user_choice = input("\033[35mУ вас є чарівне зілля! Хочете використати, щоб врятувати улюбленця? (так/ні): \033[0m").lower().strip()
                if (user_choice in ["так", "ні"]):
                    break
                else:
                    print("\033[31mБудь ласка, введіть 'так' або 'ні'!\033[0m")

            if (user_choice == "так"):
                magic_potion = False
                my_pet["hunger"] += 13
                my_pet["happiness"] += 13
                my_pet["energy"] += 25
                my_pet["warning_hunger"] = 0
                my_pet["warning_happiness"] = 0
                my_pet["warning_energy"] = 0
                update_state_pet(my_pet)
                print(f"\033[32m{my_pet['name'].title()} прокинувся(лась) і почувається значно краще! Зілля використано.\033[0m")
                display_pet_data(my_pet)
                continue
            else:
                print(f"\n\033[31m{my_pet['name'].title()} настільки втомився(лась), що його(її) забрали Феї Сну\n\tдо казкової країни, щоб він(вона) міг(могла) відпочити як слід! ✨\033[0m")
                if (my_pet["type"] == "пес"):
                    print('\033[33m'r"""
                                         _   _
                                        ( \./ )
                                       (  o.o  )  *zZz*
                                        > ~~~ <
                                       / / ` \ \
                                       /|   |\
                                      / |   | \
                                     (___) (___)  ✨✨
                                   """'\033[0m')

                else:
                    print('\033[33m'r"""
                                         _   _
                                        ( \./ )
                                       (  =.=  )  *мяу-zZz*
                                        > ~~~ <
                                       / / ` \ \
                                       /|   |\
                                      / |   | \
                                     (___) (___)  ✨✨
                                   """'\033[0m')
                break

        else:
            print(f"\n\033[31mНа жаль, у вас немає чарівного зілля. {my_pet['name'].title()} настільки втомився(лась), що його(її) забрали Феї Сну\n\tдо казкової країни, щоб він(вона) міг(могла) відпочити як слід! ✨\033[0m")
            if (my_pet["type"] == "пес"):
                print('\033[33m'r"""
                                  _   _
                                 ( \./ )
                                (  o.o  )  *zZz*
                                 > ~~~ <
                                / / ` \ \
                                /|   |\
                               / |   | \
                              (___) (___)  ✨✨
                            """'\033[0m')

            else:
                print('\033[33m'r"""
                                  _   _
                                 ( \./ )
                                (  =.=  )  *мяу-zZz*
                                 > ~~~ <
                                / / ` \ \
                                /|   |\
                               / |   | \
                              (___) (___)  ✨✨
                            """'\033[0m')
            break















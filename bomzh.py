import random
from colorama import Fore, init, Style
init()

def choose_action():
    while True:
        print("1-купить еды")
        print("2-поесть")
        print("3-пропустить день")
        print("0-выход из игры")
        try:
            action = int(input("Введите Номер Действия: "))
        except ValueError:
            print(Fore.RED + "Error! Введите цифру:"  + Style.RESET_ALL)
            continue
        if action < 0 or action > 3:
            print(Fore.RED + "Ошибка, Вы ввели не верный номер"  + Style.RESET_ALL)
            continue
        else: 
            break
    return action

def apply_action(action, hp, money, food):
    if action == 1:
        money -= 1
        food += 1
    elif action == 2:
        food -= 1
        hp += 2
    return (hp, money, food)

def random_event(hp, money, food):
    rnd = random.randint(1, 6)
    if rnd == 1:
        print(Fore.GREEN + "Вы Нашли Мелочь(Деньги +1)" + Style.RESET_ALL)
        money += 1
    elif rnd == 2:
        print(Fore.RED + "Голод(Еда -1)"  + Style.RESET_ALL)
        food -= 1
    elif rnd == 3:
        print(Fore.RED + "Нападение гопников(здоровье -3, деньги -1)"  + Style.RESET_ALL)
        hp -= 3
        money -= 1
    elif rnd == 4:
        print("День прошёл без изменений")
    elif rnd == 5:
        print(Fore.GREEN + "Счастливый Случай(Здоровье +1)"  + Style.RESET_ALL)
        hp += 1
    elif rnd == 6:
        print(Fore.RED + "Вы потеряли деньги(Деньги -1)"  + Style.RESET_ALL)
        money -= 1
    return [hp, money, food]

def print_stats(hp, money, food, day):
    print("=" * 40)
    print(f"День: {Fore.BLUE}{day}{Style.RESET_ALL}")
    print(f"Здоровье: {Fore.BLUE}{hp}{Style.RESET_ALL}")
    print(f"Деньги: {Fore.BLUE}{money}{Style.RESET_ALL}")
    print(f"Еда: {Fore.BLUE}{food}{Style.RESET_ALL}")
    return

def main():
    hp = 10
    money = 5
    food = 3
    day = 1
    while day <= 10:
        print_stats(hp, money, food, day)
        action = choose_action()
        if action == 0:
            print(Fore.BLUE + "Game Over. Вы отказались от игры" + Style.RESET_ALL)
            return
        (hp, money, food) = apply_action(action, hp, money, food)
        [hp, money, food] = random_event(hp, money, food)
        if food <= 0:
            print(Fore.RED + "Game Over. Умер от голода" + Style.RESET_ALL)
            return  
        if hp <= 0:
            print(Fore.RED + "Game Over. Умер по состоянию здоровья" + Style.RESET_ALL)
            return
        if day == 10:
            print(Fore.YELLOW + "WIN! Поздравляем! Вы прожили 10 дней бомжом." + Style.RESET_ALL)
            return
        day += 1
    
main()
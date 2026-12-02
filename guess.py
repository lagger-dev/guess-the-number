"""guess-the-number: угадай число с подсказками «больше» и «меньше».

Запуск:  python guess.py
         python guess.py --max 1000 --tries 10
"""
import argparse
import random
import sys


def play(low, high, tries, rng=random, input_fn=input, out=print):
    """Одна партия. Возвращает число попыток, если угадал, или None, если проиграл."""
    secret = rng.randint(low, high)
    out(f"Я загадал число от {low} до {high}. У тебя {tries} попыток.")
    used = 0  # засчитанные попытки
    while used < tries:
        raw = input_fn(f"Попытка {used + 1} (осталось {tries - used}): ").strip()
        if not raw.lstrip("-").isdigit():
            out("Нужно ввести целое число. Попытка не засчитана.")
            continue
        guess = int(raw)
        if not low <= guess <= high:
            out(f"Число должно быть от {low} до {high}. Попытка не засчитана.")
            continue
        used += 1
        if guess == secret:
            out(f"Угадал за {used} попыток!")
            return used
        out("Больше ⬆" if guess < secret else "Меньше ⬇")
    out(f"Попытки закончились. Я загадал {secret}.")
    return None


def main():
    parser = argparse.ArgumentParser(description="Угадай число с подсказками")
    parser.add_argument("--max", type=int, default=100, help="верхняя граница (нижняя 1)")
    parser.add_argument("--tries", type=int, default=7, help="сколько попыток")
    args = parser.parse_args()
    if args.max < 2 or args.tries < 1:
        sys.exit("Нужно --max от 2 и --tries от 1.")

    wins = 0
    try:
        while True:
            if play(1, args.max, args.tries) is not None:
                wins += 1
            again = input("Сыграем ещё? (Enter да, n нет): ").strip().lower()
            if again in ("n", "нет", "no"):
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print(f"Побед: {wins}. Спасибо за игру!")


if __name__ == "__main__":
    main()

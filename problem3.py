def get_user_card():
    """Prompts the user to input 6 unique numbers between 1 and 60."""
    user_card = []
    print("\n--- YOUR CARD ---")
    while len(user_card) < 6:
        try:
            prompt = f"Enter number {len(user_card) + 1} (1-60): "
            num = int(input(prompt))

            if not (1 <= num <= 60):
                print("Error: Number must be between 1 and 60.")
            elif num in user_card:
                print("Error: You already entered that number. Please enter a unique number.")
            else:
                user_card.append(num)
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")
    return sorted(user_card)


def get_winning_numbers_from_user():
    """Prompts the user to input the 6 winning numbers, for testing or simulating a draw."""
    winning_numbers = []
    print("\n--- SET WINNING NUMBERS ---")
    print("Enter the 6 winning numbers (1-60):")
    while len(winning_numbers) < 6:
        try:
            prompt = f"Winning number {len(winning_numbers) + 1}: "
            num = int(input(prompt))

            if not (1 <= num <= 60):
                print("Error: Number must be between 1 and 60.")
            elif num in winning_numbers:
                print("Error: Winning numbers must be unique.")
            else:
                winning_numbers.append(num)
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")
    return sorted(winning_numbers)

PLAYER_CARDS = {
    "Kim": [8, 10, 15, 50, 20, 60],
    "Maja": [40, 9, 15, 20, 23, 30],
    "Sarah": [35, 40, 10, 12, 15, 20],
    "Pia": [45, 47, 50, 52, 60, 31],
    "Bea": [40, 43, 15, 48, 47, 30],
    "Julia": [5, 42, 12, 45, 20, 30],
    "Donote": [33, 35, 42, 43, 60, 30],
    "Baste": [23, 56, 10, 60, 40, 12],

}

user_card_numbers = get_user_card()
PLAYER_CARDS["Your"] = user_card_numbers

WINNING_NUMBERS = get_winning_numbers_from_user()

WINNING_SET = set(WINNING_NUMBERS)
JACKPOT_WINNER = None

print("\n=============================================")
print("  Baste&Etsab 6/60 Draw Results")
print("=============================================")
print(f"Winning Numbers : {WINNING_NUMBERS}")
print("---------------------------------------------")

for player, card_numbers in PLAYER_CARDS.items():

    player_set = set(card_numbers)
    matched_numbers = WINNING_SET.intersection(player_set)
    match_count = len(matched_numbers)

    winnings = 0
    message = ""

    if match_count == 6:
        winnings = 1_000_000
        JACKPOT_WINNER = player
        # Don't break, continue to check all players

    card_str = ", ".join(map(str, card_numbers))

    if match_count == 6:
        continue  # Print jackpot separately
    elif match_count > 0:
        winnings = match_count * 1000
        matched_str = "{" + ", ".join(map(str, sorted(list(matched_numbers)))) + "}"
        message = f"has {match_count} matched numbers '{matched_str}'. You won {winnings} pesos!"
        print(f"{player} card [{card_str}] {message}")
    else:
        print(f"{player} card [{card_str}]. No match!")

if JACKPOT_WINNER:
    jackpot_card_str = ", ".join(map(str, PLAYER_CARDS[JACKPOT_WINNER]))
    print("\n---------------------------------------------")
    print(f"🎉 JACKPOT! {JACKPOT_WINNER} card [{jackpot_card_str}] has 6 matched numbers. You won 1 million pesos! 🎉")

print("=============================================")
import math


def is_palindrome(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    if not cleaned:
        return False
    return cleaned == cleaned[::-1]


def is_prime(number):
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    limit = math.isqrt(number)
    for divisor in range(3, limit + 1, 2):
        if number % divisor == 0:
            return False
    return True


def checker_menu():
    print("\n=== Palindrome and Prime Checker ===")
    print("1. Check Palindrome (Word, Phrase, or Number)")
    print("2. Check Prime Number")
    print("3. Exit")


def run_checker():
    while True:
        checker_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            user_text = input("Enter text or number to check palindrome: ").strip()
            if not user_text:
                print("Input cannot be empty.\n")
                continue

            if is_palindrome(user_text):
                print(f"'{user_text}' is a palindrome.\n")
            else:
                print(f"'{user_text}' is not a palindrome.\n")

        elif choice == "2":
            try:
                num = int(input("Enter an integer to check prime: "))
            except ValueError:
                print("Invalid input! Please enter a valid integer.\n")
                continue

            if is_prime(num):
                print(f"{num} is a prime number.\n")
            else:
                print(f"{num} is not a prime number.\n")

        elif choice == "3":
            print("Exiting checker. Keep up the daily practice!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.\n")


if __name__ == "__main__":
    run_checker()

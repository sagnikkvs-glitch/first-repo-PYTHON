
import time

print("🎆 HAPPY NEW YEAR 2027 🎆")
print("Welcome to the New Year Family Bot!")

name = input("\nWhat is your name? ")

print(f"\nNice to meet you, {name}!")
answer = input("Are you excited for New Year? (Yes/No): ").lower()

if answer == "yes":

    print("\nLet's celebrate! 🎉")

    while True:

        print("\nWhat would you like to do?")
        print("1. Talk about 2026")
        print("2. Make a New Year wish")
        print("3. Fun New Year fact")
        print("4. Countdown")
        print("5. Mini quiz")
        print("6. Surprise message")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            memory = input("\nWhat was your favourite memory of 2026? ")
            print(f"That's wonderful, {name}!! 😊")

        elif choice == "2":
            wish = input("\nWhat is your wish for 2027? ")
            print("May your wish come true! ✨")

        elif choice == "3":
            print("\n🌍 FUN NEW YEAR FACT:")
            print("Spain celebrates New Year with 12 grapes!")
            print("Japan rings temple bells on New Year's Eve!")
            print("Fireworks are a popular New Year tradition!")

        elif choice == "4":
            print("\nGet ready for the countdown!")

            for i in range(10, 0, -1):
                print(i)
                time.sleep(1)

            print(f"🎉 HAPPY NEW YEAR 2027, {name}!!")

        elif choice == "5":
            quiz = input("\nWhat do people say at midnight? ")

            if "happy new year" in quiz.lower():
                print("Correct! Amazing job! 🎉")
            else:
                print("Nice try! The answer is Happy New Year!")

        elif choice == "6":
            print("\n🎁 YOUR SURPRISE MESSAGE:")
            print("You are amazing!")
            print("May 2027 bring happiness!")
            print("Keep smiling and enjoy life!")
            print("Here's to beautiful family memories!")

        elif choice == "7":
            print("\nGoodbye,", name, "! 🎆")
            break

        else:
            print("Invalid choice! Please try again.")

    print("\n" + "=" * 35)
    print(f"Goodbye, {name}! 🎆")
    print("May 2027 bring you happiness,")
    print("success, good health and beautiful memories!")
    print("\n✨ HAPPY NEW YEAR 2027! ✨")
    print("=" * 35)

    print("\nChat ended. Thank you for celebrating!")

elif answer == "no":

    print(f"\nNo problem, {name}!")
    print("God bless you! 😊")
    print("Wishing you a wonderful 2027!")
    print("🎆 HAPPY NEW YEAR! 🎆")

else:
    print("\nPlease enter Yes or No.")

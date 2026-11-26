print("=== My calculator ===")
running = True
count = 0
has_last = False
answer = 0

while running:
    print()
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    print("6. Power")
    print("7. Remainder")
    
    choice = input("Choose an option (1-7): ")
    try:
        choice = int(choice)
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if choice == 5:
        print(f"You did {count} calculations. Goodbye!")
        running = False
    elif choice < 1 or choice > 7:
        print("That's not an option. Try 1 to 7.")
    else:
        use_last = "no"
        if has_last:
            use_last = input(f"Use last answer ({answer:.2f})? (yes/no): ")
            
        if use_last.lower() == "yes":
            num1 = answer
        else:
            num1 = float(input("First number: "))
            
        num2 = float(input("Second number: "))

        if choice == 1:
            answer = num1 + num2
            print(f"Answer: {answer:.2f}")
        elif choice == 2:
            answer = num1 - num2
            print(f"Answer: {answer:.2f}")
        elif choice == 3:
            answer = num1 * num2
            print(f"Answer: {answer:.2f}")
        elif choice == 4:
            if num2 == 0:
                print("You can't divide by zero!")
                continue  # Skip counting this as a successful calculation
            else:
                answer = num1 / num2
                print(f"Answer: {answer:.2f}")
        elif choice == 6:
            answer = num1 ** num2
            print(f"Answer: {answer:.2f}")
        elif choice == 7:
            answer = num1 % num2
            print(f"Answer: {answer:.2f}")
            
        count = count + 1
        has_last = True
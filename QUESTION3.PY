
def calculate_average(scores):
    return sum(scores) / len(scores)

def get_letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

def main():
    while True:
        try:
            count = int(input("How many test scores do you want to enter? "))
            if count > 0:
                break
            print("Please enter a positive number.")
        except ValueError:
            print("That's not a valid number. Try again.")

    scores = []
    for i in range(1, count + 1):
        while True:
            try:
                score = float(input(f"Enter score {i}: "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                print("Score must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    average = calculate_average(scores)
    letter = get_letter_grade(average)

    print("\n=== GRADE REPORT ===")
    print(f"Test Scores: {scores}")
    print(f"Average Score: {average:.2f}")
    print(f"Letter Grade: {letter}")

if __name__ == "__main__":
    main()SASSASASASADASDMNNMJH
def epley_1rm(weight, reps):
    if reps == 1:
        estimate = weight
    else:
        estimate = weight * (1 + reps / 30)
    return round(estimate / 2.5) * 2.5

def get_number(prompt, number_type):
    while True:
        try:
            value = number_type(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("That's not a valid number. Try again.")

weight = get_number("Weight lifted: ", float)
reps = get_number("Reps completed: ", int)

if reps > 10:
    print("Warning: estimates above 10 reps are less accurate.")

print(f"Estimated 1RM: {epley_1rm(weight, reps):.1f}")
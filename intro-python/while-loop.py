secret_number = 7
guess = int(input("Type the secret number:"))
guess_count = 0

while guess != secret_number:
    if guess >7:
        print("too high!")
        guess_count +=1
        guess = int(input("Type the secret number:"))
    elif guess <7:
        print("too low!")
        guess_count +=1
        guess = int(input("Type the secret number:"))
    else:
        guess_count +=1
        print(f"Your guess count is {guess_count}")
        print("Correct!")



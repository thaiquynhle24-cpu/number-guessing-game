from game import generate_secret, check_guess

secret = generate_secret()
print('Guess a number between 1 and 20')

while True:
    guess = int(input('Your guess: '))
    result = check_guess(guess, secret)
    print(result)
    if result == 'Correct':
        break

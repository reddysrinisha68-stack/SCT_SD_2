import random 
print ('Bot: Iam thinking of a number!')
SecretNumber =random.randint(1,10)
attempts=0
while True :
    Guess=int(input('Guess a number:'))
    attempts=1
    if Guess==SecretNumber:
        print(f'Congratulation!:You have guessed the number in {attempts}')
        break
    elif Guess < SecretNumber:
        print('Bot:Try for a higher number!')
    else:
        print('Bot:Try for a lower number')





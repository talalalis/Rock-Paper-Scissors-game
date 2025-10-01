import random
comp=' '
choice=input('Please choose Rock, Paper or Scissors: ')
choice=choice.lower()

num=random.randint(1,3)
if num==1:
    print('Comp Choice = Rock')
    if choice=='paper':
        print('Paper vs Rock! You Win')
    else:
        print('Rock vs', choice, '!, You Loose')
elif num==2:
     print('Comp Choice = Scissors')
     if choice=='rock':
         print('Rock vs Scissors! You Win')
     else:
         print('Scissors vs', choice, '!, You Loose')
else:
     print('Comp Choice = Paper')
     if choice=='scissors':
         print('Scissors vs Paper! You Win')
     else:
         print('Paper vs', choice, '!, You Loose')
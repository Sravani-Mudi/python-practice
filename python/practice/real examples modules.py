#snake and ladder
import random
count=0
rolls=0
while True:
    input("click enter to throw the dice:")
    dice = random.randint(1,6)
    if count+dice <=100:
        count+=dice
    print(f'your dice value is{dice}')
    print(f'you are at{count}position')
    rolls+=1
    if count==100:
        print(f'you win at{rolls}rolls!')
        break    

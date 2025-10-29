import random,math,time

def stop(n):
    T = time.time()
    Ts=str(T)
    Tp=Ts.partition('.')
    while 0<2:
        t = time.time()
        ts=str(t)
        tp=ts.partition('.')
        if int(tp[0])==((int(Tp[0]))+n):
            print(n,'sec')
            break
            
def checke(op):
    if a == op:
        print('You win...... :>')
    else:
        print('You lose...... :[')
        print('The exact answer is......',num)
        
def chanceleft():
    if chance!=5:
        if (5-chance)>1:
            print((5-chance),'Chances Left!!!')
        else:
            print('Only',(5-chance),'Chance Left!!!.....')
        print('Retry ---> ')
def evenodd(n):
    if n%2 == 0:
        print('Hint--- The number is even....')
    elif n%2 != 0:
        print('Hint--- The number is odd....')

print('''

Here is a 'GUESS THE NUMBER'........ :)''')

o = 0
while o<2:
    choice = int(input('''
Select the level of game......
1. Peaceful
2. Easy
3. Normal
4. Hard
-->>>'''))
    if choice == 1:
        print('''Okay.....You choose Peaceful Mode.....  So.......You have to guess a number between 10000 to 99999''')
        rnum = random.randint(10000,99999)
        num = random.randint(10000,99999)
        evenodd(num)
        stnum = str(num)
        l = []
        for i in range(len(stnum)):
            l.append(str(stnum[i]))
        random.shuffle(l)
        print('The digits include in the number is....',l[0],l[1],l[2],l[3],l[4])
        print(f'The difference of the number with {rnum} is ..... {num-rnum}')
        l1 = [num]
        i=0
        while i<3:
            if random.shuffle(l) not in l1:
                a = l[0]+l[1]+l[2]+l[3]+l[4]
                l1.append(a)
                i+=1
        print(f'''
Options--->
a){l1[0]}        b){l1[1]}        c){l1[2]}        d){l1[3]}''')

        a = input('''
Choose an option.....
>>>''')

        i = l1.index(num)
        if i == 0:
            checke('a')
        elif i == 1:
            checke('b')
        elif i == 2:
            checke('c')
        elif i == 3:
            checke('d')
    elif choice == 2:
        print('''Okay.....You choose Easy Mode.....  So.......You have to guess a number between 5 to 20''')
        num = random.randint(5,20)
        ce = random.randint(1,3)

        evenodd(num)
        if ce == 1:
            print('The square of the number is....',num**2)
        elif ce == 2:
            print('The cube of the number is....',num**3)
        elif ce == 3:
            print('The square root of the number is....',num**(1/2))

        l=[num]
        i=0
        while i<3:
            dnum = random.randint(5,20)
            if dnum not in l:
                l.append(dnum)
                i+=1
        random.shuffle(l)

        print(f'''
Options--->
a){l[0]}        b){l[1]}        c){l[2]}        d){l[3]}''')
        a = input('''
Choose an option.....
>>>''')

        i = l.index(num)
        if i == 0:
            checke('a')
        elif i == 1:
            checke('b')
        elif i == 2:
            checke('c')
        elif i == 3:
            checke('d')     
    elif choice == 3:
        print('''

Okay.....You choose Normal Mode.....
So.......You have to guess a number between 10 to 50''')

        no = random.randrange(10,51)
        if no%6 == 0:
            print('Hint--- The number was a multiple of 6')                                                  
        elif no%5 == 0:                                         
            print('Hint--- The number was a multiple of 5')
        elif no%4 == 0:
            print('Hint--- The number was a multiple of 4')
        elif no%3 == 0:
            print('Hint--- The number was a multiple of 3')
        else:
            print('Hint--- The number was not a multiple of 3,4,5,7.....seems to be a prime number...')
        chance = 0
        evenodd(no)

        while chance<5:
            a = int(input('''
Enter a number = '''))
            chance+=1
            if a>=10 and a<=50:
                if a == no:
                    print('CONGRATS!!!!......You Win....:>')
                    break
                else:
                    print('You choose a different number....')
                    chanceleft()
            else:
                print('I said that the number is between 10 to 50....')
                chanceleft()
        else:
            print(' ')
            print('You lose...:(')
            print('The number was...',no)
     
    elif choice == 4:
        print('Okay.....You choose Hard Mode.....So.......You have to guess a number between 0 to 360')
        num = random.randint(0,360)
        rnum = math.radians(num)
        ce = random.randint(1,3)
        if ce == 1:
            print('The sine function of the number is....',math.sin(rnum))
        elif ce == 2:
            print('The cosine function of the number is....',math.cos(rnum))
        elif ce == 3:
            print('The tangent function of the number is....',math.tan(rnum))

        l=[num]
        i=0
        while i<3:
            dnum = random.randint(0,360)
            if dnum not in l:
                l.append(dnum)
                i+=1
        random.shuffle(l)

        print(f'''
Options--->
a){l[0]}        b){l[1]}        c){l[2]}        d){l[3]}''')
        a = input('''
Choose an option.....
>>>''')

        i = l.index(num)
        if i == 0:
            checke('a')
        elif i == 1:
            checke('b')
        elif i == 2:
            checke('c')
        elif i == 3:
            checke('d')
    elif choice == 4:
        print('Okay.....You choose Insane Mode.....')
    a= input('Do you want to play game again if yes type y or if no type n  ')
    if a== 'n':
        print('Thanks for playing ')
        break        
    
    print('''

Okay.....
Let's play this again...... ;)
This time......
''')

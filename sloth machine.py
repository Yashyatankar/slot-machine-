import random

def spinning():                            # Handles spinning logic
    spin = ['🍒','💰',' 🔔',' 💎',' 🍋']

    return [random.choice(spin) for _ in range(3)]

def print_row(row):                        # Handles printing logic
    
    print(" | ".join(row))

def get_payout(bet,row):        # Handles payout logic like how much a player will earn when he won a perticular pairs
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == ' 💰':
            return bet * 5
        elif row[0] == ' 🔔':
            return bet * 10
        elif row[0] == ' 💎':
            return bet * 20
        elif row[0] ==' 🍋':
            return bet * 40
    return 0

def deposit(balance):                       # Handles deposit logic 

    while True:
        deposit = input('Enter the amount to Deposit: ').strip()

        if not deposit.isdigit():
            print('Invalid input! Please enter a number.')
            continue

        deposit = int(deposit)

        if deposit > 0:
            balance += deposit
            print(f'new balance : {balance}')

            return balance
            
        else:
            print('Invalid amount')
        
   

def main():

    is_running = True
    balance = 0

    print('Welcome to Slot machine')
    balance = deposit(balance)

    print(balance)

    while is_running:
        
        bet = input('Enter the betting amout: ')

       

        if not bet.isdigit():
            print('Its not valid number')
            continue
        
        bet = int(bet)

        if bet > balance:
            print('insufficient fund')
            continue

        elif bet <= 0:

            print('invalid number')
            continue


        balance -= bet
        row = spinning()
        print_row(row)
        payout = get_payout(bet, row)

        if payout > 0:
            print(f'you have {payout}')

        else:
            print('u have lost')

        balance += payout
        print('new balance is',balance)

        play_again = input('do u want to play again y/n: ').lower()
        if play_again != 'y':
            break

if __name__ =='__main__':
    main()
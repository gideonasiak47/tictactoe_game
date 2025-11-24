import time
import random
import sys
def ticTacToe():
    intro_message = True
    
    def show_game(positions, move=" ", who="user"):
        if move == "1":
            if who =="computer":
                positions[0]="🤖"
            else:
                positions[0]="✅"
        elif move == "2":
            if who =="computer":
                positions[1]="🤖"
            else:
                positions[1]="✅"
        elif move == "3":
            if who =="computer":
                positions[2]="🤖"
            else:
                positions[2]="✅"
        elif move == "4":
            if who =="computer":
                positions[3]="🤖"
            else:
                positions[3]="✅"
        elif move == "5":
            if who =="computer":
                positions[4]="🤖"
            else:
                positions[4]="✅"
        elif move == "6":
            if who =="computer":
                positions[5]="🤖"
            else:
                positions[5]="✅"
        elif move == "7":
            if who =="computer":
                positions[6]="🤖"
            else:
                positions[6]="✅"
        elif move == "8":
            if who =="computer":
                positions[7]="🤖"
            else:
                positions[7]="✅"
        elif move == "9":
            if who =="computer":
                positions[8]="🤖"
            else:
                positions[8]="✅"
        return f"              \n__{positions[0]}____|____{positions[1]}____|____{positions[2]}____\n                      \n___{positions[3]}___|____{positions[4]}____|___{positions[5]}_____\n       |         |\n   {positions[6]}        {positions[7]}        {positions[8]}"
    
    def win(positions, who):
        if who == "robot":
            if positions[0]==positions[1]==positions[2]=="🤖":
                return True
            elif positions[3]==positions[4]==positions[5]=="🤖":
                return True
            elif positions[6]==positions[7]==positions[8]=="🤖":
                return True
            elif positions[0]==positions[3]==positions[6]=="🤖":
                return True
            elif positions[1]==positions[4]==positions[7]=="🤖":
                return True
            elif positions[2]==positions[5]==positions[8]=="🤖":
                return True
            elif positions[0]==positions[4]==positions[8]=="🤖":
                return True
            elif positions[2]==positions[4]==positions[6]=="🤖":
                return True
        elif who == "player":
            if positions[0]==positions[1]==positions[2]=="✅":
                return True
            elif positions[3]==positions[4]==positions[5]=="✅":
                return True
            elif positions[6]==positions[7]==positions[8]=="✅":
                return True
            elif positions[0]==positions[3]==positions[6]=="✅":
                return True
            elif positions[1]==positions[4]==positions[7]=="✅":
                return True
            elif positions[2]==positions[5]==positions[8]=="✅":
                return True
            elif positions[0]==positions[4]==positions[8]=="✅":
                return True
            elif positions[2]==positions[4]==positions[6]=="✅":
                return True
    
    def available_moves_func(occupied_positions):
        all_positions = {'1', '2', '3', '4', '5', '6', '7', '8', '9'}
        occupied_positions = set(occupied_positions)
        available_moves_set = all_positions.difference(occupied_positions)
        available_moves_str = ""
        for i in available_moves_set:
            available_moves_str += i
        return available_moves_str
    
    def play_again():
        while True:
            play_again_query = input("Will you like to play again?(y-Yes/n-No): ")
            if play_again_query.lower() == "y":
                main_game()
            elif play_again_query.lower() == "n":
                sys.exit("\nThanks for playing\nBye! 👋👋")
            else:
                print("\nSorry i did'nt get that, please come again(you can only enter a 'y' or 'n')")
                continue
    
    def main_game():
        nonlocal intro_message
        a,b,c,d,e,f,g,h,i=range(1,10)
        positions = [a,b,c,d,e,f,g,h,i]
        occupied_positions = []
        
        while True:
            # only displays on the first game
            if intro_message:
                print("***Welcome to The Tic Tac Toe game***\n")
                
            intro_message=False
            tictacTemplate = show_game(positions)
            print(f"\nChose a move by entering the number that corresponds to that position\n{tictacTemplate}")
            
            # ensures the user makes a valid move
            while True:
                user_move = input("Enter your move(a number between 1 and 9): ")
                if (user_move in list(available_moves_func(occupied_positions))):
                    break
                elif (user_move in occupied_positions):
                    print("\nThat position is occupied, please chose another position.")
                    continue
                else:
                    print("\nYour move is not valid(must be a number between 1 and 9)")
                    continue
            
            occupied_positions.append(user_move)
            
            # show the users move
            print(show_game(positions, user_move))
            
            # computer's random valid move
            try:
                computer_move = random.choice(available_moves_func(occupied_positions))
                occupied_positions.append(computer_move)
            except IndexError:
                print("The game is a tie my friend, it was fun playing with you.")
                play_again()
                
            
            # show the computers move
            print("\nComputer is making a move...\n")
            time.sleep(int(random.choice("312456")))
            print(show_game(positions, computer_move, "computer"))
            
            # show the list of occupied positions
            print(f"\n{occupied_positions}\n")
            
            # check to see if anyone has won or not
            if win(positions, "player"):
                print("\nDamn you smart humans, you won 🎉🎉")
                play_again()
            elif win(positions, "robot"):
                print("\nSorry, seems you lost. Better luck next time 🤖😁")
                play_again()
        
    
    return main_game

if __name__ == '__main__':
    play=ticTacToe()
    play()


















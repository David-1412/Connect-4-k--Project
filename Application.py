import copy  # import a copy library that makes a copy of the board, used later
import random  # import the random library that can be used to generate random numbers, used for the bots


def validate_input(prompt, valid_inputs):
    '''
    :param prompt: prompt the user for an input
    :param valid_inputs: a list of numbers that the user should input
    :return: the input from the user
    '''
    while True:
        option = input(prompt)  # define player's options to enter
        if option in valid_inputs:
            break
        else:
            print("Invalid input, please try again.")
    return option


def create_board(cols, rows):
    '''
    :param cols: the columns of the board the user wants to create
    :param rows: the rows of the board the user wants to create
    :return: a 2d list containing 0s, repersenting the board
    '''
    return [[0 for j in range(cols)] for i in range(rows)]


def change_board(board):
    '''
    :param board: the board
    :return: a new board that changes the 0s in the old board to " ", 1s into "X", 2s into "O"
    '''
    new_board = copy.deepcopy(board)
    for row in range(rows):
        for col in range(cols):
            if new_board[row][col] == 0:
                new_board[row][col] = " "
            elif new_board[row][col] == 1:
                new_board[row][col] = "X"
            else:
                new_board[row][col] = "O"
    return new_board


def print_board(board):
    '''
    :param board: the board
    :return: prints the board into a nice formate for the user to see
    '''
    print("=" * (cols - 7) + "========== Connect4 =========" + "=" * (cols - 7))
    print("Player 1: X       Player 2: O\n")
    for i in range(1, cols + 1):
        print(" ", i, end=" ")
    print("")

    for row in board:
        print(" " + "--- " * (cols))
        print("| " + " | ".join(str(cell) for cell in row) + " |")
    print(" " + "--- " * (cols))
    print("=" * (cols - 7) + "=============================" + "=" * (cols - 7))


def drop_piece(board, player, column):
    '''
    :param board: The board
    :param player: player 1 or 2
    :param column: the column to drop the pieces into
    :return: changes the board according to the player and column they put the pieces into, returns false if no space
    '''
    for row in range(rows - 1, -1,
                     -1):  # rows -1 because the index starts a 0, -1 is to reverse the order so it checks the last column first
        if board[row][column - 1] == 0:  # if the bottom column is empty
            board[row][column - 1] = player  # make that position the player piece
            return True
    return False


def execute_player_turn(player, board):
    '''
    :param player: player 1 or 2
    :param board: the board
    :return: the column to drop the pieces into
    '''

    valid_list = [str(i) for i in range(1, cols + 1)]  # the inputs user must have to make the input valid
    while True:  # keep asking for user input until they give something valid
        column = validate_input(f"Player {player}, please enter the column you would like to drop your piece into: ",
                                valid_list)
        if drop_piece(board, player, int(column)):
            return int(column)  # return the column
        else:
            print("That column is full, please try again.")


def end_of_game(board, player):
    '''
    :param board: the board
    :param player: player 1 or 2
    :return: return 1 if k-pieces from player 1 are connected, 2 if k-pieces from player 2 are connected,
     0 if the game is not over, 3 if the game is over and it's a draw.
    '''
    '''
    c is for columns, r is for rows, i is the counter for connect k
    '''

    # check horizontal locations for win
    for c in range(cols - k + 1):  # - k so that it does not check a range outside the board
        for r in range(rows):
            if board[r][c] == player:
                for i in range(1, k):
                    if board[r][
                        c + i] != player:  # if the next k pieces horizontally are the same as the first, return the player number
                        break
                else:
                    return player

    # check vertical locations for win
    for c in range(cols):
        for r in range(rows - k + 1):
            if board[r][c] == player:
                for i in range(1, k):
                    if board[r + i][
                        c] != player:  # if the next k pieces vertically are the same as the first, return the player number
                        break
                else:
                    return player

    # check diagonal from bottom left to top right
    for c in range(cols - k + 1):
        for r in range(rows - k + 1):
            if board[r][c] == player:
                for i in range(1, k):
                    if board[r + i][
                        c + i] != player:  # board[r + i][c + i] checks the piece above and to the right of the orginal piece
                        break
                else:
                    return player

    # check diagonal from top left to bottom right
    for c in range(cols - k + 1):
        for r in range(k - 1, rows):
            if board[r][c] == player:
                for i in range(1, k):
                    if board[r - i][
                        c + i] != player:  # board[r - i][c + i] checks the piece below and to the right of the orginal piece
                        break
                else:
                    return player

    for i in range(rows):
        for j in range(cols):
            if board[i][j] == 0:  # if above did not return player, and 0 is still in board, return 0. (game not over)
                return 0
    return 3  # if above did not return player, and 0 is not in board, return 3. (game over and it's a draw)


def local_2_player_game():
    '''
    :return: starts the game of 2 local players
    '''
    board = create_board(cols, rows)  # creates the board
    print_board(change_board(board))  # prints the board
    turn = 0  # let turn be 0 at the start, and plus 1 after every turn, if the turn is even, first player moves, if its odd, the second player move
    player = 1

    while end_of_game(board, player) == 0:
        if turn % 2 == 0:
            column = execute_player_turn(1, board)
            print_board(change_board(board))
            turn += 1
        else:
            column = execute_player_turn(2, board)
            print_board(change_board(board))
            turn += 1
        if end_of_game(board, player) == player:
            print(f"Congratulation, player {player} won!")
            break
        elif end_of_game(board, player) == 3:
            print("It is a draw.")
            break


def game_against_cpu(num):
    '''
    :param num: the num (1, 2 or 3) decides the cpu's difficulty the player play against
    :return: the game with the cpu with the corrosponding difficulty
    '''
    board = create_board(cols, rows)
    print_board(change_board(board))
    turn = 0  # make the turn start from 0
    player = 1

    while end_of_game(board, player) == 0:

        if turn % 2 == 0:  # if the turn count is even, player one moves
            player = 1
            column = execute_player_turn(player, board)
            clear_screen()
            print_board(change_board(board))
            turn += 1
        else:  # if the turn is odd, player 2 moves
            player = 2

            if int(num) == 1:
                column = cpu_player_easy(player, board)
                clear_screen()
                print_board(change_board(board))
                turn += 1
            elif int(num) == 2:
                column = cpu_player_medium(player, board)
                clear_screen()
                print_board(change_board(board))
                turn += 1
            elif int(num) == 3:
                column = cpu_player_hard(player, board)
                clear_screen()
                print_board(change_board(board))
                turn += 1

        if end_of_game(board, player) == player:  # if the game ended with a player winning
            print(f"Congratulation, player {player} won!")
            break
        elif end_of_game(board, player) == 3:
            print("It is a draw.")
            break


def cpu_player_easy(player, board):
    '''
    The easy cpu picks a random column to drop the piece in
    '''
    current_number = random.randint(1, cols)
    while drop_piece(board, 2, current_number) == False:  # keeps picking a random move until it can drop in board
        current_number = random.randint(1, cols)
    return current_number


def cpu_player_medium(player, board):
    '''
    The medium cpu makes a copy of the board, checks if connect-k returns True by dropping pieces in each columns.
    If it does, drop the piece on that column
    '''
    for playerIdx in [2, 1]:  # check player 2, then player 1
        for columnIdx in range(cols):
            test_board = copy.deepcopy(board)  # make a copy of the board
            success = drop_piece(test_board, playerIdx, columnIdx)  # drop a piece in each column of the copied board
            if (success):
                winner = end_of_game(test_board, playerIdx)  # if end_game returns a player
                if (winner == playerIdx):
                    drop_piece(board, player, columnIdx)  # play that move
                    return columnIdx
    '''
    If the above does not happen, play a random move
    '''
    while True:
        column = random.randint(1, cols)
        if drop_piece(board, player, int(column)) == True:
            print("random")
            return int(column)


def create_board(cols, rows):
    '''
    :param cols: the columns of the board the user wants to create
    :param rows: the rows of the board the user wants to create
    :return: a 2d list containing 0s, repersenting the board
    '''
    return [[0 for j in range(cols)] for i in
            range(rows)]  # create a 2d list give given size of rows and columsn with 0s in them


def cpu_player_hard(player, board):
    '''
    This step is the same as cpu_player_medium
    '''
    for playerIdx in [2, 1]:
        for columnIdx in range(cols):
            test_board = copy.deepcopy(board)
            success = drop_piece(test_board, playerIdx, columnIdx)
            if (success):
                winner = end_of_game(test_board, playerIdx)
                if (winner == playerIdx):
                    drop_piece(board, player, columnIdx)
                    return columnIdx
    '''
    This step first picks a random middle column (col 2-6),
    then, it checks if this move will result in the opponent winning in the next move.
    If it does, play another random middle column move.
    '''
    middle_set = set()  # to get 5 unique numbers in the middle columns with a set
    while len(middle_set) < 5:
        drop = True  # let drop be True
        column = random.randint(2, 6)  # pick a random number in the middle list
        middle_set.add(column)  # add it into the set
        test_board = copy.deepcopy(board)
        success = drop_piece(test_board, player, column)
        if (success):  # if the drop is successful
            for columnIdx in range(cols):
                test_board_2 = copy.deepcopy(test_board)  # make a copy of the board which the piece has been dropped
                success = drop_piece(test_board_2, 1, columnIdx)
                if (success):
                    winner = end_of_game(test_board_2, 1)  # check if it will result in the opponenet willing
                    if (winner == 1):  # if it does, drop = False
                        drop = False
            if drop == True:  # after the for loop, if drop is still True, drop the piece
                drop_piece(board, player, column)
                return column

    '''
    if everything above did not happen, play a random move
    '''
    while True:
        column = random.randint(1, cols)
        if drop_piece(board, player, int(column)) == True:
            return int(column)


def clear_screen():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def print_rules():
    print("================= Rules =================")
    print("Connect 4 is a two-player game where the")
    print("objective is to get four of your pieces")
    print("in a row either horizontally, vertically")
    print("or diagonally. The game is played on a")
    print("6x7 grid. The first player to get four")
    print("pieces in a row wins the game. If the")
    print("grid is filled and no player has won,")
    print("the game is a draw.")
    print("=========================================")


def main():
    '''
    start the game, and picks the game mode according to the user input
    '''
    board = create_board(cols, rows)

    choice = 1
    while choice == 1 or choice == 2 or choice == 3:
        clear_screen()
        print("=============== Main Menu ===============")
        print("Welcome to Connect 4!")
        print("1. View Rules")
        print("2. Play a local 2 player game")
        print("3. Play a game against the computer")
        print("4. Exit")
        print("=========================================")
        choice = int(input())  # get the user input to pick the options
        if choice == 1:
            clear_screen()
            print_rules()
            null = input()
        elif choice == 2:
            clear_screen()
            local_2_player_game()
            null = input()

        elif choice == 3:
            clear_screen()
            print("============ CPU difficuties ============")
            print("Choose")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")
            print("4. Go Back to Menu")
            print("=========================================")
            diff = int(input())  # get the user input to pick the option
            if diff == 1:
                clear_screen()
                game_against_cpu(1)
                null = input("restart game")
            elif diff == 2:
                clear_screen()
                game_against_cpu(2)
                null = input("restart game")
            elif diff == 3:
                clear_screen()
                game_against_cpu(3)
                null = input("restart game")


rows = int(
    input("input the number of rows for the board: "))  # get user input for number of rows for the size of the board
cols = int(input(
    "input the number of columns for the board: "))  # get user input for number of columns for the size of the board
k = int(input(
    "Enter the number of pieces needed to be connected to win: "))  # get user input for number of pieces needed to be connected to win

main()  # start the game








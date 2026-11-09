def game_status(board):

    # Check rows and columns.
    for i in range(3):

        if board[i][0] == board[i][1] == board[i][2]:
            if board[i][0] in ("X", "O"):
                return board[i][0] + " wins"

        if board[0][i] == board[1][i] == board[2][i]:
            if board[0][i] in ("X", "O"):
                return board[0][i] + " wins"

    # Check the main diagonal.
    if board[0][0] == board[1][1] == board[2][2]:
        if board[0][0] in ("X", "O"):
            return board[0][0] + " wins"

    # Check the opposite diagonal.
    if board[0][2] == board[1][1] == board[2][0]:
        if board[0][2] in ("X", "O"):
            return board[0][2] + " wins"

    # Check whether empty squares remain.
    for row in board:
        for cell in row:
            if cell == " ":
                return "In progress"

    return "Draw"


# Bonus: Validate the board.

def game_status_validated(board):

    x_count = 0
    o_count = 0

    for row in board:
        for cell in row:
            if cell == "X":
                x_count += 1
            elif cell == "O":
                o_count += 1
            elif cell != " ":
                return "Invalid"

    if abs(x_count - o_count) > 1:
        return "Invalid"

    x_wins = False
    o_wins = False

    lines = []

    for i in range(3):
        lines.append(board[i])
        lines.append([
            board[0][i],
            board[1][i],
            board[2][i]
        ])

    lines.append([
        board[0][0],
        board[1][1],
        board[2][2]
    ])

    lines.append([
        board[0][2],
        board[1][1],
        board[2][0]
    ])

    for line in lines:
        if line == ["X", "X", "X"]:
            x_wins = True

        if line == ["O", "O", "O"]:
            o_wins = True

    if x_wins and o_wins:
        return "Invalid"

    if x_wins:
        if x_count != o_count + 1:
            return "Invalid"
        return "X wins"

    if o_wins:
        if x_count != o_count:
            return "Invalid"
        return "O wins"

    if x_count == o_count or x_count == o_count + 1:
        for row in board:
            for cell in row:
                if cell == " ":
                    return "In progress"
        return "Draw"

    return "Invalid"
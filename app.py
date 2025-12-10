from flask import Flask, jsonify, request, send_from_directory
from pathlib import Path

app = Flask(__name__, static_folder='static')

board = [' '] * 9
HUMAN = 'X'
AI = 'O'


def index_to_2d(idx):
    return idx // 3, idx % 3


def coords_to_index(row, col):
    return row * 3 + col


def board_1d_to_2d(b):
    board_2d = []
    for i in range(3):
        row = []
        for j in range(3):
            cell = b[coords_to_index(i, j)]
            if cell == ' ':
                row.append('_')
            elif cell == 'O':
                row.append('x')
            elif cell == 'X':
                row.append('o')
            else:
                row.append('_')
        board_2d.append(row)
    return board_2d


player, opponent = 'x', 'o'


def isMovesLeft(board_2d):
    for i in range(3):
        for j in range(3):
            if board_2d[i][j] == '_':
                return True
    return False


def evaluate(b):

    for row in range(3):
        if (b[row][0] == b[row][1] and b[row][1] == b[row][2]):
            if (b[row][0] == player):
                return 10
            elif (b[row][0] == opponent):
                return -10

    for col in range(3):
        if (b[0][col] == b[1][col] and b[1][col] == b[2][col]):
            if (b[0][col] == player):
                return 10
            elif (b[0][col] == opponent):
                return -10

    if (b[0][0] == b[1][1] and b[1][1] == b[2][2]):
        if (b[0][0] == player):
            return 10
        elif (b[0][0] == opponent):
            return -10

    if (b[0][2] == b[1][1] and b[1][1] == b[2][0]):
        if (b[0][2] == player):
            return 10
        elif (b[0][2] == opponent):
            return -10

    return 0


def minimax(board_2d, depth, isMax):
    score = evaluate(board_2d)

    if (score == 10):
        return score

    if (score == -10):
        return score

    if (isMovesLeft(board_2d) == False):
        return 0

    if (isMax):
        best = -1000

        for i in range(3):
            for j in range(3):
                if (board_2d[i][j] == '_'):
                    board_2d[i][j] = player

                    best = max(best, minimax(board_2d, depth + 1, not isMax))

                    board_2d[i][j] = '_'
        return best

    else:
        best = 1000

        for i in range(3):
            for j in range(3):
                if (board_2d[i][j] == '_'):
                    board_2d[i][j] = opponent

                    best = min(best, minimax(board_2d, depth + 1, not isMax))

                    board_2d[i][j] = '_'
        return best


def findBestMove(board_2d):
    bestVal = -1000
    bestMove = (-1, -1)

    for i in range(3):
        for j in range(3):
            if (board_2d[i][j] == '_'):
                board_2d[i][j] = player

                moveVal = minimax(board_2d, 0, False)

                board_2d[i][j] = '_'

                if (moveVal > bestVal):
                    bestMove = (i, j)
                    bestVal = moveVal

    return bestMove


def get_ai_move():
    """Wrapper to use the minimax algorithm from the document"""
    board_2d = board_1d_to_2d(board)

    row, col = findBestMove(board_2d)

    if row == -1 or col == -1:
        return None
    return coords_to_index(row, col)


def is_winner(b, player_symbol):
    """Check if player has won using the evaluate function"""
    board_2d = board_1d_to_2d(b)
    score = evaluate(board_2d)

    if player_symbol == AI:
        return score == 10
    elif player_symbol == HUMAN:
        return score == -10
    return False


def is_full(b):
    return all(cell != ' ' for cell in b)


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)


@app.route('/state', methods=['GET'])
def state():
    return jsonify({'board': board})


@app.route('/move', methods=['POST'])
def move():
    data = request.get_json(force=True)
    if 'position' not in data:
        return jsonify({'success': False, 'message': 'Missing position'}), 400
    pos = int(data['position'])
    if pos < 0 or pos > 8:
        return jsonify({'success': False, 'message': 'Invalid position'}), 400
    if board[pos] != ' ':
        return jsonify({'success': False, 'message': 'Cell already taken'}), 400

    board[pos] = HUMAN
    if is_winner(board, HUMAN):
        return jsonify({'success': True, 'board': board, 'winner': HUMAN, 'message': 'You win!'})

    if is_full(board):
        return jsonify({'success': True, 'board': board, 'winner': 'draw', 'message': 'Draw!'})

    ai_pos = get_ai_move()
    if ai_pos is not None:
        board[ai_pos] = AI

    if is_winner(board, AI):
        return jsonify({'success': True, 'board': board, 'winner': AI, 'message': 'AI wins!'})

    if is_full(board):
        return jsonify({'success': True, 'board': board, 'winner': 'draw', 'message': 'Draw!'})

    return jsonify({'success': True, 'board': board, 'winner': None, 'message': 'Move accepted'})


@app.route('/reset', methods=['POST'])
def reset():
    global board
    board = [' '] * 9
    return jsonify({'success': True, 'board': board, 'message': 'Board reset'})


if __name__ == '__main__':
    app.run(debug=True)

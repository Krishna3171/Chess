# Chess engine constants

# Board dimensions
BOARD_SIZE = 8
SQUARE_SIZE = 80
WINDOW_WIDTH = BOARD_SIZE * SQUARE_SIZE
WINDOW_HEIGHT = BOARD_SIZE * SQUARE_SIZE

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)
HIGHLIGHT = (250, 214, 110)

# Piece indices (for bitboards)
WHITE_PAWN = 0
WHITE_KNIGHT = 1
WHITE_BISHOP = 2
WHITE_ROOK = 3
WHITE_QUEEN = 4
WHITE_KING = 5
BLACK_PAWN = 6
BLACK_KNIGHT = 7
BLACK_BISHOP = 8
BLACK_ROOK = 9
BLACK_QUEEN = 10
BLACK_KING = 11

# Piece symbols for display
PIECE_SYMBOLS = {
    WHITE_PAWN: '♙',
    WHITE_KNIGHT: '♘',
    WHITE_BISHOP: '♗',
    WHITE_ROOK: '♖',
    WHITE_QUEEN: '♕',
    WHITE_KING: '♔',
    BLACK_PAWN: '♟',
    BLACK_KNIGHT: '♞',
    BLACK_BISHOP: '♝',
    BLACK_ROOK: '♜',
    BLACK_QUEEN: '♛',
    BLACK_KING: '♚',
}

# FEN starting position
STARTING_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

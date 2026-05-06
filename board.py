"""
Bitboard-based chess board representation
"""
from constants import *


class Board:
    """
    Chess board represented using bitboards (64-bit integers).
    Each piece type has its own 64-bit bitboard representing which squares it occupies.
    """

    def __init__(self):
        """Initialize the board with the standard starting position"""
        self.bitboards = [0] * 12  # 12 piece types
        self.load_fen(STARTING_FEN)

    def load_fen(self, fen):
        """Load a position from FEN notation"""
        self.bitboards = [0] * 12
        fen_board = fen.split()[0]
        
        square = 56  # Start from a8 (top-left in standard orientation)
        for char in fen_board:
            if char == '/':
                square -= 16  # Move to next rank (8 squares back, then 8 more for rank)
            elif char.isdigit():
                square += int(char)
            elif char.isalpha():
                piece_index = self._char_to_piece(char)
                self.bitboards[piece_index] |= (1 << square)
                square += 1

    def _char_to_piece(self, char):
        """Convert FEN character to piece index"""
        piece_map = {
            'P': WHITE_PAWN, 'N': WHITE_KNIGHT, 'B': WHITE_BISHOP,
            'R': WHITE_ROOK, 'Q': WHITE_QUEEN, 'K': WHITE_KING,
            'p': BLACK_PAWN, 'n': BLACK_KNIGHT, 'b': BLACK_BISHOP,
            'r': BLACK_ROOK, 'q': BLACK_QUEEN, 'k': BLACK_KING,
        }
        return piece_map[char]

    def get_piece_at_square(self, square):
        """
        Get the piece at a specific square (0-63).
        Returns the piece index or None if square is empty.
        """
        for piece_index in range(12):
            if self.bitboards[piece_index] & (1 << square):
                return piece_index
        return None

    def get_all_pieces_as_list(self):
        """
        Get a list of all pieces on the board.
        Returns: list of tuples (square, piece_index)
        """
        pieces = []
        for piece_index in range(12):
            bitboard = self.bitboards[piece_index]
            square = 0
            while bitboard:
                if bitboard & 1:
                    pieces.append((square, piece_index))
                bitboard >>= 1
                square += 1
        return pieces

    def get_piece_bitboard(self, piece_index):
        """Get the bitboard for a specific piece type"""
        return self.bitboards[piece_index]

    def set_piece(self, square, piece_index):
        """Place a piece on a square"""
        self.bitboards[piece_index] |= (1 << square)

    def remove_piece(self, square, piece_index):
        """Remove a piece from a square"""
        self.bitboards[piece_index] &= ~(1 << square)

    def move_piece(self, from_square, to_square, piece_index):
        """Move a piece from one square to another"""
        self.remove_piece(from_square, piece_index)
        self.set_piece(to_square, piece_index)

    def clear_board(self):
        """Clear all pieces from the board"""
        self.bitboards = [0] * 12

    def reset(self):
        """Reset the board to starting position"""
        self.load_fen(STARTING_FEN)

    def square_to_coords(self, square):
        """Convert square number (0-63) to (row, col) coordinates"""
        row = 7 - (square // 8)
        col = square % 8
        return (row, col)

    def coords_to_square(self, row, col):
        """Convert (row, col) coordinates to square number (0-63)"""
        return (7 - row) * 8 + col

    def display_bitboards(self):
        """Display all bitboards for debugging"""
        piece_names = [
            'WP', 'WN', 'WB', 'WR', 'WQ', 'WK',
            'BP', 'BN', 'BB', 'BR', 'BQ', 'BK'
        ]
        for i, (name, bitboard) in enumerate(zip(piece_names, self.bitboards)):
            if bitboard:
                print(f"\n{name}:")
                self._print_bitboard(bitboard)

    def _print_bitboard(self, bitboard):
        """Print a single bitboard in visual format"""
        for rank in range(8):
            rank_str = ""
            for file in range(8):
                square = rank * 8 + file
                if bitboard & (1 << square):
                    rank_str += "1 "
                else:
                    rank_str += ". "
            print(rank_str)

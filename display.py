"""
Pygame-based chess board visualization
"""
import pygame
import os
from constants import *
from board import Board


class ChessBoardDisplay:
    """Handles rendering the chess board with pygame"""

    def __init__(self):
        """Initialize pygame and the display"""
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Chess Engine - Phase 1")
        self.clock = pygame.time.Clock()
        self.running = True
        self.selected_square = None
        self.valid_moves = []
        
        # Load piece images
        self.piece_images = self._load_piece_images()
    
    def _load_piece_images(self):
        """Load chess piece images from resources folder"""
        images = {}
        resource_dir = os.path.join(os.path.dirname(__file__), 'resources')
        
        # Map piece indices to filenames
        piece_map = {
            0: 'white-pawn.png',
            1: 'white-knight.png',
            2: 'white-bishop.png',
            3: 'white-rook.png',
            4: 'white-queen.png',
            5: 'white-king.png',
            6: 'black-pawn.png',
            7: 'black-knight.png',
            8: 'black-bishop.png',
            9: 'black-rook.png',
            10: 'black-queen.png',
            11: 'black-king.png',
        }
        
        for piece_index, filename in piece_map.items():
            filepath = os.path.join(resource_dir, filename)
            try:
                image = pygame.image.load(filepath)
                # Scale image to fit in square
                image = pygame.transform.scale(image, (SQUARE_SIZE - 16, SQUARE_SIZE - 16))
                images[piece_index] = image
            except Exception as e:
                print(f"Error loading {filename}: {e}")
        
        return images

    def draw_board(self, board):
        """Draw the chess board with pieces"""
        self._draw_squares()
        self._draw_valid_moves()
        self._draw_pieces(board)
        self._draw_selected_piece()
        pygame.display.flip()

    def _draw_squares(self):
        """Draw the board squares in alternating colors"""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                rect = pygame.Rect(
                    col * SQUARE_SIZE,
                    row * SQUARE_SIZE,
                    SQUARE_SIZE,
                    SQUARE_SIZE
                )
                # Alternate colors
                if (row + col) % 2 == 0:
                    pygame.draw.rect(self.screen, LIGHT_SQUARE, rect)
                else:
                    pygame.draw.rect(self.screen, DARK_SQUARE, rect)

    def _draw_pieces(self, board):
        """Draw all pieces on the board"""
        pieces = board.get_all_pieces_as_list()
        for square, piece_index in pieces:
            row, col = board.square_to_coords(square)
            self._draw_piece(row, col, piece_index)

    def _draw_piece(self, row, col, piece_index):
        """Draw a single piece at (row, col)"""
        x = col * SQUARE_SIZE + 8
        y = row * SQUARE_SIZE + 8
        
        if piece_index in self.piece_images:
            image = self.piece_images[piece_index]
            self.screen.blit(image, (x, y))
    
    def _draw_valid_moves(self):
        """Draw highlights for valid moves"""
        for square in self.valid_moves:
            row, col = self.board.square_to_coords(square) if hasattr(self, 'board') else (square // 8, square % 8)
            x = col * SQUARE_SIZE + SQUARE_SIZE // 2
            y = row * SQUARE_SIZE + SQUARE_SIZE // 2
            pygame.draw.circle(self.screen, HIGHLIGHT, (x, y), 8)
    
    def _draw_selected_piece(self):
        """Draw highlight for selected piece"""
        if self.selected_square is not None:
            row, col = self.board.square_to_coords(self.selected_square) if hasattr(self, 'board') else (self.selected_square // 8, self.selected_square % 8)
            rect = pygame.Rect(col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE)
            pygame.draw.rect(self.screen, HIGHLIGHT, rect, 4)

    def handle_events(self, board):
        """Handle pygame events"""
        self.board = board
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self.selected_square = None
                    self.valid_moves = []
                    return "reset"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    self._handle_click(board, event.pos)
        return None
    
    def _handle_click(self, board, pos):
        """Handle mouse click to select/move pieces"""
        col = pos[0] // SQUARE_SIZE
        row = pos[1] // SQUARE_SIZE
        
        if not (0 <= row < 8 and 0 <= col < 8):
            return
        
        square = board.coords_to_square(row, col)
        piece_at_click = board.get_piece_at_square(square)
        
        # If clicking on a valid move, move the piece
        if square in self.valid_moves and self.selected_square is not None:
            selected_piece = board.get_piece_at_square(self.selected_square)
            # Remove piece at destination if it exists (capture)
            dest_piece = board.get_piece_at_square(square)
            if dest_piece is not None:
                board.remove_piece(square, dest_piece)
            # Move the piece
            board.move_piece(self.selected_square, square, selected_piece)
            self.selected_square = None
            self.valid_moves = []
            return
        
        # If clicking on a piece, select it and show valid moves
        if piece_at_click is not None:
            self.selected_square = square
            self.valid_moves = self._get_valid_moves(board, square, piece_at_click)
        else:
            self.selected_square = None
            self.valid_moves = []
    
    def _get_valid_moves(self, board, square, piece_index):
        """Get valid moves for a piece (any unoccupied square not of same color)"""
        valid_moves = []
        is_white = piece_index < 6
        
        for target_square in range(64):
            target_piece = board.get_piece_at_square(target_square)
            
            # Can move to empty square
            if target_piece is None:
                valid_moves.append(target_square)
            # Can capture opposite color
            elif (target_piece < 6) != is_white:  # Opposite color
                valid_moves.append(target_square)
        
        return valid_moves

    def quit(self):
        """Clean up pygame"""
        pygame.quit()

    def get_fps(self):
        """Get the current FPS"""
        return self.clock.get_fps()

    def tick(self, fps=60):
        """Tick the clock"""
        self.clock.tick(fps)

"""
Chess Engine - Phase 1
Main entry point: Bitboard-based board with pygame visualization
"""
from board import Board
from display import ChessBoardDisplay


def main():
    """Main game loop"""
    board = Board()
    display = ChessBoardDisplay()
    
    print("Chess Engine - Phase 1")
    print("Controls:")
    print("  Click piece to select and see valid moves")
    print("  Click highlighted square to move")
    print("  Click other piece to select it instead")
    print("  R - Reset board")
    print("  ESC - Exit")
    print()
    
    try:
        while display.running:
            # Handle user input
            action = display.handle_events(board)
            if action == "reset":
                board.reset()
            
            # Draw the board
            display.draw_board(board)
            display.tick(fps=60)
            
    finally:
        display.quit()


if __name__ == "__main__":
    main()

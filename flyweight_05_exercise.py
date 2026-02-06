"""
Flyweight Pattern - Exercise: Chess Game

EXERCISE: Implement a chess game using the Flyweight pattern to efficiently
manage chess pieces.

SCENARIO:
You need to create a chess game where:
- There are 32 pieces on the board (16 white, 16 black)
- Each piece type (King, Queen, Rook, etc.) has specific properties:
  * Sprite/icon representation
  * Movement rules
  * Point value
  * Capture behavior
- These properties should be shared among pieces of the same type and color

YOUR TASK:
1. Implement the PieceType class (Flyweight) that stores shared properties
2. Implement the PieceTypeFactory to manage and reuse PieceType instances
3. Implement the ChessPiece class that uses PieceType and stores position
4. Implement the ChessBoard class that manages all pieces
5. Compare memory usage with and without the Flyweight pattern

REQUIREMENTS:
- Use Flyweight pattern to share piece properties (sprite, rules, etc.)
- Store only position (row, col) in each ChessPiece instance
- Track memory usage and demonstrate savings
- Support basic operations: move piece, capture piece, display board
"""

import sys
from typing import Dict, List, Tuple, Optional
from enum import Enum


class Color(Enum):
    """Piece colors."""
    WHITE = "white"
    BLACK = "black"


class PieceKind(Enum):
    """Types of chess pieces."""
    KING = "King"
    QUEEN = "Queen"
    ROOK = "Rook"
    BISHOP = "Bishop"
    KNIGHT = "Knight"
    PAWN = "Pawn"


# ============================================================================
# TODO: Implement the Flyweight pattern for chess pieces
# ============================================================================

class PieceType:
    """
    Flyweight: Stores intrinsic state (shared properties) for chess pieces.

    TODO: Implement this class with the following:
    - Constructor that takes: kind (PieceKind), color (Color)
    - Intrinsic state: kind, color, symbol, point_value, movement_rules, sprite_data
    - Method: get_display_symbol() -> str
    - Method: __sizeof__() for memory calculation

    HINTS:
    - symbol: Unicode chess piece symbols (♔♕♖♗♘♙ for white, ♚♛♜♝♞♟ for black)
    - point_values: King=0, Queen=9, Rook=5, Bishop=3, Knight=3, Pawn=1
    - movement_rules: Store as large string (simulate complex rule data)
    - sprite_data: Store as large string (simulate image/sprite data)
    """

    def __init__(self, kind: PieceKind, color: Color):
        self.kind = kind
        self.color = color

        # TODO: Set the Unicode symbol based on kind and color
        symbols = {
            (PieceKind.KING, Color.WHITE): "♔",
            (PieceKind.QUEEN, Color.WHITE): "♕",
            (PieceKind.ROOK, Color.WHITE): "♖",
            (PieceKind.BISHOP, Color.WHITE): "♗",
            (PieceKind.KNIGHT, Color.WHITE): "♘",
            (PieceKind.PAWN, Color.WHITE): "♙",
            (PieceKind.KING, Color.BLACK): "♚",
            (PieceKind.QUEEN, Color.BLACK): "♛",
            (PieceKind.ROOK, Color.BLACK): "♜",
            (PieceKind.BISHOP, Color.BLACK): "♝",
            (PieceKind.KNIGHT, Color.BLACK): "♞",
            (PieceKind.PAWN, Color.BLACK): "♟",
        }
        self.symbol = symbols[(kind, color)]

        # TODO: Set point values
        point_values = {
            PieceKind.KING: 0,
            PieceKind.QUEEN: 9,
            PieceKind.ROOK: 5,
            PieceKind.BISHOP: 3,
            PieceKind.KNIGHT: 3,
            PieceKind.PAWN: 1,
        }
        self.point_value = point_values[kind]

        # TODO: Simulate heavy resources (movement rules, sprites)
        # These represent complex data that would be expensive to duplicate
        self.movement_rules = f"[Movement rules for {kind.value}]" * 200
        self.sprite_data = f"[Sprite/texture data for {color.value} {kind.value}]" * 300

        print(f"  + Creating PieceType: {color.value} {kind.value} ({self.symbol})")

    def get_display_symbol(self) -> str:
        """Return the display symbol for this piece type."""
        return self.symbol

    def __sizeof__(self):
        """Calculate approximate memory size."""
        # TODO: Calculate total size including all attributes
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.kind)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self.symbol)
        size += sys.getsizeof(self.point_value)
        size += sys.getsizeof(self.movement_rules)
        size += sys.getsizeof(self.sprite_data)
        return size


class PieceTypeFactory:
    """
    Flyweight Factory: Creates and manages PieceType instances.

    TODO: Implement this class with:
    - Dictionary to store created PieceType instances
    - get_piece_type(kind, color) method that returns existing or creates new
    - get_type_count() method
    - get_total_memory() method
    """

    def __init__(self):
        # TODO: Initialize storage for piece types
        self._piece_types: Dict[Tuple[PieceKind, Color], PieceType] = {}

    def get_piece_type(self, kind: PieceKind, color: Color) -> PieceType:
        """
        Get or create a piece type.

        TODO: Return existing PieceType if available, otherwise create new one.
        """
        key = (kind, color)

        if key not in self._piece_types:
            self._piece_types[key] = PieceType(kind, color)
        else:
            print(f"  ~ Reusing PieceType: {color.value} {kind.value}")

        return self._piece_types[key]

    def get_type_count(self) -> int:
        """Return the number of unique piece types created."""
        return len(self._piece_types)

    def get_total_memory(self) -> int:
        """Calculate total memory used by all piece types."""
        return sum(piece_type.__sizeof__() for piece_type in self._piece_types.values())


class ChessPiece:
    """
    Context: Represents a single chess piece on the board.

    TODO: Implement this class with:
    - Extrinsic state: row, col (position on board)
    - Reference to PieceType (intrinsic state)
    - Methods: move(row, col), get_position(), get_symbol()
    - __sizeof__() for memory calculation
    """

    def __init__(self, row: int, col: int, piece_type: PieceType):
        # TODO: Store position and reference to piece type
        self.row = row
        self.col = col
        self.piece_type = piece_type  # Reference to shared Flyweight

    def move(self, row: int, col: int):
        """Move piece to new position."""
        self.row = row
        self.col = col

    def get_position(self) -> Tuple[int, int]:
        """Get current position."""
        return (self.row, self.col)

    def get_symbol(self) -> str:
        """Get display symbol."""
        return self.piece_type.get_display_symbol()

    def __sizeof__(self):
        """Calculate approximate memory size."""
        # TODO: Calculate size (only extrinsic state + reference)
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.row)
        size += sys.getsizeof(self.col)
        size += sys.getsizeof(self.piece_type)  # Just the reference
        return size

    def __str__(self):
        return f"{self.piece_type.color.value} {self.piece_type.kind.value} at ({self.row}, {self.col})"


class ChessBoard:
    """
    Client: Manages chess pieces using the Flyweight pattern.

    TODO: Implement this class with:
    - Initialize standard chess starting position (32 pieces)
    - Methods: display_board(), move_piece(), get_memory_stats()
    - Use PieceTypeFactory to create pieces efficiently
    """

    def __init__(self):
        self.pieces: List[ChessPiece] = []
        self.piece_type_factory = PieceTypeFactory()
        self._setup_board()

    def _setup_board(self):
        """
        Set up the standard chess starting position.

        TODO: Create all 32 pieces in their starting positions.

        Starting position:
        Row 0: Black Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook
        Row 1: Black Pawns (8)
        Row 6: White Pawns (8)
        Row 7: White Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook
        """
        print("\nSetting up chess board...")

        # Black pieces (rows 0-1)
        back_row = [
            PieceKind.ROOK, PieceKind.KNIGHT, PieceKind.BISHOP, PieceKind.QUEEN,
            PieceKind.KING, PieceKind.BISHOP, PieceKind.KNIGHT, PieceKind.ROOK
        ]

        # Black back row (row 0)
        for col, kind in enumerate(back_row):
            piece_type = self.piece_type_factory.get_piece_type(kind, Color.BLACK)
            self.pieces.append(ChessPiece(0, col, piece_type))

        # Black pawns (row 1)
        for col in range(8):
            piece_type = self.piece_type_factory.get_piece_type(PieceKind.PAWN, Color.BLACK)
            self.pieces.append(ChessPiece(1, col, piece_type))

        # White pawns (row 6)
        for col in range(8):
            piece_type = self.piece_type_factory.get_piece_type(PieceKind.PAWN, Color.WHITE)
            self.pieces.append(ChessPiece(6, col, piece_type))

        # White back row (row 7)
        for col, kind in enumerate(back_row):
            piece_type = self.piece_type_factory.get_piece_type(kind, Color.WHITE)
            self.pieces.append(ChessPiece(7, col, piece_type))

    def display_board(self):
        """Display the chess board."""
        print("\n" + "=" * 40)
        print("CHESS BOARD")
        print("=" * 40)

        # Create empty board
        board = [["·" for _ in range(8)] for _ in range(8)]

        # Place pieces
        for piece in self.pieces:
            row, col = piece.get_position()
            board[row][col] = piece.get_symbol()

        # Display board with coordinates
        print("\n  ", end="")
        for col in range(8):
            print(f" {chr(65 + col)}", end="")
        print()

        for row in range(8):
            print(f"{8 - row} ", end="")
            for col in range(8):
                print(f" {board[row][col]}", end="")
            print(f" {8 - row}")

        print("  ", end="")
        for col in range(8):
            print(f" {chr(65 + col)}", end="")
        print("\n")

    def move_piece(self, from_row: int, from_col: int, to_row: int, to_col: int):
        """
        Move a piece (simplified - no validation of legal moves).

        TODO: Find piece at from position, move it to new position,
        remove any captured piece.
        """
        # Find piece at starting position
        piece_to_move = None
        for piece in self.pieces:
            if piece.get_position() == (from_row, from_col):
                piece_to_move = piece
                break

        if not piece_to_move:
            print(f"No piece at ({from_row}, {from_col})")
            return

        # Remove any piece at destination (capture)
        self.pieces = [p for p in self.pieces if p.get_position() != (to_row, to_col)]

        # Move piece
        piece_to_move.move(to_row, to_col)
        print(f"Moved {piece_to_move.get_symbol()} from ({from_row},{from_col}) to ({to_row},{to_col})")

    def get_memory_stats(self):
        """
        Calculate and display memory usage statistics.

        TODO: Calculate memory for pieces and piece types separately,
        show total and averages.
        """
        piece_memory = sum(piece.__sizeof__() for piece in self.pieces)
        type_memory = self.piece_type_factory.get_total_memory()
        total_memory = piece_memory + type_memory

        print(f"\n=== Memory Statistics (WITH Flyweight) ===")
        print(f"Total pieces: {len(self.pieces)}")
        print(f"Unique piece types: {self.piece_type_factory.get_type_count()}")
        print(f"Piece objects memory: {piece_memory:,} bytes ({piece_memory / 1024:.2f} KB)")
        print(f"PieceType objects memory: {type_memory:,} bytes ({type_memory / 1024:.2f} KB)")
        print(f"Total memory: {total_memory:,} bytes ({total_memory / 1024:.2f} KB)")
        print(f"Average memory per piece: {total_memory / len(self.pieces):.2f} bytes")

        return total_memory


# ============================================================================
# WITHOUT FLYWEIGHT (For Comparison)
# ============================================================================

class ChessPieceWithoutFlyweight:
    """Chess piece that stores all properties (no sharing)."""

    def __init__(self, row: int, col: int, kind: PieceKind, color: Color):
        self.row = row
        self.col = col
        self.kind = kind
        self.color = color

        # Duplicate all the heavy data for each piece!
        symbols = {
            (PieceKind.KING, Color.WHITE): "♔", (PieceKind.QUEEN, Color.WHITE): "♕",
            (PieceKind.ROOK, Color.WHITE): "♖", (PieceKind.BISHOP, Color.WHITE): "♗",
            (PieceKind.KNIGHT, Color.WHITE): "♘", (PieceKind.PAWN, Color.WHITE): "♙",
            (PieceKind.KING, Color.BLACK): "♚", (PieceKind.QUEEN, Color.BLACK): "♛",
            (PieceKind.ROOK, Color.BLACK): "♜", (PieceKind.BISHOP, Color.BLACK): "♝",
            (PieceKind.KNIGHT, Color.BLACK): "♞", (PieceKind.PAWN, Color.BLACK): "♟",
        }
        self.symbol = symbols[(kind, color)]

        point_values = {
            PieceKind.KING: 0, PieceKind.QUEEN: 9, PieceKind.ROOK: 5,
            PieceKind.BISHOP: 3, PieceKind.KNIGHT: 3, PieceKind.PAWN: 1,
        }
        self.point_value = point_values[kind]

        # Each piece stores its own copy of these heavy resources
        self.movement_rules = f"[Movement rules for {kind.value}]" * 200
        self.sprite_data = f"[Sprite/texture data for {color.value} {kind.value}]" * 300

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.row)
        size += sys.getsizeof(self.col)
        size += sys.getsizeof(self.kind)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self.symbol)
        size += sys.getsizeof(self.point_value)
        size += sys.getsizeof(self.movement_rules)
        size += sys.getsizeof(self.sprite_data)
        return size


class ChessBoardWithoutFlyweight:
    """Chess board that doesn't use the Flyweight pattern."""

    def __init__(self):
        self.pieces: List[ChessPieceWithoutFlyweight] = []
        self._setup_board()

    def _setup_board(self):
        """Set up the standard chess starting position."""
        back_row = [
            PieceKind.ROOK, PieceKind.KNIGHT, PieceKind.BISHOP, PieceKind.QUEEN,
            PieceKind.KING, PieceKind.BISHOP, PieceKind.KNIGHT, PieceKind.ROOK
        ]

        # Black pieces
        for col, kind in enumerate(back_row):
            self.pieces.append(ChessPieceWithoutFlyweight(0, col, kind, Color.BLACK))
        for col in range(8):
            self.pieces.append(ChessPieceWithoutFlyweight(1, col, PieceKind.PAWN, Color.BLACK))

        # White pieces
        for col in range(8):
            self.pieces.append(ChessPieceWithoutFlyweight(6, col, PieceKind.PAWN, Color.WHITE))
        for col, kind in enumerate(back_row):
            self.pieces.append(ChessPieceWithoutFlyweight(7, col, kind, Color.WHITE))

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        total_memory = sum(piece.__sizeof__() for piece in self.pieces)

        print(f"\n=== Memory Statistics (WITHOUT Flyweight) ===")
        print(f"Total pieces: {len(self.pieces)}")
        print(f"Total memory: {total_memory:,} bytes ({total_memory / 1024:.2f} KB)")
        print(f"Average memory per piece: {total_memory / len(self.pieces):.2f} bytes")

        return total_memory


# ============================================================================
# DEMONSTRATION AND TESTING
# ============================================================================

def demonstrate_chess():
    """Demonstrate the chess game with Flyweight pattern."""

    print("=" * 70)
    print("FLYWEIGHT PATTERN - CHESS GAME EXERCISE")
    print("=" * 70)

    # Create chess board WITH Flyweight pattern
    print("\n" + "=" * 70)
    print("CHESS BOARD WITH FLYWEIGHT PATTERN")
    print("=" * 70)

    board = ChessBoard()
    board.display_board()

    # Make some moves
    print("\nMaking some moves...")
    board.move_piece(6, 4, 4, 4)  # White pawn e2 to e4
    board.move_piece(1, 4, 3, 4)  # Black pawn e7 to e5
    board.move_piece(7, 6, 5, 5)  # White knight g1 to f3

    board.display_board()

    memory_with = board.get_memory_stats()

    # Create chess board WITHOUT Flyweight pattern
    print("\n" + "=" * 70)
    print("CHESS BOARD WITHOUT FLYWEIGHT PATTERN (For Comparison)")
    print("=" * 70)

    board_no_flyweight = ChessBoardWithoutFlyweight()
    memory_without = board_no_flyweight.get_memory_stats()

    # Calculate savings
    print("\n" + "=" * 70)
    print("MEMORY SAVINGS ANALYSIS")
    print("=" * 70)

    savings = memory_without - memory_with
    savings_percent = (savings / memory_without) * 100

    print(f"Memory with Flyweight: {memory_with:,} bytes ({memory_with / 1024:.2f} KB)")
    print(f"Memory without Flyweight: {memory_without:,} bytes ({memory_without / 1024:.2f} KB)")
    print(f"Memory saved: {savings:,} bytes ({savings / 1024:.2f} KB)")
    print(f"Percentage saved: {savings_percent:.1f}%")
    print(f"Space efficiency: {memory_without / memory_with:.2f}x more efficient")

    # Piece type analysis
    print("\n" + "=" * 70)
    print("PIECE TYPE ANALYSIS")
    print("=" * 70)

    print(f"Total pieces on board: 32")
    print(f"Unique piece types needed: {board.piece_type_factory.get_type_count()}")
    print(f"Reuse factor: {32 / board.piece_type_factory.get_type_count():.1f}x")
    print(f"\nPiece distribution:")
    print(f"  - Pawns: 16 (2 PieceType objects)")
    print(f"  - Rooks: 4 (2 PieceType objects)")
    print(f"  - Knights: 4 (2 PieceType objects)")
    print(f"  - Bishops: 4 (2 PieceType objects)")
    print(f"  - Queens: 2 (2 PieceType objects)")
    print(f"  - Kings: 2 (2 PieceType objects)")

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("1. Only 12 PieceType objects needed for 32 pieces")
    print("2. Heavy data (sprites, rules) shared among pieces of same type")
    print("3. Each ChessPiece only stores position (row, col)")
    print("4. Memory savings significant even with just 32 pieces")
    print("5. Pattern scales well for games with many similar objects")
    print("6. Factory ensures pieces of same type share PieceType instance")

    print("\n" + "=" * 70)
    print("EXERCISE COMPLETED!")
    print("=" * 70)
    print("Review the implementation to understand:")
    print("- How PieceType stores intrinsic (shared) state")
    print("- How ChessPiece stores extrinsic (unique) state")
    print("- How PieceTypeFactory manages flyweight instances")
    print("- Memory optimization benefits of the pattern")


if __name__ == "__main__":
    demonstrate_chess()

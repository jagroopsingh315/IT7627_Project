
class Game:
    """
    A class representing a 10-pin bowling game.

    This class manages the rolls and calculates the total score based on
    standard bowling rules, including strikes, spares, and 10th frame bonuses.

    Attributes:
        rolls (list): A list of integers representing the pins knocked down in each roll.

    Methods:
        roll(pins): Records the number of pins knocked down in a roll.
        score(): Calculates and returns the total score of the game.
    """
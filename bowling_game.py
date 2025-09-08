"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""


class BowlingGame:
    """
    A class to represent and calculate the score of a 10-pin bowling game.

    Attributes:
        rolls (list): A list of integers representing the number of pins
                      knocked down in each roll.
    """

    def __init__(self):
        """Initializes a new bowling game."""
        self.rolls = []

    def roll(self, pins):
        """
        Records a single roll in the game.

        Args:
            pins (int): The number of pins knocked down in the roll.
        """
        self.rolls.append(pins)

    def score(self):
        """
        Calculates and returns the total score for the entire game.

        The score is calculated by iterating through each of the 10 frames
        and summing the scores, including any bonuses for strikes or spares.

        Returns:
            int: The final score of the game.
        """
        score = 0
        roll_index = 0
        for _ in range(10):  # Iterate through 10 frames
            if self._is_strike(roll_index):
                score += 10 + self._strike_bonus(roll_index)
                roll_index += 1
            elif self._is_spare(roll_index):
                score += 10 + self._spare_bonus(roll_index)
                roll_index += 2
            else:
                score += self._open_frame_score(roll_index)
                roll_index += 2
        return score

    def _is_strike(self, roll_index):
        """
        Checks if the roll at the given index is a strike.

        Args:
            roll_index (int): The index of the roll to check.

        Returns:
            bool: True if the roll is a strike, False otherwise.
        """
        return roll_index < len(self.rolls) and self.rolls[roll_index] == 10

    def _is_spare(self, roll_index):
        """
        Checks if the frame starting at the given roll index is a spare.

        Args:
            roll_index (int): The index of the first roll of the frame.

        Returns:
            bool: True if the frame is a spare, False otherwise.
        """
        return roll_index + 1 < len(self.rolls) and self.rolls[roll_index] + self.rolls[roll_index + 1] == 10

    def _strike_bonus(self, roll_index):
        """
        Calculates the bonus for a strike.

        The bonus is the sum of the next two rolls.

        Args:
            roll_index (int): The index of the strike roll.

        Returns:
            int: The calculated bonus value.
        """
        return self.rolls[roll_index + 1] + self.rolls[roll_index + 2]

    def _spare_bonus(self, roll_index):
        """
        Calculates the bonus for a spare.

        The bonus is the value of the next single roll.

        Args:
            roll_index (int): The index of the first roll of the spare frame.

        Returns:
            int: The calculated bonus value.
        """
        return self.rolls[roll_index + 2]

    def _open_frame_score(self, roll_index):
        """
        Calculates the score for an open frame.

        The score is the sum of the two rolls in the frame.

        Args:
            roll_index (int): The index of the first roll of the frame.

        Returns:
            int: The calculated score for the frame.
        """
        return self.rolls[roll_index] + self.rolls[roll_index + 1]


if __name__ == "__main__":
    # This block runs only when the script is executed directly.
    # It demonstrates a sample game to show that the class works.
    print("Running a sample bowling game...")
    game = BowlingGame()

    # Rolls from the 'Example Game' in the usage file
    rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
    for pins in rolls:
        game.roll(pins)

    score = game.score()
    print(f"Rolls: {rolls}")
    print(f"Final Score: {score}")
    print(f"Expected Score: 190")

    # Verify the score is correct
    assert score == 190
    print("Sample game finished. Score is correct.")

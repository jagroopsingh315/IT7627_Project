
import unittest
from bowling_game import BowlingGame

class TestBowlingGame(unittest.TestCase):

    def setUp(self):
        """Set up a new BowlingGame object before each test."""
        self.game = BowlingGame()

    def _roll_many(self, pins, rolls):
        """Helper function to roll the ball many times."""
        for _ in range(rolls):
            self.game.roll(pins)

    def _roll_spare(self):
        """Helper function to roll a spare."""
        self.game.roll(5)
        self.game.roll(5)

    def _roll_strike(self):
        """Helper function to roll a strike."""
        self.game.roll(10)

    def test_gutter_game(self):
        """Test a game where all rolls are 0."""
        self._roll_many(0, 20)
        self.assertEqual(self.game.score(), 0)

    def test_all_ones(self):
        """Test a game where all rolls are 1."""
        self._roll_many(1, 20)
        self.assertEqual(self.game.score(), 20)

    def test_one_spare(self):
        """Test a single spare."""
        self._roll_spare()  # Spare (5 + 5)
        self.game.roll(3)
        self._roll_many(0, 17)
        # Score = 10 (spare) + 3 (bonus) + 3 = 16
        self.assertEqual(self.game.score(), 16)

    def test_one_strike(self):
        """Test a single strike."""
        self._roll_strike()  # Strike
        self.game.roll(3)
        self.game.roll(4)
        self._roll_many(0, 16)
        # Score = 10 (strike) + 3 (bonus) + 4 (bonus) + 3 + 4 = 24
        self.assertEqual(self.game.score(), 24)

    def test_perfect_game(self):
        """Test a perfect game (12 strikes)."""
        self._roll_many(10, 12)
        self.assertEqual(self.game.score(), 300)

    def test_all_spares_game(self):
        """Test a game of all spares."""
        self._roll_many(5, 21)
        self.assertEqual(self.game.score(), 150)

    def test_regular_game_no_marks(self):
        """Test a regular game with no strikes or spares."""
        rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1, 7, 1, 5, 3, 2, 3, 4, 3, 2, 6]
        for pins in rolls:
            self.game.roll(pins)
        self.assertEqual(self.game.score(), 72)

    def test_example_game_from_usage_file(self):
        """Test the complex mixed game from the example usage file."""
        rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
        for pins in rolls:
            self.game.roll(pins)
        self.assertEqual(self.game.score(), 190)

    def test_strike_in_tenth_frame(self):
        """Test a strike in the 10th frame."""
        self._roll_many(0, 18)  # 9 frames of gutter balls
        self._roll_strike()
        self.game.roll(7)
        self.game.roll(2)
        # Score = 0 (frames 1-9) + 10 + 7 + 2 = 19
        self.assertEqual(self.game.score(), 19)

    def test_spare_in_tenth_frame(self):
        """Test a spare in the 10th frame."""
        self._roll_many(0, 18)  # 9 frames of gutter balls
        self.game.roll(3)
        self.game.roll(7)  # Spare
        self.game.roll(4)
        # Score = 0 (frames 1-9) + 10 + 4 = 14
        self.assertEqual(self.game.score(), 14)

if __name__ == '__main__':
    unittest.main()

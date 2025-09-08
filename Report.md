# Detailed Project Report: Bowling Game QA

## 1. Introduction

This report provides a comprehensive account of the quality assurance process applied to the 10-pin bowling game prototype. The project involved analyzing the initial source code, creating a test plan, designing and implementing a unit test suite, debugging the code to fix critical scoring errors, refactoring the implementation to improve quality, and producing full technical documentation.

---

## 2. Test Plan

*The following is the complete test plan created to guide the project.*

### 2.1. Introduction

This document outlines the test plan for the 10-pin bowling game prototype. The project is currently in a pre-release stage, consisting only of the back-end scoring logic. The purpose of this testing phase is to ensure the correctness and reliability of the scoring implementation according to the specified business rules.

### 2.2. Test Strategy

The primary strategy will be **Unit Testing**. Since the application consists of a single class with public methods for rolling and scoring, unit tests are ideal for verifying the logic of this component in isolation. This approach will allow for granular testing of all scoring scenarios.

### 2.3. Scope

#### In Scope:
-   **Scoring Logic:** Verification of the total score calculation.
-   **Frame Types:** Testing of all possible frame outcomes:
    -   Open Frames (no bonus)
    -   Spares (bonus from next single roll)
    -   Strikes (bonus from next two rolls)
-   **Special Cases:**
    -   Consecutive strikes and spares.
    -   Rules for the 10th (final) frame, including extra rolls for a strike or spare.
-   **Edge Cases:**
    -   A "perfect game" (12 consecutive strikes, score of 300).
    -   A "gutter game" (all rolls are 0, score of 0).
    -   A game of all spares.

#### Out of Scope:
-   Graphical User Interface (GUI) testing (not yet developed).
-   Database or file input/output testing (not yet developed).
-   Performance, load, or stress testing.
-   Integration testing with other components.
-   Usability testing.

### 2.4. Risk Assessment

-   **Risk:** The scoring logic for consecutive strikes and for the 10th frame is complex and may contain subtle bugs.
    -   **Mitigation:** Create specific, isolated test cases for these scenarios.
-   **Risk:** Incomplete test coverage might miss certain edge cases.
    -   **Mitigation:** Design tests based directly on the business rules and cover all specified scenarios (perfect game, gutter game, etc.).

### 2.5. Success Criteria

The testing phase will be considered successful when:
-   All implemented unit tests pass.
-   The `score()` method correctly calculates the score for all defined test scenarios.
-   All identified bugs in the scoring logic have been fixed.

---

## 3. Unit Test Design

A test suite was created in `test_bowling_game.py` using Python's `unittest` framework. The suite contains 10 test cases designed to cover all scenarios defined in the test plan.

### Designed Test Cases:

-   `test_gutter_game`: Verifies a score of 0 for a game where no pins are knocked down.
-   `test_all_ones`: Verifies a score of 20 for a game where a single pin is knocked down on every roll.
-   `test_one_spare`: Verifies the correct bonus calculation for a single spare.
-   `test_one_strike`: Verifies the correct bonus calculation for a single strike.
-   `test_perfect_game`: Verifies the maximum score of 300 for a game of 12 consecutive strikes.
-   `test_all_spares_game`: Verifies the score for a game of all spares plus a bonus ball.
-   `test_regular_game_no_marks`: Verifies the score for a simple game with no strikes or spares.
-   `test_example_game_from_usage_file`: Verifies the complex scenario from the `example_usage.py` file.
-   `test_strike_in_tenth_frame`: Verifies correct scoring for a strike in the final frame with bonus balls.
-   `test_spare_in_tenth_frame`: Verifies correct scoring for a spare in the final frame with a bonus ball.

---

## 4. Debugging Implementation

Executing the test suite against the original code revealed critical bugs, with 8 of the 10 tests failing.

### Original Buggy Code:

```python
# From original bowling_game.py
def score(self):
    """Calculate the score for the current game."""
    score = 0
    frame_index = 0

    for frame in range(9): # BUG 1: Only loops 9 times
        if self._is_strike(frame_index):
            score += 10 + self._strike_bonus(frame_index)
            frame_index += 1 # BUG 2: Incorrect index handling
        elif self._is_spare(frame_index):
            score += 10 + self._spare_bonus(frame_index)
            frame_index += 2
        else:
            # BUG 3: Only adds first roll of the frame
            score += self.rolls[frame_index]
            frame_index += 2

    return score
```

### Bug Analysis:

The test failures were caused by three main issues:
1.  **Incomplete Game Logic:** The `score` method only calculated 9 frames, completely ignoring the 10th frame and its special rules.
2.  **Incorrect Open Frame Scoring:** For frames that were not a strike or spare, the code only added the pins from the first roll, ignoring the second.
3.  **Flawed Roll Indexing:** The logic for advancing the roll index (`frame_index`) was incorrect, especially after a strike, causing subsequent frames to be scored improperly.

### Fix Implementation:

The `score` method was completely rewritten to use a more robust, sequential roll-processing algorithm that correctly handles all 10 frames and their unique rules.

```python
# Final corrected score() method
def score(self):
    """
    Calculates and returns the total score for the entire game.
    ...
    """
    score = 0
    roll_index = 0
    for _ in range(10):  # Correctly iterates through 10 frames
        if self._is_strike(roll_index):
            score += 10 + self._strike_bonus(roll_index)
            roll_index += 1
        elif self._is_spare(roll_index):
            score += 10 + self._spare_bonus(roll_index)
            roll_index += 2
        else:
            # Correctly sums both rolls in an open frame
            score += self._open_frame_score(roll_index)
            roll_index += 2
    return score
```
After applying this fix, all 10 unit tests passed successfully.

---

## 5. Code Refactoring

The code was refactored to improve its quality, clarity, and maintainability.

-   **Instance 1: Algorithmic Refactoring:** The original `score()` method was replaced with a clean, sequential algorithm.
    -   **Improvement:** This fixed the core logic bugs and made the code more resilient and easier to follow.

-   **Instance 2: State Simplification:** The redundant `current_roll` class attribute was removed from the `__init__` and `roll` methods.
    -   **Improvement:** This simplifies the class state, as `len(self.rolls)` provides the same information.

-   **Instance 3: Improved Readability:** A new private method, `_open_frame_score()`, was introduced.
    -   **Improvement:** This abstracts the logic for scoring a simple frame, making the main `score()` method cleaner and more declarative.

---

## 6. Python Documentation

The `bowling_game.py` module was fully documented using Python's standard docstring conventions.

### Documentation Example (`score` method):

```python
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
    # ... (rest of the implementation)
```

This detailed documentation was used to generate a formal API document, `bowling_game.html`, using the `pydoc` command-line tool (`python -m pydoc -w bowling_game`).

---

## 7. Version Control

Per the user's instruction, the use of Git for version control and the creation of a remote repository were skipped for this project.

---

## 8. Conclusion

The project successfully transformed the bowling game prototype from a buggy and undocumented script into a reliable, well-documented, and robust piece of software. The systematic process of planning, testing, debugging, and refactoring resulted in a correct implementation that now passes all unit tests and adheres to the specified business rules.

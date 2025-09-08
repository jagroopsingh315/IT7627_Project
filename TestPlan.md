# Test Plan: Bowling Game

## 1. Introduction

This document outlines the test plan for the 10-pin bowling game prototype. The project is currently in a pre-release stage, consisting only of the back-end scoring logic. The purpose of this testing phase is to ensure the correctness and reliability of the scoring implementation according to the specified business rules.

## 2. Test Strategy

The primary strategy will be **Unit Testing**. Since the application consists of a single class with public methods for rolling and scoring, unit tests are ideal for verifying the logic of this component in isolation. This approach will allow for granular testing of all scoring scenarios.

## 3. Scope

### In Scope:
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

### Out of Scope:
-   Graphical User Interface (GUI) testing (not yet developed).
-   Database or file input/output testing (not yet developed).
-   Performance, load, or stress testing.
-   Integration testing with other components.
-   Usability testing.

## 4. Test Approach and Methodology

### Framework:
-   Testing will be automated using Python's built-in `unittest` framework.

### Process:
1.  **Test Case Design:** A suite of test cases will be designed to cover all scenarios identified in the scope. Each test case will represent a specific game or sequence of rolls.
2.  **Test Implementation:** The test cases will be implemented in a separate test file (`test_bowling_game.py`). Each test will create an instance of the `BowlingGame` class, perform a series of rolls, and assert that the final score matches the expected outcome.
3.  **Execution and Debugging:** The test suite will be executed. Any failures will indicate a bug in the scoring logic. The bug will be located, fixed, and the tests will be re-run until all pass.

### Key Test Scenarios:
-   `test_gutter_game`: All rolls are 0. Expected score: 0.
-   `test_all_ones`: All rolls are 1. Expected score: 20.
-   `test_simple_spare`: A single spare followed by open frames.
-   `test_simple_strike`: A single strike followed by open frames.
-   `test_perfect_game`: 12 strikes. Expected score: 300.
-   `test_all_spares`: 10 pairs of 5-pin rolls, plus a final 5-pin bonus roll. Expected score: 150.
-   `test_tenth_frame_strike`: A strike in the 10th frame, followed by two bonus rolls.
-   `test_tenth_frame_spare`: A spare in the 10th frame, followed by one bonus roll.
-   `test_example_game`: The complex mixed game from `example_usage.py`.

## 5. Risk Assessment

-   **Risk:** The scoring logic for consecutive strikes and for the 10th frame is complex and may contain subtle bugs.
    -   **Mitigation:** Create specific, isolated test cases for these scenarios.
-   **Risk:** Incomplete test coverage might miss certain edge cases.
    -   **Mitigation:** Design tests based directly on the business rules and cover all specified scenarios (perfect game, gutter game, etc.).

## 6. Success Criteria

The testing phase will be considered successful when:
-   All implemented unit tests pass.
-   The `score()` method correctly calculates the score for all defined test scenarios, including the examples from `example_usage.py`.
-   All identified bugs in the scoring logic have been fixed.

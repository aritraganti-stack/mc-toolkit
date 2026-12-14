"""
Dice problems. Each problem has:
    - a trial function (one random experiment)
    - an EXACT answer you derive by hand (write the derivation in the docstring)

The test suite checks that the simulation agrees with the exact answer.
If they disagree, either your code or your math is wrong. Finding out
which one is the real skill.
"""

from fractions import Fraction


def roll(rng):
    return rng.randint(1, 6)


# ---------------------------------------------------------------------------
# WORKED EXAMPLE: P(sum of two dice = 7)
# ---------------------------------------------------------------------------
def two_dice_sum_7(rng):
    return roll(rng) + roll(rng) == 7


# 36 equally likely outcomes; (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) -> 6/36
TWO_DICE_SUM_7_EXACT = Fraction(6, 36)


# ---------------------------------------------------------------------------
# YOUR TURN 1: P(at least one 6 in 4 rolls)
# (This is the de Mere problem, the one that started probability theory.)
# ---------------------------------------------------------------------------
def at_least_one_six_in_4(rng):
    count = 0
    for i in range(4):
        roll_value = roll(rng)
        if roll_value == 6:
            count = count + 1
    if count > 0:
        return True
    else:
        return False


AT_LEAST_ONE_SIX_IN_4_EXACT = Fraction((6 ** 4 - 5 ** 4), 6 ** 4)  # replace with a Fraction


# ---------------------------------------------------------------------------
# YOUR TURN 2: Expected number of rolls until the first 6
# This one is a MEAN, not a probability: return the count of rolls.
# Hint: geometric distribution.
# ---------------------------------------------------------------------------
def rolls_until_six(rng):
    dice_roll = roll(rng)
    count = 1
    while dice_roll != 6:
        dice_roll = roll(rng)
        count = count + 1
    return count


ROLLS_UNTIL_SIX_EXACT = 6


# ---------------------------------------------------------------------------
# YOUR TURN 3: P(sum of three dice >= 15)
# Hint: count outcomes for 15, 16, 17, 18 out of 216. Do it by hand.
# ---------------------------------------------------------------------------
def three_dice_at_least_15(rng):
    total = 0
    for i in range(3):
        total = total + roll(rng)
    return total >= 15


THREE_DICE_AT_LEAST_15_EXACT = Fraction(20, 216)


# ---------------------------------------------------------------------------
# YOUR TURN 4 (Green Book style): Expected number of rolls until you see
# two 6s IN A ROW.
# Hint for the exact answer: set up E0 (no current streak) and E1 (just
# rolled a 6) and solve the two linear equations. Answer is an integer.
# ---------------------------------------------------------------------------
def rolls_until_two_sixes_in_a_row(rng):
    roll_count = 0
    two_sixes = False
    while not two_sixes:
        first_roll_value = roll(rng)
        roll_count += 1
        if first_roll_value == 6:
            second_roll_value = roll(rng)
            roll_count += 1
            if second_roll_value == 6:
                two_sixes = True
            else:
                six_count = 0
    return roll_count


ROLLS_UNTIL_TWO_SIXES_EXACT = 42
# This is a markov chain with the following system of equations:
# E2 = 0
# E1 = 1/6(E2) + 5/6(E1) + 1
# E0 = 1/6(E1) + 5/6(E0) + 1
# Solving for E0 gives you 42

# Registry used by the tests and the report script.
# (name, kind, trial function, exact answer)
PROBLEMS = [
    ("P(two dice sum to 7)", "prob", two_dice_sum_7, TWO_DICE_SUM_7_EXACT),
    ("P(at least one 6 in 4 rolls)", "prob", at_least_one_six_in_4, AT_LEAST_ONE_SIX_IN_4_EXACT),
    ("E[rolls until first 6]", "mean", rolls_until_six, ROLLS_UNTIL_SIX_EXACT),
    ("P(three dice sum >= 15)", "prob", three_dice_at_least_15, THREE_DICE_AT_LEAST_15_EXACT),
    ("E[rolls until 66]", "mean", rolls_until_two_sixes_in_a_row, ROLLS_UNTIL_TWO_SIXES_EXACT),
]

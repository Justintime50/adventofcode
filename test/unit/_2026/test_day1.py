from adventofcode._2026.day1.challenge import main


def test_input():
    answer1, answer2 = main()

    assert answer1 == 39288496
    assert answer2 == 102181716

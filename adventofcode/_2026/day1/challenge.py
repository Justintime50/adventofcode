from collections import Counter

from adventofcode.utils import open_input


def main():
    data = open_input("adventofcode/_2026/day1/input.txt")
    answer_1, answer_2 = get_answer(data)

    print(answer_1)
    print(answer_2)

    return answer_1, answer_2


def get_answer(data):
    """
    - count occurences of IDs, multiply together 3 most common ids for part 1 answer
    """
    # Returned from most counted to least
    id_counts = Counter(data)

    top_3 = id_counts.most_common(3)
    bottom_3 = id_counts.most_common()[:-4:-1]

    answer_1 = int(top_3[0][0]) * int(top_3[1][0]) * int(top_3[2][0])
    answer_2 = int(bottom_3[0][0]) * int(bottom_3[1][0]) * int(bottom_3[2][0])

    return answer_1, answer_2


if __name__ == "__main__":
    main()

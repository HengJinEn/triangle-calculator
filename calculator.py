"""
calculator.py

Contains all calculation logic for the Triangle Calculator.
"""

from typing import List, Dict


class TriangleCalculator:

    @staticmethod
    def validate_input(number: str) -> bool:
        """
        Validate user input.

        Rules:
        - Only digits
        - Minimum length = 2
        """
        return number.isdigit() and len(number) >= 2

    @staticmethod
    def generate_triangle(number: str) -> List[List[int]]:
        """
        Generate the triangle.

        Example

        Input
        -----
        56751

        Output
        ------
        [
            [5,6,7,5,1],
            [1,2,4,2],
            [3,6,8],
            [0,4],
            [4]
        ]

        NOTE:
        This follows the right-to-left addition rule.
        """

        current = [int(x) for x in number]

        triangle = [current.copy()]

        while len(current) > 1:

            next_row = []

            # Right -> Left
            for i in range(len(current) - 1, 0, -1):

                value = (current[i] + current[i - 1]) % 10
                next_row.append(value)

            # Restore original order
            next_row.reverse()

            triangle.append(next_row)

            current = next_row

        return triangle

    @staticmethod
    def top_sum(triangle: List[List[int]]) -> int:
        """
        Sum of the first row.
        """
        return sum(triangle[0])

    @staticmethod
    def left_sum(triangle: List[List[int]]) -> int:
        """
        Sum of the left edge.

        Example

        5
        1
        3
        0
        4
        """
        total = 0

        for row in triangle:
            total += row[0]

        return total

    @staticmethod
    def right_sum(triangle: List[List[int]]) -> int:
        """
        Sum of the right edge.

        Example

            1
           2
          8
         4
        4
        """
        total = 0

        for row in triangle:
            total += row[-1]

        return total

    @staticmethod
    def final_digit(triangle: List[List[int]]) -> int:
        """
        Bottom-most digit.
        """
        return triangle[-1][0]

    @staticmethod
    def calculate(number: str) -> Dict:
        """
        Complete calculation.

        Returns

        {
            "input": "56751",
            "triangle": [...],
            "top": 24,
            "left": 13,
            "right": 19,
            "final": 4
        }
        """

        if not TriangleCalculator.validate_input(number):
            raise ValueError(
                "Input must contain at least two digits."
            )

        triangle = TriangleCalculator.generate_triangle(number)

        return {
            "input": number,
            "triangle": triangle,
            "top": TriangleCalculator.top_sum(triangle),
            "left": TriangleCalculator.left_sum(triangle),
            "right": TriangleCalculator.right_sum(triangle),
            "final": TriangleCalculator.final_digit(triangle)
        }


# ---------------------------------------------------
# Simple Test
# ---------------------------------------------------

if __name__ == "__main__":

    number = "56751"

    result = TriangleCalculator.calculate(number)

    print("Input:", result["input"])

    print("\nTriangle")

    for row in result["triangle"]:
        print(row)

    print()

    print("Top   :", result["top"])
    print("Left  :", result["left"])
    print("Right :", result["right"])
    print("Final :", result["final"])
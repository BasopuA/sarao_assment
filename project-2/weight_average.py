
from typing import List

class WeightedAverage:
    """
    A class to calculate the weighted average of the most recent `n` values,
    where the weights for each value are provided at initialization.

    Attributes:
        weights (List[float]): A list of weights corresponding to each value in the average calculation.
        n (int): The number of values to consider for the weighted average.
        buffer (List[float]): A list to store the most recent `n` numbers.

    Methods:
        process(x: float) -> float:
            Processes a new value `x` and returns the weighted average of the last `n` numbers,
            or 0 if fewer than `n` values have been seen.
    """
    def __init__(self, weights: List[float]):
        """
        Initializes the WeightedAverage with a list of weights and prepares the buffer to store the most recent `n` values.

        :param weights: List of weights to be used in the weighted average calculation.
        """
        self.weights = weights
        self.n = len(weights)
        self.buffer = []

    def process(self, x: float) -> float:
        """
        Processes a new value `x`, adds it to the buffer, and returns the weighted average of the last `n` numbers.
        If fewer than `n` values have been processed, returns `0`.

        :param x: The new value to be processed.
        :return: The weighted average of the most recent `n` values, or 0 if fewer than `n` values have been processed.
        """
        self.buffer.append(x)
        if len(self.buffer) > self.n:
            self.buffer.pop()
        if len(self.buffer) < self.n:
            return 0
        my_sum = 0
        for i in range(self.n):
            my_sum += self.weights[i] * self.buffer[i]
        return my_sum / self.n

# WeightedAverage (Python)
## Description

This project provides a WeightedAverage class to calculate the weighted average of the most recent n values. The class uses weights provided during initialization to compute the average.

## How It Works

## The WeightedAverage class:

Stores the last n values: The class keeps track of the last n values it has processed.
Computes the weighted average: Once n values are processed, it calculates the weighted average using the provided weights.
Handles the case where fewer than n values are available: If fewer than n values have been processed, it returns 0 until enough values are present.
Methods
__init__(self, weights: List[float]): Initializes the WeightedAverage with a list of weights and prepares the buffer to store the most recent n values.
process(self, x: float) -> float: Processes a new value x, adds it to the buffer, and returns the weighted average of the last n numbers. If fewer than n values have been processed, it returns 0.

## How to Run It

Open your terminal and navigate to the project folder:

git clone : https://github.com/abasopu/Anele.git
cd project-2
python3 app.py
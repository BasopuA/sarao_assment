
from weight_average import WeightedAverage

weights = [5, 4, 3, 2, 1]
wa = WeightedAverage(weights)

signal = [1, 2, 3, 4, 5]
result = 0.0
for x in signal:
    result = wa.process(x)
print(result)

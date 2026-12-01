
import math

test_values = [
    -5,
    -2,
    -1,
    0,
    1,
    2,
    5,
    True,
    "2",
    None, 
    float("nan"),
    -1000,
    1000
]

def sigmoid(z: int | float)-> float:
    if not isinstance((z),(int,float)) or isinstance((z),bool):
        raise TypeError('Must be an integer or float')
    if not math.isfinite(z):
        raise ValueError("Value must be a finite number")
    if z >= 0:
       return 1 / (1 + math.exp(-z))
    else:
        return math.exp(z) / (1 + math.exp(z))

for test in test_values:
    try:
        result = sigmoid(test)
        print(result)
    except (TypeError,ValueError) as e:
        print(f'{test}: {e}')
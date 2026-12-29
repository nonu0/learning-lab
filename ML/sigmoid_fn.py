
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

def sigmoid(list_of_z: list[int | float]):
    my_list = []
    for z in list_of_z:
        if not isinstance((z),(int,float)) or isinstance((z),bool):
            raise TypeError('Must be an integer or float')
        if not math.isfinite(z):
            raise ValueError("Value must be a finite number")
        if z >= 0:
            result = 1 / (1 + math.exp(-z))
            my_list.append(result)
        else:
            result = math.exp(z) / (1 + math.exp(z))
            my_list.append(result)
    return my_list

# for test in test_values:
#     try:
#         result = sigmoid(test)
#         print(result)
#     except (TypeError,ValueError) as e:
#         print(f'{test}: {e}')
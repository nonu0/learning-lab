import math

def validate_weight(weight: int | float) -> int | float:
    if not isinstance(weight, (float,int)) or isinstance(weight, bool):
        raise TypeError('The weight must be an integer or float')
    if not math.isfinite(weight):
        raise ValueError('The weight must be a finite value')
    return weight


test_values = [5, -5.2, 0, True, "5.2", None,
               float("nan"), float("inf"), float("-inf")]

print('======= Weight validation =======')
for test in test_values:
    try:
        value = validate_weight(test)
        print(f'{test!r} Accepted')
    except (TypeError, ValueError)as e:
        print(f"{test!r} not accepted -> {type(e)}: {e}")


def validate_mse_gradient(mse_gradient: int | float) -> int | float:
    if not isinstance(mse_gradient, (int,float)) or isinstance(mse_gradient, bool):
        raise TypeError('The mse gradient must be integer or float')
    
    if not math.isfinite(mse_gradient):
        raise ValueError('The mse gradient must be a finite value')
    return mse_gradient

print('======= MSE gradient validation =======')
for test in test_values:
    try:
        result = validate_mse_gradient(test)
        print(f'{result!r} Accepted')
    except (TypeError, ValueError) as e:
        print(f'{result!r} not Accepted -> {type(e)}: {e}')
        
        
def validate_finite_value(value: int | float) -> int | float:
    if not math.isfinite(value):
        raise TypeError('Value must be a finite number')
    return value
    
# def validate_
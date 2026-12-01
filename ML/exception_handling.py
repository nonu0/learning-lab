import math


def validate_learning_rate(learning_rate: int | float) -> int | float:
    if not isinstance(learning_rate, (int,float)) or isinstance(learning_rate,(bool)):
        raise TypeError('Learning rate must be an integer or float')
    elif not math.isfinite(learning_rate):
        raise ValueError(f'Learning Rate of "{learning_rate}" must be a finite value')
    if learning_rate <= 0:
        raise ValueError('Learning rate must be a positive value')

    return learning_rate

# lr = float('nan')
# lr = '0.01'
# lr = 0
lr = 0.01
# lr = True
# lr = None


print(validate_learning_rate(lr))


import math


test_values = [5, -5.2, 0, True, "5.2", None,
               float("nan"), float("inf"), float("-inf")]

def validate_finite_value(value: int | float, parameter_name: str) -> int | float:
    if not isinstance(value, (int, float)) or isinstance(value,bool):
            raise TypeError(f'The {parameter_name} must be an integer or float')
    if not math.isfinite(value):
        raise ValueError(f'{parameter_name} must be a finite number')
    return value
    


def validate_weight(weight: int | float) -> int | float:
    return validate_finite_value(weight,'Weight')
    
def validate_lambda_value(lambda_value: int| float) -> int | float:
    validate_finite_value(lambda_value, 'lambda')
    if lambda_value < 0:
        raise ValueError('Lambda must be a non negative number')
    return lambda_value

print('======= Weight validation =======')
for test in test_values:
    try:
        value = validate_weight(test)
        print(f'{test!r} Accepted')
    except (TypeError, ValueError)as e:
        print(f"{test!r} not accepted -> {type(e)}: {e}")


def validate_mse_gradient(mse_gradient: int | float) -> int | float:
    return validate_finite_value(mse_gradient,'MSE gradient')
    

print('======= MSE gradient validation =======')
for test in test_values:
    try:
        result = validate_mse_gradient(test)
        print(f'{test!r} Accepted')
    except (TypeError, ValueError) as e:
        print(f'{test!r} not Accepted -> {type(e)}: {e}')
        
        
print('====== Lambda Validation ======')
for test in test_values:
    try: 
        result = validate_lambda_value(test)
        print(f'{test!r} is Accepted')
    except (TypeError, ValueError) as e:
        print(f'{test!r} is not Accepted -> {type(e)}:{e}')
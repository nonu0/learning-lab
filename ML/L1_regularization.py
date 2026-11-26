import math

def l1_reg(mse_gradient: int | float, weight: int | float, lamda_value: int | float,lr: int | float):
    if lamda_value is None or lamda_value < 0 or math.isfinite(lamda_value):
        raise ValueError('Lambda must be a non negative value')
    
    if weight is None or not math.isfinite(weight):
        raise ValueError('Weight needs to be a valid number')
    
    if mse_gradient is None or not math.isfinite(mse_gradient):
        raise ValueError('MSE gradient needs to be a valid number')
    
    penalty = lamda_value * abs(weight)
    penalty_subgradient = -mse_gradient
    if weight < 0:
        total_regularized_gradient = mse_gradient - lamda_value
    elif weight > 0:
        total_regularized_gradient = mse_gradient + lamda_value
    elif weight == 0:
        subgradient_intervals = -lamda_value <= penalty_subgradient <= lamda_value
        if subgradient_intervals:
            total_regularized_gradient = mse_gradient + penalty_subgradient
        else:
            if mse_gradient > 0:
                penalty_subgradient = lamda_value
                total_regularized_gradient = mse_gradient + -penalty_subgradient
            else:
                total_regularized_gradient = mse_gradient + penalty_subgradient
            
    if lr > 0:
        updated_weight = weight - (lr * total_regularized_gradient) 
    elif lr is None or not math.isfinite(lr):    
        raise ValueError('Learning Rate cannot be a negative number')
            
    return penalty, penalty_subgradient, total_regularized_gradient, updated_weight


test_cases = [
    (2.0, 0.0, 3.0, 0.1),
    (5.0, 0.0, 3.0, 0.1),
    (-2.5, 0.0, 3.0, 0.1),
    (4.0, -3.0, 2.0, 0.1),
    (2.0, 0.0, 2.5, 0.1),
    (0.0, 0.0, 3.0, 0.1),
]

for i in test_cases:
    print(l1_reg(*i))


from pyvda import VirtualDesktop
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

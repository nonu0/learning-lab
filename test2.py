import math


def binary_cross_entropy(y_true: int, y_prediction: float):
    if not isinstance(y_true,int) or isinstance(y_true,bool):
        raise TypeError('Y true must be an integer')
    if y_true < 0 or y_true > 1:
        raise ValueError('Y true must be a 0 or 1')
    
    if not isinstance(y_prediction,(int,float)) or isinstance(y_prediction,bool):
        raise TypeError('Predicted value must be an integer or float')
    if not math.isfinite(y_prediction):
        raise ValueError('Predicted value must be a finite value')
    if y_prediction >= 1 or y_prediction <= 0:
        raise ValueError('Predicted value must be between 0 and 1')
    loss = -(y_true * math.log(y_prediction) + (1-y_true)*math.log(1 - y_prediction))
    return loss
    
    
    
invalid_targets = [True, -1, 2, 1.5, "1", None]

invalid_predictions = [
    True,
    "0.5",
    None,
    float("nan"),
    float("inf"),
    float("-inf"),
    -0.1,
    1.1
]

valid_target = [1,1,1,0,0,0,1,0,1,0]
valid_preds = [0.95,0.50,0.02,0.05,0.50,0.90,1.00,0.00,0.00,1.00]


for y_true,y_pred in zip(valid_target, valid_preds):
        try:
            print(binary_cross_entropy(y_true,y_pred))
        except (TypeError,ValueError) as e:
            print(e)
            

for y_true,y_pred in zip(invalid_targets, invalid_predictions):
        try:
            print(binary_cross_entropy(y_true,y_pred))
        except (TypeError,ValueError) as e:
            print(e)
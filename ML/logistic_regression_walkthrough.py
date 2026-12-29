import math
from sigmoid_fn import sigmoid


def get_linear_output(w: int | float, x: list[int | float], b: int | float)-> list[float|int]:
    my_list = []
    for i in x:
        z = w * i + b
        my_list.append(z)
    return my_list



def binary_cross_entropy(y_true: list[int], y_prediction: list[float]):
    my_list = []
    if not len(y_true) == len(y_prediction):
        raise ValueError('Y true and Y pred must be of the same length')
    for true,pred in zip(y_true,y_prediction):
        if not isinstance(true,int) or isinstance(true,bool):
            raise TypeError('Y true must be an integer')
        if true < 0 or true > 1:
            raise ValueError('Y true must be a 0 or 1')
        
        if not isinstance(pred,(int,float)) or isinstance(pred,bool):
            raise TypeError('Predicted value must be an integer or float')
        if not math.isfinite(pred):
            raise ValueError('Predicted value must be a finite value')
        if pred >= 1 or pred <= 0:
            raise ValueError('Predicted value must be between 0 and 1')
        loss = -(true * math.log(pred) + (1-true)*math.log(1 - pred))
        my_list.append(loss)
    average_loss = sum(my_list)/len(y_true)
    return my_list,average_loss
    
def weight_gradient(y_true: list[int], y_preds: list[float| int], x_list: list[int | float]):
    my_list = []
    if not len(y_true) == len(y_preds) == len(x_list):
        raise ValueError('Y true, Y pred and list of x must be of the same length')
    for true,pred,x in zip(y_true,y_preds,x_list):
        grads = (pred - true)* x
        my_list.append(grads)
    avg_grads = sum(my_list) / len(y_true)
    return my_list,avg_grads


def bias_gradient(y_true: list[int], y_preds: list[int | float])-> tuple:
    my_list = []
    if not len(y_true) == len(y_preds):
        raise ValueError('Y true and Y pred must be of the same length')
    for true,pred in zip(y_true,y_preds):
        grads = pred - true
        my_list.append(grads)
    avg_grads = sum(my_list) / len(y_true)
    return my_list,avg_grads    


def gradient_descent(old_value: int | float,lr: float,gradient:int | float)-> float| int:
    return old_value - (lr * gradient)


def train_one_step(x, weight,bias,y_true,learning_rate):
    if not len(y_true) == len(x):
        raise ValueError('Y true and X must be of the same length')
    # foward pass 
    linear_outputs = get_linear_output(weight,x,bias)
    preds = sigmoid(linear_outputs)
    
    # measure prediction loss
    losses,avg_loss = binary_cross_entropy(y_true,preds)

    # Calculate the gradients 
    weight_grads, avg_weight_grad = weight_gradient(y_true,preds,x)
    bias_grads, avg_bias_grad = bias_gradient(y_true,preds)
    
    # Update the parameters
    new_w = gradient_descent(weight,learning_rate,avg_weight_grad)
    new_b = gradient_descent(bias,learning_rate,avg_bias_grad)
    
    return new_w,new_b,avg_loss,preds


    
import math


X = [1, 2, 3, 4, 5, 6, 7, 8]
y_true = [0, 0, 0, 1, 1, 1, 1, 1]
w = 0.0
b = 0.0
learning_rate = 0.01
Epochs = 100
loss_history = []


def get_linear_output(w: int | float, x: list[int | float], b: int | float)-> list[float|int]:
    my_list = []
    for i in x:
        z = w * i + b
        my_list.append(z)
    return my_list

linear_out = get_linear_output(w,X,b)

def sigmoid_fn(list_of_z: list[int | float]):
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
    preds = sigmoid_fn(linear_outputs)
    
    # measure prediction loss
    losses,avg_loss = binary_cross_entropy(y_true,preds)

    # Calculate the gradients 
    weight_grads, avg_weight_grad = weight_gradient(y_true,preds,x)
    bias_grads, avg_bias_grad = bias_gradient(y_true,preds)
    
    # Update the parameters
    new_w = gradient_descent(weight,learning_rate,avg_weight_grad)
    new_b = gradient_descent(bias,learning_rate,avg_bias_grad)
    
    return new_w,new_b,avg_loss,preds



predictions = sigmoid_fn(linear_out)
    
# print(binary_cross_entropy(y_true, predictions))

test_cases = [
    ("Untrained / flat baseline", X, 0.0, 0.0),
    ("Boundary at x = 3.5 (matches y_true)", X, 1.5, -5.25),
    ("Too confident / sharp step", X, 8.0, -28.0),
    ("Shifted right (boundary at x = 6.5)", X, 1.5, -9.75),
    ("Flipped / inverted relationship", X, -1.5, 5.25),
    # ("Overflow stress test (extreme z)", [-1000, -50, 0, 50, 1000], 1.0, 0.0),
]

for name, x_vals, w_val, b_val in test_cases:
    for epoch in range(Epochs):
        new_weight,new_bias,average_loss,predictions = train_one_step(x_vals,w_val,b_val,y_true,0.01)
        w_val = new_weight
        b_val = new_bias
        loss_history.append(average_loss)
        if (epoch + 1) in [10,20,50,100]:
            print(f'Epoch:{epoch + 1} - Loss: {average_loss:.6f} - Prediction: {predictions}')
import math
from logistic_regression_walkthrough import train_one_step

X = [1, 2, 3, 4, 5, 6, 7, 8]
y_true = [0, 0, 0, 1, 1, 1, 1, 1]
w = 0.0
b = 0.0
learning_rate = 0.01
Epochs = 100
loss_history = []



def classify_predictions(probabilities: list[float],threshold: float = 0.5) -> list[int]:
    predictions = []
    for prob in probabilities:
        if prob > 1 or prob < 0 or threshold > 1 or threshold < 0:
            raise ValueError('Value must be within 0 and 1.')
        elif not isinstance(prob,(int,float)) or isinstance(prob,bool):
            raise TypeError('Probability must be an integer or float')
        elif not math.isfinite(prob):
            raise ValueError('Probability must be a finite value')
        prediction = 1 if prob >= threshold else 0
        predictions.append(prediction)
    return predictions


def confusion_matrix(y_true: list[int],y_pred: list[int])-> dict:
    tp = 0
    tn = 0
    fp = 0
    fn = 0
    if len(y_true) != len(y_pred):
        raise ValueError('Y true and Y pred must be of the same length')
    elif len(y_true) == 0:
        raise ValueError('List cannot be empty')
    for true,pred in zip(y_true,y_pred):
        if not isinstance(true,(int)) or isinstance(true,bool):
            raise TypeError('Y true must be an integer')
        elif not isinstance(pred,(int)) or isinstance(pred,bool):
            raise TypeError('Y pred must be an integer')
        elif true not in (1,0) or pred not in (1,0):
            raise ValueError('Value must be 1 or 0')
        if true == pred:
            if pred == 1:
                tp += 1
            else:
                tn += 1
        else:
            if pred == 1:
                fp += 1
            else:
                fn += 1
    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn
    }    
    
def validate_confusion_matrix(confusion_matrix: dict):
    required_keys = {"TP", "TN", "FP", "FN"}
    if not isinstance(confusion_matrix,dict):
        raise TypeError('The confusion matrix needs to be a dictionary.')
    elif confusion_matrix.keys() != required_keys:
        raise ValueError('Confusion matrix must contain exactly TP, TN, FP and FN')
    for value in confusion_matrix.values():
        if not isinstance(value,int) or isinstance(value,bool):
            raise TypeError('Confusion matrix values must be integers')
        elif value < 0:
            raise ValueError('Confusion matrix value must be a non negative integer')



def accuracy(tp: int,tn: int,fp: int,fn: int):
    total = tp + tn + fp + fn
    return (tp + tn) / (total) if total else None

def precision(tp: int, pred_positives: int | None):
    return (tp)  / (pred_positives) if pred_positives else None

def recall(tp: int, actual_positives: int | None):
    return tp / (actual_positives) if actual_positives else None
    
def f1_score(precision: float | None,recall: float | None)-> float | None:
    if precision is None or recall is None:
            return None
    elif precision + recall == 0:
            return 0
    else:
        return 2 * (precision * recall) / (precision + recall)

def calculate_tpr_fpr(confusion_matrix: dict) -> dict:
    validate_confusion_matrix(confusion_matrix)
    actual_positives = confusion_matrix['TP'] + confusion_matrix['FN']
    actual_negatives = confusion_matrix['FP'] + confusion_matrix['TN']
    tpr = confusion_matrix['TP'] / actual_positives if actual_positives else None
    fpr = confusion_matrix['FP'] / actual_negatives if actual_negatives else None
    
    return {'TPR':tpr, 'FPR': fpr}


def classification_metrics(confusion_matrix: dict) -> dict:
    validate_confusion_matrix(confusion_matrix)
    tp = confusion_matrix['TP']
    tn = confusion_matrix['TN']
    fp = confusion_matrix['FP']
    fn = confusion_matrix['FN']
    pred_positives = tp + fp
    actual_positives = tp + fn
    
    acc = accuracy(tp,tn,fp,fn)
    prec = precision(tp, pred_positives)
    rec = recall(tp,actual_positives)
    f1_s = f1_score(prec,rec) 
    rates = calculate_tpr_fpr(confusion_matrix)
    return {'Accuracy':acc,'Precision':prec,'Recall':rec, 'F1 Score': f1_s,'TPR': rates['TPR'],'FPR': rates['FPR']}


test_cases = [
    ("Untrained / flat baseline", X, 0.0, 0.0),
    ("Boundary at x = 3.5 (matches y_true)", X, 1.5, -5.25),
    ("Too confident / sharp step", X, 8.0, -28.0),
    ("Shifted right (boundary at x = 6.5)", X, 1.5, -9.75),
    ("Flipped / inverted relationship", X, -1.5, 5.25),
    # ("Overflow stress test (extreme z)", [-1000, -50, 0, 50, 1000], 1.0, 0.0),
]

# for name, x_vals, w_val, b_val in test_cases:
#     for epoch in range(Epochs):
#         new_weight,new_bias,average_loss,probabilities = train_one_step(x_vals,w_val,b_val,y_true,0.01)
#         w_val = new_weight
#         b_val = new_bias
#         loss_history.append(average_loss)
#         # if (epoch + 1) in [10,20,50,100]:
#         #     print(f'Epoch:{epoch + 1} - Loss: {average_loss:.6f} - Probability Prediction: {probabilities}')
            
#     predictions = classify_predictions(probabilities)
#     confusion_mat = confusion_matrix(y_true,predictions)
#     metrics = classification_metrics(confusion_mat)
#     print(metrics)

# 1. Realistic imbalanced dataset: 12 patients, only 3 actual positives (1)
#    Values represent risk scores (e.g., biomarker levels)
X_risk = [1.1, 1.8, 2.2, 2.9, 3.4, 3.8, 4.2, 4.9, 5.5, 6.2, 7.1, 8.4]
y_risk = [0,   0,   0,   0,   1,   0,   0,   1,   0,   1,   1,   1]

# Notice the overlap around 3.4 - 5.5:
# - Patient at 3.4 is positive (1), while 3.8, 4.2, 5.5 are negative (0)
# - Patient at 8.4 is positive (1)

# 2. Evaluate a trained/fixed probability curve across thresholds (NO training loop inside)
#    Simulate probabilities from a logistic model with some uncertainty
probs_risk = [0.05, 0.10, 0.16, 0.28, 0.38, 0.46, 0.54, 0.68, 0.77, 0.86, 0.93, 0.98]

print("=== Threshold Sweep on Overlapping / Imbalanced Data ===")
for thresh in [0.20, 0.35, 0.50, 0.70, 0.85]:
    preds = classify_predictions(probs_risk, threshold=thresh)
    cm = confusion_matrix(y_risk, preds)
    m = classification_metrics(cm)
    print(
        f"Predictions: {preds}"
        f"thresh={thresh:.2f} | CM={cm} | "
        f"P={m['Precision']:.2f} R={m['Recall']:.2f} "
        f"TPR={m['TPR']:.2f} FPR={m['FPR']:.2f} F1={m['F1 Score']:.2f}"
    )
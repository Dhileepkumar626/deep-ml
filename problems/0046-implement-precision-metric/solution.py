import numpy as np

def precision(y_true, y_pred):
    tp = tn = fp = fn = 0
    # Your code here
    for y_true, y_pred in zip(y_true, y_pred):
        if y_true == 1 and y_pred == 1:
            tp +=1
        elif y_true == 0 and y_pred == 0:
            tn +=1
        elif y_true == 0 and y_pred == 1:
            fp +=1
        elif y_true == 1 and y_pred == 0:
            fn +=1
    return tp / (tp + fp) if (tp + fp) > 0 else 0.0

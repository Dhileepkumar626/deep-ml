
import numpy as np

def rmse(y_true, y_pred):
    # for a,b in zip(y_pred, y_true):
    if y_true.shape != y_pred.shape:
        raise ValueError("y_true and y_pred must have the same shape.")
    if y_true.size ==0 or y_pred.size == 0:
        raise ValueError("input array shouldn't be empty")
        
    mse_res = np.mean((y_true - y_pred)**2)
    rmse_res = np.sqrt(mse_res)
    return round(rmse_res,3)

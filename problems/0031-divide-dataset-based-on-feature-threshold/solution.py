import numpy as np

def divide_on_feature(X, feature_i, threshold):
    # Your code here
    yes = []
    no = []
    for x in X:
        if x[feature_i] >= threshold:
            yes.append(x)
        else:
            no.append(x)

    return [np.array(yes), np.array(no)] 
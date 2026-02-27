import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report
from sklearn import metrics
from sklearn import tree
import pickle



def load_model1(model_path1):
    model1 = pickle.load(open(model_path1, 'rb'))
    return model1

def predict1(data1, model1):
    data1 = pd.DataFrame(data1, columns=['N', 'P','K','temperature', 'humidity', 'ph', 'rainfall'])
    prediction1 = model1.predict(data1)
    return prediction1
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report
from sklearn import metrics
from sklearn import tree
import pickle
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OneHotEncoder



def load_dataset2(data_path2):
    df2=pd.read_csv(data_path2)
    return df2

def load_model2(model_path2):
    model2 = pickle.load(open(model_path2, 'rb'))
    return model2

def preprocess_dataset2(df2):
    columns_dtypes_dict = df2.columns.to_series().groupby(df2.dtypes).groups
    columns_dtypes_dict = {k.name: list(v) for k, v in columns_dtypes_dict.items()}
    numerical_columns = columns_dtypes_dict["int64"]
    categorical_columns = columns_dtypes_dict["object"]
    categorical_columns.remove("Fertilizer Name")
    LE = LabelEncoder()
    OHE = OneHotEncoder(sparse = False, drop = 'first')
    for col in categorical_columns:
        
        encoded_col = OHE.fit_transform(df2[[col]].values.reshape(-1, 1))
        new_col_names = [f"{class_}" for class_ in OHE.get_feature_names_out([col])]
        encoded_data = pd.DataFrame(encoded_col, columns = new_col_names, index = df2.index)
        df2= pd.concat([df2, encoded_data], axis=1)
        df2= df2.drop(columns = [col]) 

    df2["Fertilizer Name"] = df2[["Fertilizer Name"]].apply(LE.fit_transform)
    fertilizer_name = df2['Fertilizer Name']
    df2.pop("Fertilizer Name")
    df2["Fertilizer Name"] = fertilizer_name
    return LE, OHE, df2



    

# def predict(data, model):
#     data = pd.DataFrame(data, columns=['N', 'P','K','temperature', 'humidity', 'ph', 'rainfall'])
#     prediction = model.predict(data)
#     return prediction

def predict2(LE, data2, model2):
    data2 = pd.DataFrame(data2, columns=['Temparature', 'Humidity ', 'Moisture', 'Nitrogen', 'Potassium',
       'Phosphorous', 'Soil Type_Clayey', 'Soil Type_Loamy', 'Soil Type_Red',
       'Soil Type_Sandy', 'Crop Type_Cotton', 'Crop Type_Ground Nuts',
       'Crop Type_Maize', 'Crop Type_Millets', 'Crop Type_Oil seeds',
       'Crop Type_Paddy', 'Crop Type_Pulses', 'Crop Type_Sugarcane',
       'Crop Type_Tobacco', 'Crop Type_Wheat'])
    prediction2 = model2.predict(data2)
    prediction2=LE.inverse_transform(prediction2)[0]
    return prediction2
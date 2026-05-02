import pandas as pd 

def analyze_df(df):
    report={}
    report["shape"]={"rows":df.shape[0],"columns":df.shape[1]}
    report["columns"]=df.columns.tolist()
    report["missing_values"]=df.isnull().sum().to_dict()
    report["dtypes"]=df.dtypes.astype(str).to_dict()
    report["duplicates"]=int(df.duplicated().sum())
    report["numeric_summary"]=df.describe().to_dict()
    report["sample_data"] = df.sample(min(10, len(df))).to_dict()
    return report
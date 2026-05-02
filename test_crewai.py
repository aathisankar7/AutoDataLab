from analyzer import analyze_df
import pandas as pd
data={"age":[22,33,44],"salary":[10000,20000,30000]}
df=pd.DataFrame(data)
print(analyze_df(df))
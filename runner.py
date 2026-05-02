import matplotlib
matplotlib.use("Agg") 

import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")

with open("generated_code.py", "r") as f:
    code = f.read()

try:
    exec(code)
    print("SUCCESS")
    print(df.head())
except Exception as e:
    print("ERROR:", str(e))

with open("viz_code.py", "r") as f:
    viz_code = f.read()

try:
    exec(viz_code)
    plt.savefig("output.png") 
    plt.close() 
    print("VISUALIZATION SUCCESS")
except Exception as e:
    print("VISUALIZATION ERROR:", str(e))
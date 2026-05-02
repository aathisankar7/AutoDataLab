import pandas as pd 
from analyzer import analyze_df
from crewai import Crew
from tasks import create_task
from agents import data_analyzer, cleaning_agent, viz_agent, insight_agent
data = {
    "age": [22, None, 44, 44],
    "salary": [10000, 20000, None, 20000]
}

df = pd.DataFrame(data)
summary = analyze_df(df)
agents = [data_analyzer, cleaning_agent, viz_agent, insight_agent]
tasks = create_task(summary, agents)
crew = Crew(
    agents=agents,
    tasks=tasks,
    verbose=True
)
results = crew.kickoff()
df.to_csv("data.csv", index=False)
cleaning_code = results.tasks_output[1].raw
with open("generated_code.py", "w") as f:
    f.write(cleaning_code)
viz_code = results.tasks_output[2].raw
with open("viz_code.py", "w") as f:
    f.write(viz_code)
print("\n GENERATED CODE \n")
import subprocess
import os
print("running in docker")

docker_result = subprocess.run(
    [
        "docker", "run", "--rm",
        "-v", f"{os.getcwd()}/data.csv:/app/data.csv",
        "-v", f"{os.getcwd()}/generated_code.py:/app/generated_code.py",
        "-v", f"{os.getcwd()}/viz_code.py:/app/viz_code.py",
        "-v", f"{os.getcwd()}/output.png:/app/output.png",   # 🔥 ADD THIS
        "ai-executor"
    ],
    capture_output=True,
    text=True
)
print(docker_result.stdout)
print("\n=== CLEANING CODE ===\n")
print(cleaning_code)

print("\n=== VIZ CODE ===\n")
print(viz_code)
from crewai import Agent
llm="ollama/llama3.1:8b"
data_analyzer=Agent(
    role="senior data analyzer",
    goal="understand the dataset",
    backstory="expert in analyzing dataset",
    llm=llm,
    verbose=True
)
cleaning_agent=Agent(
    role="Data cleaner",
    goal="clean the dataset",
    backstory="exper in data cleaning",
    llm=llm,
    verbose=True
)
viz_agent=Agent(
    role="visualization expert",
    goal="create visualizations",
    backstory="expert in data visualization",
    llm=llm,
    verbose=True
)
insight_agent = Agent(
    role="Business Analyst",
    goal="Generate insights",
    backstory="Finds patterns in data",
    llm=llm,
    verbose=True)
from crewai import Task
def create_task(summary,agents):
    data_analyzer,cleaning_agent,viz_agent,insight_agent=agents
    task1=Task(description=f""" Dataset summary:
        {summary}

        Explain dataset type and key features
        """,agent=data_analyzer,expected_output="summary of dataset")
        
    task2 = Task(
        description=f"""
        Dataset:
        {summary}

        Write pandas code to clean data

        Rules:
        - use df
        - no imports
        - only code
        """,
        expected_output="Cleaning code",
        agent=cleaning_agent
    )

    task3 = Task(
        description=f"""
        Dataset:
        {summary}

        Write matplotlib code for charts

        Rules:
        - use df
        - no imports
        - only code
        """,
        expected_output="Visualization code",
        agent=viz_agent
    )

    task4 = Task(
        description=f"""
        Dataset:
        {summary}

        Generate insights
        """,
        expected_output="Insights",
        agent=insight_agent
    )

    return [task1, task2, task3, task4]
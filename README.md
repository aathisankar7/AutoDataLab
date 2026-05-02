# CSV AI Analyzer: Multi-Agent Data Science Workflow

An automated data analysis pipeline powered by **CrewAI** that cleans data, generates insights, and creates visualizations using a secure Docker-based execution environment.

## How it Works
1.  **Exploratory Data Analysis (EDA)**: The script performs an initial analysis of your DataFrame.
2.  **Multi-Agent Collaboration**:
    *   **Data Analyzer**: Identifies patterns and issues in the data.
    *   **Cleaning Agent**: Generates Python code to handle missing values and inconsistencies.
    *   **Visualization Agent**: Generates code for professional charts and graphs.
    *   **Insight Agent**: Interprets the results and provides business value.
3.  **Secure Execution**: The generated code is executed inside a **Docker container** to ensure safety and isolation.
4.  **Outputs**: Produces a cleaned dataset (`data.csv`) and visual charts (`output.png`).

## Features
- **CrewAI Integration**: Orchestrates specialized agents for a complete data science workflow.
- **Dockerized Runner**: Safely executes AI-generated code.
- **Automatic Code Generation**: Saves generated logic into `generated_code.py` and `viz_code.py`.

## Prerequisites
- **Python 3.11+**
- **Docker**: Installed and running.
- **API Keys**: Requires access to an LLM (e.g., OpenAI or Groq) configured in your environment.

## Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd csv_ai_analyzer
   ```

2. **Build the Docker Executor**:
   ```bash
   docker build -t ai-executor .
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Analyzer**:
   ```bash
   python main.py
   ```

## Project Structure
- `main.py`: Entry point for the CrewAI workflow and Docker runner.
- `agents.py`: Defines the specialized AI agents.
- `tasks.py`: Defines the goals for each agent.
- `Dockerfile`: Configuration for the secure execution environment.
- `output.png/`: Directory for visualization results (ignored by Git).

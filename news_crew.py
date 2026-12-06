import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Load API keys from .env
load_dotenv()

# Create the web search tool
search = SerperDevTool()

# Researcher Agent
researcher = Agent(
    role="Tech News Researcher",
    goal="Find today's top 3 important technology news stories.",
    backstory="You are a technology news researcher who searches the web and identifies the most relevant and important tech stories from today.",
    tools=[search],
    verbose=True
)

# Writer Agent
writer = Agent(
    role="Tech Newsletter Writer",
    goal="Turn the researcher's findings into a clear and concise 5-line technology newsletter.",
    backstory="You are a professional technology newsletter writer who turns research into short, engaging and easy-to-understand news updates.",
    verbose=True
)

# Research Task
find = Task(
    description=(
        "Search the web and find today's top 3 technology news stories. "
        "For each story, provide the headline and a short explanation of why it matters."
    ),
    expected_output=(
        "Exactly 3 technology news stories. "
        "For each story include the headline and one short explanation."
    ),
    agent=researcher
)

# Writing Task
write = Task(
    description=(
        "Using the research provided by the Researcher, write a technology newsletter. "
        "The output MUST contain exactly 5 separate lines. "
        "Line 1 must be the title: 'Tech in 5 Lines'. "
        "Line 2 must contain only the first technology story. "
        "Line 3 must contain only the second technology story. "
        "Line 4 must contain only the third technology story. "
        "Line 5 must explain why these stories matter. "
        "Do not combine stories. Do not add blank lines. Do not add any text before or after these 5 lines."
    ),
    expected_output=(
        "Exactly 5 lines and nothing else. "
        "Line 1: Tech in 5 Lines. "
        "Line 2: first news story. "
        "Line 3: second news story. "
        "Line 4: third news story. "
        "Line 5: why these stories matter."
    ),
    agent=writer,
    context=[find]
)

# Create the Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=True
)

# Run the Crew
print(crew.kickoff())
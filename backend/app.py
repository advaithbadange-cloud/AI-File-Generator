from crewai import Agent
from crewai_tools import FileReadTool
from crewai import Agent, Task, Crew, Process
from crewai.tools import tool
from crewai import LLM
import os
from dotenv import load_dotenv

file_reader = FileReadTool()

@tool("File Writing tool")
def write_files(filename : str,content : str) -> str:
    "Creates a file and writes content into it"
    with open(filename,"w") as file:
        file.write(content)
    return "File created successfully"

load_dotenv()


llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY")
)

coding_agent = Agent(
    role = "Coding Agent",
    goal = "Generate and manage file according to user requirements",
     backstory="You are an experienced web developer who creates functional websites using HTML and CSS.",
    tools = [file_reader,write_files],
    verbose = True,
    llm = llm
)

coding_task = Task(
    description="Generate a basic portfolio website using HTML and CSS. Save the files.",
    expected_output="Working HTML and CSS files.",
    agent=coding_agent
)

crew = Crew(
    agents=[coding_agent],
    tasks=[coding_task],
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff()

print(result)
import os
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# 1. TELL THE AI YOUR KEYS (Replace 'your_key_here' with your actual keys)
os.environ["OPENAI_API_KEY"] = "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"
os.environ["SERPER_API_KEY"] = "7c8682b3993b6803e89c861b899fe0d7710492a7"

# 2. GIVE THE AI GOOGLE SEARCH POWERS
search_tool = SerperDevTool()

# 3. CREATE THE RESEARCHER (The "Finder")
researcher = Agent(
  role='Tech Researcher',
  goal='Find the latest news about {topic}',
  backstory='You are an expert at finding the most important tech news.',
  tools=[search_tool],
  verbose=True # This lets you see the AI "thinking" in the terminal
)

# 4. CREATE THE WRITER (The "Saver")
writer = Agent(
  role='Tech Writer',
  goal='Write a clear summary of the research and save it.',
  backstory='You take complex info and make it easy to read.',
  verbose=True
)

# 5. DEFINE THE JOBS (Tasks)
task1 = Task(
  description='Search for the 3 biggest updates in {topic} this year.',
  expected_output='A list of 3 key facts.',
  agent=researcher
)

task2 = Task(
  description='Summarize the facts and save them to a file.',
  expected_output='A final report saved to a file.',
  agent=writer,
  output_file='knowledge_repo/latest_report.md' # This creates the file!
)

# 6. PUT THEM TO WORK
my_crew = Crew(
  agents=[researcher, writer],
  tasks=[task1, task2],
  process=Process.sequential
)

# Ask the user what they want to know
user_input = input("What technology do you want to research? ")
my_crew.kickoff(inputs={'topic': user_input})

print("Done! Check the 'knowledge_repo' folder for your report.")
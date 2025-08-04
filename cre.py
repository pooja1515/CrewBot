from  crewai import Crew,Process
from agents import blog_researcher, blog_writer
from  tasks import research_task,write_task

#formin the tech-focused crew with  some enhanced configurations
crew=Crew(
    agents=[blog_researcher,blog_writer],
    tasks=[research_task,write_task],
    process=Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    chare_crew=True
)
#start the task  execution  process with  enhanced feedback
result=crew.kick_off(input={"topic": 'AI VS ML VS DL VS Data Science'})
print(result)
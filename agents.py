from crewai import Agent
from tools import tool
import os
from load_dotenv import load_dotenv

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MOEDL_NAME"]="gpt-4-0125-preview"




#create a senior  blog content researcher
 
blog_researcher=Agent(
    role='Blog Researcher From Youtube Videos',
    goal='grt tje relavant video  content for the topic{topic} from yt channels.',
    verbose=True,
    memory=True,
    backstory=(
        " Expert in understanding videos in  AI Data Science,anchine learning and GENAI and providing suggestions."

    ),
    tools=['yt_tools'],
    llm=llm,
    allow_delegation=True,
 )

## creating a senoir vlog writer agent with yt tool

blog_writer=Agent(
    role='Senior Vlog Writer',
    goal='create a high quality vlog about the topic{topic} using yt.',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in  AI Data Science,anchine learning and GENAI and providing suggestions."

    ),
    tools=['yt_tools'],
    allow_delegation=False,
    llm=llm,
)

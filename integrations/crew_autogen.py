"""Use actual framework runtimes, offline model fixtures; live requires explicit model/key."""
import os,asyncio
os.environ.setdefault('CREWAI_TRACING_ENABLED','false')
os.environ.setdefault('OTEL_SDK_DISABLED','true')
os.environ.setdefault('CREWAI_DISABLE_TELEMETRY','true')
from crewai import Agent,Task,Crew,Process,LLM
try:from crewai import BaseLLM
except ImportError:from crewai.llms.base_llm import BaseLLM

class OfflineLLM(BaseLLM):
    def __init__(self):super().__init__(model='fixture',temperature=0);self.calls=0
    def call(self,messages,tools=None,callbacks=None,available_functions=None,**kwargs):
        self.calls+=1;return 'Final Answer: Synthetic evidence report.'
    def supports_function_calling(self):return False
    def get_context_window_size(self):return 4096

def crew_run(live=False):
    model=LLM(model=os.environ['MODEL'],temperature=0) if live else OfflineLLM()
    researcher=Agent(role='Researcher',goal='Find supplied evidence',backstory='Careful about evidence',llm=model,allow_delegation=False,verbose=False,max_iter=3)
    writer=Agent(role='Writer',goal='Write a short report',backstory='Cites supplied evidence',llm=model,allow_delegation=False,verbose=False,max_iter=3)
    a=Task(description='Summarize fixture: refunds within seven days.',expected_output='Evidence note',agent=researcher)
    b=Task(description='Write from research note only.',expected_output='Short report',agent=writer,context=[a])
    result=Crew(agents=[researcher,writer],tasks=[a,b],process=Process.sequential,verbose=False,memory=False).kickoff()
    return str(result)

async def autogen_run(live=False):
    from autogen_agentchat.agents import AssistantAgent
    from autogen_agentchat.teams import RoundRobinGroupChat
    from autogen_agentchat.conditions import MaxMessageTermination
    from autogen_ext.models.replay import ReplayChatCompletionClient
    if live:
        from autogen_ext.models.openai import OpenAIChatCompletionClient
        client=OpenAIChatCompletionClient(model=os.environ['AUTOGEN_MODEL'])
    else:client=ReplayChatCompletionClient(['Fixture pro argument.','Fixture con argument.','Fixture verdict: insufficient.'])
    agents=[AssistantAgent(n,model_client=client,system_message=f'{n}: use supplied evidence only') for n in ['pro','con','judge']]
    team=RoundRobinGroupChat(agents,termination_condition=MaxMessageTermination(4))
    try:return await team.run(task='Assess fixture claim; abstain unless evidence sufficient.')
    finally:await client.close()
if __name__=='__main__':
    print(crew_run());print(asyncio.run(autogen_run()).messages[-1].content)

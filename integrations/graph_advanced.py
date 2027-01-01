"""Actual LangGraph Send/Command/SQLite checkpoint/HITL; deterministic workers."""
import operator, sqlite3
from typing import Annotated,TypedDict,Literal
from langgraph.graph import StateGraph,START,END
from langgraph.types import Send,Command,interrupt
from langgraph.checkpoint.sqlite import SqliteSaver
from ngay4 import merge_results

class State(TypedDict,total=False):
    topic:str
    tasks:list[str]
    evidence:Annotated[dict[str,str],merge_results]
    draft:str
    steps:int
    approved:bool
    status:str

class WorkerState(TypedDict):task:str

def build_graph(checkpointer=None):
    def plan(s):
        if not s['topic'].strip():raise ValueError('empty topic')
        return {'tasks':['definition','limitations','evaluation'],'steps':1}
    def fanout(s): return [Send('worker',{'task':t}) for t in s['tasks']]
    def worker(s:WorkerState):return {'evidence':{s['task']:f'Fixture evidence: {s["task"]}'}}
    def synth(s):
        if set(s['evidence'])!=set(s['tasks']):raise ValueError('incomplete fan-in')
        return {'draft':'\n'.join(s['evidence'][k] for k in s['tasks']),'steps':2}
    def approval(s):
        decision=interrupt({'draft':s['draft'],'required':'boolean approval from verified operator'})
        return {'approved':decision is True, 'status':'approved_demo' if decision is True else 'rejected'}
    g=StateGraph(State);g.add_node('plan',plan);g.add_node('worker',worker);g.add_node('synth',synth);g.add_node('approval',approval)
    g.add_edge(START,'plan');g.add_conditional_edges('plan',fanout,['worker']);g.add_edge('worker','synth');g.add_edge('synth','approval');g.add_edge('approval',END)
    return g.compile(checkpointer=checkpointer)

def resume_demo(path,owner,run_id,approval):
    config={'configurable':{'thread_id':f'{owner}:{run_id}'},'recursion_limit':12,'max_concurrency':3}
    # owner must be authenticated by caller in a real application.
    with SqliteSaver.from_conn_string(str(path)) as cp:
        g=build_graph(cp);initial=g.invoke({'topic':'Agents','evidence':{}},config)
        assert '__interrupt__' in initial
    with SqliteSaver.from_conn_string(str(path)) as cp:
        g=build_graph(cp); final=g.invoke(Command(resume=approval),config)
    return initial,final

class SupervisorState(TypedDict,total=False):
    goal:str
    steps:int
    plan:str
    outcome:str
    status:str

def build_supervisor():
    def supervisor(s)->Command[Literal['planner','worker','finish']]:
        n=s.get('steps',0)
        if n>=4:return Command(update={'status':'budget_exceeded'},goto='finish')
        if not s.get('plan'):return Command(update={'steps':n+1},goto='planner')
        if not s.get('outcome'):return Command(update={'steps':n+1},goto='worker')
        return Command(update={'status':'done'},goto='finish')
    def planner(s):return {'plan':'fixture plan: '+s['goal']}
    def worker(s):return {'outcome':'fixture result'}
    g=StateGraph(SupervisorState)
    g.add_node('supervisor',supervisor);g.add_node('planner',planner);g.add_node('worker',worker);g.add_node('finish',lambda s:{})
    g.add_edge(START,'supervisor');g.add_edge('planner','supervisor');g.add_edge('worker','supervisor');g.add_edge('finish',END)
    return g.compile()

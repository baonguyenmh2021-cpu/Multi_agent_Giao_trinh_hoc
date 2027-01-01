import json,os,asyncio,sqlite3
import pytest
from conftest import tool
from llm import request_scope,usage_snapshot

def test_b01_litellm_real_sdk_mock(script):
    import litellm
    from bai1 import run
    # Actual LiteLLM SDK mock path; no network/model inference.
    resp=litellm.completion(model='gpt-4o-mini',messages=[{'role':'user','content':'Hi'}],mock_response='SDK test')
    assert resp.choices[0].message.content=='SDK test'
    with request_scope(script('agent')) as usage:
        assert run()=='agent' and usage['prompt']==10 and usage['completion']==4
    assert usage_snapshot()['prompt']==0

def test_b02_strict_json_retry(script):
    from bai2 import extract_job
    with request_scope(script('{"title":"x","company":null,"skills":[],"years_exp":"2"}','{"title":"x","company":null,"skills":[],"years_exp":2}')):
        assert extract_job('jd').years_exp==2
    with request_scope(script('[]')):
        with pytest.raises(ValueError):extract_job('bad',0)

def test_b03_tool_roundtrip(script):
    from bai3 import TOOLS,FUNCS
    from agent import run_agent
    p=script(tool('get_weather','{"city":"Hà Nội"}'),'fixture')
    with request_scope(p):assert run_agent('weather',TOOLS,FUNCS)=='fixture'
    assert 'Dữ liệu giả' in p.calls[1]['messages'][-1]['content']
    p=script(tool('unknown','not-json'),'denied')
    with request_scope(p):assert run_agent('x',TOOLS,FUNCS)=='denied'
    assert 'not allowed' in p.calls[1]['messages'][-1]['content']

def test_b04_bounded_agent(script):
    from agent import run_agent
    p=script(tool('x','{}'),tool('x','{}','c2'))
    with request_scope(p):assert run_agent('q',[],{'x':lambda:1},max_steps=2)=='Stopped: step budget'
    assert len(p.calls)==2

def test_b05_memory_current_and_persist(tmp_path,script):
    from bai5 import load_memory,save_memory,answer,trim
    f=tmp_path/'memory.json';assert load_memory(f)==[];save_memory(f,['Python']);assert load_memory(f)==['Python']
    p=script('ok');h=[{'role':'system','content':'memory data'}]
    with request_scope(p):assert answer('q',['Python'],h)=='ok'
    assert 'Python' in p.calls[0]['messages'][-1]['content'] and trim(h,0)==h

def test_b06_retrieve_tfidf_and_empty(script):
    from rag import Retriever,DEFAULT_DOCS,chunk
    r=Retriever(DEFAULT_DOCS);assert 'Refund' in r.retrieve('refund')[0]; assert r.retrieve('xxyyzz')==[]
    with request_scope(script()):assert 'Không đủ' in r.answer('xxyyzz')
    with pytest.raises(ValueError):Retriever([])
    assert chunk('a b c',2)==['a b','c']
    # injected vector backend path, dimensions/zero norm
    e=lambda xs:[[1,0] if 'refund' in x.lower() else [0,1] for x in xs]
    assert Retriever(DEFAULT_DOCS,e).retrieve('refund')==[DEFAULT_DOCS[0]]

def test_b07_integrated_rag_agent(script):
    from bai7 import run
    p=script(tool('search_docs','{"query":"refund"}'),'seven days')
    with request_scope(p):assert run('refund',['customer'])=='seven days'
    assert 'seven days' in p.calls[1]['messages'][-1]['content']

def test_b08_langgraph_state_real(script):
    from bai8 import app
    with request_scope(script('outline','article')):assert app.invoke({'topic':'x'})['article']=='article'
    assert 'make_outline' in app.get_graph().draw_mermaid()

def test_b09_langgraph_loop_real(script):
    from bai9 import app
    with request_scope(script('word '*100,'short')):
        r=app.invoke({'topic':'x','tries':0},config={'recursion_limit':10});assert r['tries']==2 and r['verdict']=='OK'
    with request_scope(script('word '*100,'word '*100,'word '*100)):
        r=app.invoke({'topic':'x','tries':0},config={'recursion_limit':10});assert r['tries']==3 and r['verdict']=='INVALID'

def test_b10_langgraph_router_real(script):
    from bai10 import app
    for label,expected in [('billing','billing'),('tech','tech'),('fake','other')]:
        with request_scope(script(label,'answer')):assert app.invoke({'question':'q'})['category']==expected

def test_b11_langgraph_planner_real(script):
    from bai11 import app
    with request_scope(script('{"subtasks":["a","b"]}','e1','e2','report')):assert app.invoke({'goal':'x'})['results']==['e1','e2']
    with request_scope(script('{"subtasks":[]}')):
        with pytest.raises(ValueError):app.invoke({'goal':'x'})

def test_b12_langgraph_critic_real(script):
    from bai12 import app
    init={'task':'x','feedback':'','draft':'','approved':False,'round':0}
    with request_scope(script('draft','{"approved":false,"feedback":"fix"}','draft2','{"approved":true,"feedback":""}')):assert app.invoke(init)['round']==2
    with request_scope(script('draft','{"approved":"false","feedback":"x"}')):
        with pytest.raises(ValueError):app.invoke(init)

def test_b13_single_multi_comparison():
    from benchmarks import compare
    a=[dict(id='a',expected='x',output='x',sec=.1,tokens=2)];b=[dict(id='a',expected='x',output='x',sec=.2,tokens=4)]
    result=compare(a,b);assert result['baseline']['accuracy']==result['multi']['accuracy']==1 and result['multi']['tokens']==4
    with pytest.raises(ValueError):compare(a,[dict(b[0],id='b')])

def test_b14_real_crewai_and_autogen():
    from crew_autogen import crew_run,autogen_run
    assert 'Synthetic' in crew_run()
    result=asyncio.run(autogen_run());assert 'insufficient' in result.messages[-1].content.lower()

def test_b15_jobhunt_state():
    from mini_jobhunt import Fact,run,critic
    facts=[Fact('f1','Python demo',('python',))]
    r=run('Python Docker',facts);assert r['status']=='ready_for_human_review' and len(r['draft'])==1
    assert not critic([{'id':'f1','text':'10 years'}],facts)

def test_b16_evaluation_accuracy_usage(script,tmp_path,monkeypatch):
    import importlib
    ev=importlib.import_module('eval');monkeypatch.chdir(tmp_path)
    with request_scope(script('billing','a','tech','b')) as u:
        rows=ev.evaluate(ev.TESTS);assert all(x['ok'] for x in rows);assert u['prompt']==40
    assert len(json.loads((tmp_path/'eval_results.json').read_text()))==2

def test_b17_judge_schema(script):
    from judge import judge
    with request_scope(script('{"score":4,"reason":"ok"}')):assert judge('q','a','ref')['score']==4
    with request_scope(script('{"score":6,"reason":"bad"}')):
        with pytest.raises(ValueError):judge('q','a','ref')

def test_b18_trace_json_and_otel(tmp_path,monkeypatch):
    from tracer import trace
    from trace_otel import run_local
    monkeypatch.chdir(tmp_path)
    @trace('demo')
    def fail():raise RuntimeError('PRIVATE')
    with pytest.raises(RuntimeError):fail()
    row=json.loads((tmp_path/'trace.jsonl').read_text());assert row['error']=='RuntimeError' and 'PRIVATE' not in str(row)
    monkeypatch.setenv('OTEL_SDK_DISABLED','false')
    spans=run_local();assert {x.name for x in spans}=={'run','retrieve','validate'}

def test_b19_retry_budget(script):
    from reliable import RequestBudget
    import litellm
    # Test retryable provider error and strict accounting of failed attempt.
    e=litellm.Timeout(message='fixture timeout',model='x',llm_provider='openai')
    b=RequestBudget(100);p=script(e,'ok')
    with request_scope(p):assert b.call([{'role':'user','content':'q'}],10,20).choices[0].message.content=='ok'
    assert b.attempts==2 and b.used==30+14
    with request_scope(script()):
        with pytest.raises(RuntimeError):RequestBudget(2).call([],5,5)

def test_b20_fastapi_real_testclient(script):
    from fastapi.testclient import TestClient
    from main import app
    with TestClient(app) as client:
        assert client.post('/ask',json={'question':''}).status_code==422
        # TestClient runs sync endpoint in worker thread; ContextVar propagated.
        with request_scope(script('billing','answer')):
            r=client.post('/ask',json={'question':'q'});assert r.status_code==200 and r.json()['answer']=='answer'

def test_b21_architecture_diagram():
    from pathlib import Path
    from bai8 import app
    p=Path(__file__).parents[1]/'examples'/'diagram.mmd';s=p.read_text();assert 'flowchart' in s and 'Critic' in s
    assert 'make_outline' in app.get_graph().draw_mermaid()

def test_b22_capstone_smoke():
    from mini_jobhunt import Fact,run
    assert run('Docker',[Fact('a','Python',('python',))])['status']=='insufficient_facts'
    assert run('Python',[Fact('a','Python',('python',))],approved=True)['status']=='approved_mock'

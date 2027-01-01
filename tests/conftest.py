import os
# No telemetry or model-cost map download during offline tests.
os.environ['CREWAI_TRACING_ENABLED']='false';os.environ['CREWAI_DISABLE_TELEMETRY']='true';os.environ['OTEL_SDK_DISABLED']='true';os.environ['LITELLM_LOCAL_MODEL_COST_MAP']='True';os.environ['LITELLM_LOG']='ERROR'
import pytest
from litellm import ModelResponse

class Scripted:
    def __init__(self,*responses):self.responses=list(responses);self.calls=[]
    def __call__(self,**kwargs):
        self.calls.append(kwargs)
        if not self.responses:raise AssertionError('unexpected provider call')
        val=self.responses.pop(0)
        if isinstance(val,BaseException):raise val
        message={'role':'assistant','content':val} if isinstance(val,str) or val is None else val
        return ModelResponse(model='fixture',choices=[{'index':0,'finish_reason':'tool_calls' if message.get('tool_calls') else 'stop','message':message}],usage={'prompt_tokens':10,'completion_tokens':4,'total_tokens':14})

def tool(name,args,call_id='c1'):
    return {'role':'assistant','content':None,'tool_calls':[{'id':call_id,'type':'function','function':{'name':name,'arguments':args}}]}

@pytest.fixture
def script():return Scripted

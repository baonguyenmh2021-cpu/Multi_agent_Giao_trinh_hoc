import os
import litellm
from tenacity import retry,stop_after_attempt,wait_exponential,retry_if_exception_type
from llm import chat
RETRYABLE=(litellm.Timeout,litellm.RateLimitError,litellm.APIConnectionError)

class RequestBudget:
    def __init__(self,limit=50_000):
        if limit<=0:raise ValueError('invalid budget')
        self.limit=limit;self.used=0;self.attempts=0
    def reserve(self,tokens):
        if tokens<=0 or self.used+tokens>self.limit:raise RuntimeError('token budget exceeded')
        self.used+=tokens;self.attempts+=1
    def call(self,messages,estimated_input,max_output=512,**kw):
        if estimated_input<0 or max_output<=0:raise ValueError('invalid estimate')
        reserved=estimated_input+max_output
        @retry(retry=retry_if_exception_type(RETRYABLE),stop=stop_after_attempt(3),wait=wait_exponential(multiplier=.1,max=1),reraise=True)
        def attempt(model):
            self.reserve(reserved) # even if timeout/provider usage unknown, reserve conservatively
            response=chat(messages,model=model,max_tokens=max_output,**kw)
            u=getattr(response,'usage',None)
            if u is None or getattr(u,'prompt_tokens',None) is None or getattr(u,'completion_tokens',None) is None:raise RuntimeError('usage unavailable; stop')
            self.used+=int(u.prompt_tokens)+int(u.completion_tokens)-reserved
            if self.used>self.limit:raise RuntimeError('actual budget exceeded')
            return response
        model=kw.pop('model',None) or os.getenv('MODEL')
        try:return attempt(model)
        except RETRYABLE:
            backup=os.getenv('FALLBACK_MODEL')
            if not backup or backup==model:raise
            return attempt(backup)

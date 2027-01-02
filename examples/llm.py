"""LiteLLM adapter. Explicit MODEL for live; no secret or network call at import."""
import os
from contextvars import ContextVar
from contextlib import contextmanager
from litellm import completion
from dotenv import load_dotenv

load_dotenv()

_USAGE = ContextVar('usage', default=None)
_PROVIDER = ContextVar('provider', default=None)

@contextmanager
def request_scope(provider=None):
    usage = {'prompt':0,'completion':0,'unknown_calls':0}
    token = _USAGE.set(usage); ptoken = _PROVIDER.set(provider)
    try: yield usage
    finally: _USAGE.reset(token); _PROVIDER.reset(ptoken)

def usage_snapshot():
    return dict(_USAGE.get() or {'prompt':0,'completion':0,'unknown_calls':0})

def chat(messages, **kw):
    provider = _PROVIDER.get()
    model = kw.pop('model', None) or os.getenv('MODEL')

    if provider is None and not model:
        raise RuntimeError(
            'Set MODEL and provider API key for live calls; '
            'run tests for offline mode.'
        )

    kw.setdefault('timeout', 30)
    kw.setdefault('num_retries', 0)

    resp = (provider or completion)(
        messages=messages,
        model=model or 'mock/test',
        **kw
    )

    if (u := _USAGE.get()) is not None:
        data = getattr(resp, 'usage', None)

        if (
            data is None
            or getattr(data, 'prompt_tokens', None) is None
            or getattr(data, 'completion_tokens', None) is None
        ):
            u['unknown_calls'] += 1
        else:
            u['prompt'] += int(data.prompt_tokens)
            u['completion'] += int(data.completion_tokens)

    return resp

def text(resp):
    value=resp.choices[0].message.content
    if not isinstance(value,str) or not value.strip(): raise ValueError('LLM returned no text')
    return value

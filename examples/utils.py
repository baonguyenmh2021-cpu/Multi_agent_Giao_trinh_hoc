import json, re
from llm import chat, text

def ask(prompt, system=None, **kw):
    messages=([{'role':'system','content':system}] if system else [])+[{'role':'user','content':prompt}]
    return text(chat(messages,**kw))

def parse_json(raw):
    if not isinstance(raw,str): raise ValueError('non-text JSON')
    raw=raw.strip(); fence=re.fullmatch(r'```(?:json)?\s*\n?(.*?)\n?```',raw,re.S|re.I)
    data=json.loads(fence.group(1) if fence else raw)
    if not isinstance(data,dict): raise ValueError('expected JSON object')
    return data

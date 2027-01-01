from pydantic import BaseModel, ConfigDict, Field, ValidationError
from llm import chat
from utils import parse_json

class Job(BaseModel):
    model_config=ConfigDict(strict=True,extra='forbid')
    title:str; company:str|None; skills:list[str]; years_exp:int|None=Field(ge=0)

def extract_job(text, max_retry=2):
    if not 0<=max_retry<=3: raise ValueError('retry out of range')
    messages=[{'role':'system','content':'Extract JSON object: title, company, skills, years_exp. Unknown fields null; skills [] if absent. Do not invent facts.'},{'role':'user','content':text}]
    for _ in range(max_retry+1):
        raw=chat(messages,temperature=0).choices[0].message.content
        try:return Job.model_validate(parse_json(raw))
        except (ValueError,ValidationError):
            messages.extend([{'role':'assistant','content':raw or ''},{'role':'user','content':'Invalid schema. Return a JSON object with correct field types.'}])
    raise ValueError('Could not extract valid JSON')

if __name__=='__main__':print(extract_job('ABC needs Backend Engineer, 2 years Python and Docker.'))

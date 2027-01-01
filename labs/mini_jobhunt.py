"""Mini-project offline: minh họa workflow dựa trên dữ kiện CV, không sinh thành tích giả."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Fact:
    id: str
    text: str
    tags: tuple[str,...]

def parse_jd(text, vocabulary):
    words=set(re.findall(r'\w+', text.casefold()))
    return [skill for skill in vocabulary if skill.casefold() in words]

def select_facts(skills, facts):
    return [f for f in facts if set(skills) & set(f.tags)]

def write_draft(facts):
    return [{'id':f.id,'text':f.text} for f in facts]

def critic(draft, original):
    by_id={f.id:f.text for f in original}
    return all(x.get('id') in by_id and x.get('text')==by_id[x['id']] for x in draft)

def run(jd, facts, approved=False):
    skills=parse_jd(jd,['python','docker','sql','aws'])
    selected=select_facts(skills,facts); draft=write_draft(selected)
    if not selected: return {'status':'insufficient_facts','draft':[]}
    if not critic(draft,facts): return {'status':'rejected','draft':[]}
    return {'status':'ready_for_human_review' if approved is not True else 'approved_mock',
            'skills':skills,'draft':draft}

if __name__=='__main__':
    facts=[Fact('f1','Built a Python prototype.','python'.split()),
           Fact('f2','Used SQL in a demo database.','sql'.split())]
    out=run('We need Python and Docker.',facts)
    assert out['status']=='ready_for_human_review' and len(out['draft'])==1
    assert not critic([{'id':'f1','text':'10 years of Python'}],facts)
    assert run('Docker',facts)['status']=='insufficient_facts'
    assert run('SQL',facts,approved='true')['status']=='ready_for_human_review'
    print(out)
    print('Mini-project mock: 4 kiểm tra đạt. Không gửi ứng tuyển.')

from rag import Retriever,DEFAULT_DOCS
from agent import run_agent

def run(question,memory=None,retriever=None):
    r=retriever or Retriever(DEFAULT_DOCS)
    def search_docs(query:str):
        if not isinstance(query,str):raise ValueError('invalid query')
        return '\n---\n'.join(r.retrieve(query)) or 'No relevant evidence'
    tools=[{'type':'function','function':{'name':'search_docs','description':'Read policy evidence','parameters':{'type':'object','properties':{'query':{'type':'string'}},'required':['query'],'additionalProperties':False}}}]
    return run_agent(question,tools,{'search_docs':search_docs},memory=memory)
if __name__=='__main__':print(run('What is the refund policy?'))

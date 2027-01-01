from agent import run_agent

def get_weather(city:str):
    if not isinstance(city,str) or len(city)>100:raise ValueError('invalid city')
    # Fixture only; never claim live weather.
    return {'Hà Nội':'Dữ liệu giả: 28C','Huế':'Dữ liệu giả: 24C'}.get(city,'No sample data')

TOOLS=[{'type':'function','function':{'name':'get_weather','description':'Read synthetic weather fixture (not live)','parameters':{'type':'object','properties':{'city':{'type':'string'}},'required':['city'],'additionalProperties':False}}}]
FUNCS={'get_weather':get_weather}
if __name__=='__main__':print(run_agent('Dữ liệu thời tiết mẫu Hà Nội?', TOOLS,FUNCS))

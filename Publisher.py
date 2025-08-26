from fastapi import FastAPI
import uvicorn
import random
import DataSet

app = FastAPI()

def get_20_interesting():
    massages = set()
    for category in DataSet.interesting_categories:
        group = DataSet.fetch_20newsgroups(subset='all', categories=[category])
        msg = random.choice(group.data)
        massages.add(msg)
    return massages
def get_20_not_interesting():
    massages = set()
    for category in DataSet.not_interesting_categories:
        group = DataSet.fetch_20newsgroups(subset='all', categories=[category])
        msg = random.choice(group.data)
        massages.add(msg)
    return massages


@app.get('/{param}')
def get_data(param: str):
    data = {}
    if param == 'y':
        data = get_20_interesting()
    elif param == 'n':
        data = get_20_not_interesting()
    return data

if __name__ == '__main__':
    uvicorn.run(app, host='localhost', port=8000)



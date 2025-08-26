from fastapi import FastAPI
import uvicorn
import random
import DataSet

app = FastAPI()

def get_20():
    massages = set()
    for category in DataSet.interesting_categories:
        group = DataSet.fetch_20newsgroups(subset='all', categories=[category])
        msg = random.choice(group.data)
        massages.add(msg)
    for category in DataSet.not_interesting_categories:
        group = DataSet.fetch_20newsgroups(subset='all', categories=[category])
        msg = random.choice(group.data)
        massages.add(msg)
    return massages
get_20()

@app.get('/')
def get_data():
    data = get_20()
    return data

if __name__ == '__main__':
    uvicorn.run(app, host='localhost', port=8000)



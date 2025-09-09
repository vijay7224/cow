import pandas as pd
import joblib
from sklearn.feature_extraction.text import CountVectorizer
cp=CountVectorizer(max_features=5000,stop_words="english")
from sklearn.metrics.pairwise import cosine_similarity
data = pd.read_csv(r"C:\Users\payal\Desktop\dataset.csv",encoding="latin-1")
data["overview"]=data['ORIGIN']+" "+data['AVERAGE WEIGHT']+" "+data['COLOR']+" "+data['AVERAGE HEIGHT']+" "+data['AVERAGE LIFE SPAN']+" "+data['AVERAGE MILK']+" "+data['AVERAGE PRICE']
x= cp.fit_transform(data["overview"].astype(str)).toarray()
simar=cosine_similarity(x)
def recom(animal):
    index=data[data["TITLE"]==animal].index[0]
    d=sorted(list(enumerate(simar[index])),reverse=True,key=lambda x:x[1])[1:6]
    for i in d:
        print(data.iloc[i[0]].TITLE)
        print(data.iloc[i[0]].POSTER)
recom("Jersey")
joblib.dump(data,"data")
joblib.dump(simar,"simar")
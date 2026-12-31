import re, math, json
from collections import Counter, defaultdict
DOCS=[{"id":"d1","title":"ESP32 deep sleep","text":"ESP32 deep sleep cuts current to microamps and wakes on timer or GPIO."},
{"id":"d2","title":"Battery sizing","text":"Battery capacity in milliamp hours divided by average current gives runtime hours."},
{"id":"d3","title":"Solar charging","text":"A solar panel with MPPT charger keeps a lithium battery topped up outdoors."},
{"id":"d4","title":"I2C sensors","text":"I2C sensors share SDA and SCL lines; each device needs a unique address."},
{"id":"d5","title":"LoRa range","text":"LoRa radio trades data rate for long range and low power in sensor networks."}]
def tok(s): return re.findall(r"[a-z0-9]+",s.lower())
class Corpus:
    def __init__(self,docs=DOCS):
        self.docs=docs; self.index=defaultdict(set); self.tf=[]; self.lens=[]
        for i,d in enumerate(docs):
            words=tok(d["title"]+" "+d["text"]); c=Counter(words)
            self.tf.append(c); self.lens.append(len(words))
            for w in c: self.index[w].add(i)
        self.avg=sum(self.lens)/max(1,len(self.lens))
    def idf(self,w):
        n=len(self.docs); df=len(self.index.get(w,[]))
        return math.log(1+(n-df+0.5)/(df+0.5)) if df else 0.0
    def search(self,query,k=3):
        if not query.strip(): raise ValueError("empty query")
        scores={}
        for w in tok(query):
            for i in self.index.get(w,[]):
                f=self.tf[i][w]; dl=self.lens[i]
                scores[i]=scores.get(i,0)+self.idf(w)*(f*2.2)/(f+1.2*(0.25+0.75*dl/self.avg))
        phrase=query.lower()
        for i in scores:
            if phrase in (self.docs[i]["title"]+" "+self.docs[i]["text"]).lower(): scores[i]+=1.5
        ranked=sorted(scores.items(),key=lambda x:-x[1])[:k]
        return [{"id":self.docs[i]["id"],"title":self.docs[i]["title"],"score":round(s,3)} for i,s in ranked]
def run_demo():
    c=Corpus(); return json.dumps({"query":"deep sleep current","hits":c.search("deep sleep current"),
      "audit":["mock corpus: 5 docs","BM25 k1=1.2 b=0.75","no network"]},indent=2)

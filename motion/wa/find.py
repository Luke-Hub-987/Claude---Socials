import json,re,sys
def words(tx): return [w for s in json.load(open(tx)) for w in s['w']]
def norm(t): return re.sub(r"[^a-z0-9']","",t.lower())
def find(tx,phrase,after=0):
    W=words(tx); p=[norm(x) for x in phrase.split()]
    toks=[norm(w[2]) for w in W]
    for i in range(len(W)):
        if W[i][0]<after: continue
        if toks[i:i+len(p)]==p: return W[i][0]
    raise SystemExit(f"not found: {phrase}")
if __name__=='__main__': print(find(sys.argv[1],sys.argv[2]))

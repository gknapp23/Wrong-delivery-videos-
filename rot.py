import sys,json,datetime
L=[l.rstrip("\n") for l in open("cycle.md") if l.strip() and not l.startswith("#")]
n=int(open("cycle_pos.txt").read().strip())
if sys.argv[1]=="next":
    k=int(sys.argv[2]); out=[]
    for i in range(k):
        f,c=L[(n+i)%len(L)].split(" | ",1); out.append(dict(file=f,url="https://raw.githubusercontent.com/gknapp23/Wrong-delivery-videos-/main/videos/"+f,caption=c))
    print(json.dumps(out,ensure_ascii=False,indent=0))
elif sys.argv[1]=="done":  # done file igid
    open("cycle_pos.txt","w").write(f"{n+1}\n")
    open("posted.md","a").write(f"{sys.argv[2]} | IG {sys.argv[3]} | {datetime.datetime.utcnow():%Y-%m-%d %H:%MZ}\n")

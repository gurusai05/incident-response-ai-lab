"""Score retrieval separately from response quality."""
from runbooks import retrieve
queries={
'DB01':['No free connections left in pool','How can I investigate active sessions?'],
'DB02':['Where do I find missing indexes?','The SQL query is slow'],
'NET01':['Hostname resolution failed','Incorrect DNS records'],
'NET02':['Why has TLS expired?','Inspect the renewal process'],
'API01':['503 from the gateway','No healthy backend endpoints'],
'API02':['How to handle 429?','Calls fail with rate exceeded'],
'SYS01':['Running out of disk space','How to inspect inode exhaustion?'],
'SYS02':['Container memory spike','Process killed overnight'],
'DEP01':['Bad configuration after deployment','New release broke settings'],
'DEP02':['Unable to pull image','Registry reports missing tag'],
'JOB01':['Queue keeps growing','Workers cannot handle message volume'],
'JOB02':['No backup yesterday','Where are scheduler logs?']}
if __name__=='__main__':
    ranks=[]
    for expected,questions in queries.items():
        for q in questions:
            ids=[key for key,_ in retrieve(q)]
            ranks.append(ids.index(expected)+1 if expected in ids else 0)
            print(q,expected,ids)
    print('Top 1:',ranks.count(1),'Top 2:',sum(bool(x) for x in ranks),'Total:',len(ranks))

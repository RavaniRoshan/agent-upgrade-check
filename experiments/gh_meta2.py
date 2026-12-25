import json,re,sys,subprocess
def get(url):
    s=subprocess.run(['curl','-sSL','-m','30',url],capture_output=True,check=True).stdout.decode('utf-8','replace')
    m=re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.*?)</script>',s,re.S)
    if not m: return {'url':url,'error':'nojson'}
    d=json.loads(m.group(1)); p=d.get('payload',{})
    # PR layout route
    pr=p.get('pullRequestsLayoutRoute',{})
    if pr:
        return {'url':url,'kind':'pr','number':pr.get('number'),'title':pr.get('title'),'state':pr.get('state'),'merged':bool(pr.get('mergedTime')),'mergedTime':pr.get('mergedTime'),'createdTime':pr.get('createdTime'),'closedTime':pr.get('closedTime'),'author':(pr.get('author') or {}).get('login') if isinstance(pr.get('author'),dict) else pr.get('author')}
    i=p.get('issueViewerRoute',{}).get('data',{}).get('repository',{}).get('issue',{})
    if i:
        return {'url':url,'kind':'issue','number':i.get('number'),'title':i.get('title'),'state':i.get('state'),'createdAt':i.get('createdAt'),'body':(i.get('body') or '')[:300],'linkedPRs':[(n.get('number'),n.get('state')) for n in i.get('linkedPullRequests',{}).get('nodes',[])]}
    return {'url':url,'error':'unknown','keys':list(p.keys())[:10]}
for u in sys.argv[1:]:
    try: print(json.dumps(get(u)))
    except Exception as e: print(json.dumps({'url':u,'error':str(e)}))

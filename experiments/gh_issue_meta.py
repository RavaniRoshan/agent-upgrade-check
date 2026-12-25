import json, re, sys, subprocess, html
def fetch(url):
    out = subprocess.run(['curl','-sSL','-m','30',url], capture_output=True, check=True).stdout.decode('utf-8','replace')
    return out
def meta(url):
    s = fetch(url)
    m = re.search(r'<script type="application/json" data-target="react-app.embeddedData">(.*?)</script>', s, re.S)
    if not m:
        return {'url':url,'error':'no embeddedData','title':re.findall(r'<title>([^<]*)',s)[:1]}
    d = json.loads(m.group(1))
    # issue data
    i = d.get('payload',{}).get('issueViewerRoute',{}).get('data',{}).get('repository',{}).get('issue',{})
    if not i:
        # try pull request route
        pr = d.get('payload',{}).get('pullRequestRoute',{}).get('data',{}).get('repository',{}).get('pullRequest',{})
        if pr:
            return {'url':url,'kind':'pr','title':pr.get('title'),'state':pr.get('state'),'merged':pr.get('merged'),'createdAt':pr.get('createdAt'),'closedAt':pr.get('closedAt'),'body':(pr.get('body') or '')[:600]}
        return {'url':url,'error':'no issue/pr data','title':re.findall(r'<title>([^<]*)',s)[:1]}
    linked = [(n.get('number'),n.get('state'),n.get('title')) for n in i.get('linkedPullRequests',{}).get('nodes',[])]
    closedby = [(n.get('number'),n.get('state')) for n in i.get('closedByPullRequestsReferences',{}).get('nodes',[])]
    return {'url':url,'kind':'issue','title':i.get('title'),'state':i.get('state'),'createdAt':i.get('createdAt'),
            'linkedPRs':linked,'closedByPRs':closedby,'body':(i.get('body') or '')[:500]}
if __name__=='__main__':
    urls=sys.argv[1:]
    for u in urls:
        try:
            print(json.dumps(meta(u)))
        except Exception as e:
            print(json.dumps({'url':u,'error':str(e)}))

#!/bin/zsh
# share <page> <principal> <role> <req>  (reads revision first)
cd $SIM_ROOT/persons/b-misaki; source tools/env.sh
rev=$(python3 tools/mcp.py call leafen_call "{\"method\":\"GET\",\"path\":\"/pages/$1/public-mutations\"}" 2>&1 | python3 -c "import sys,json; t=sys.stdin.read(); i=t.find('{'); print(json.loads(t[i:])['body']['state']['revision'])")
body="{\"action\":\"grant_permission\",\"expectedRevision\":$rev,\"requestId\":\"$4\",\"principalType\":\"user\",\"principalId\":\"$2\",\"role\":\"$3\"}"
r=$(python3 tools/mcp.py call leafen_call "{\"operation\":\"POST /pages/$1/public-mutations\",\"body\":$body}" 2>&1)
aid=$(print -r -- "$r" | python3 -c "import sys,json; t=sys.stdin.read(); i=t.find('{'); d=json.loads(t[i:]); b=d['body']; print(b.get('approval',{}).get('approvalId') or 'ERR'+json.dumps(b)[:400])")
if [[ $aid == ERR* ]]; then echo "$aid"; exit 1; fi
python3 tools/mcp.py call leafen_call "{\"operation\":\"POST /pages/$1/public-mutations\",\"body\":$body,\"confirmation\":\"$aid\"}" 2>&1 | python3 -c "import sys,json; t=sys.stdin.read(); i=t.find('{'); d=json.loads(t[i:]); b=d['body']; print(d['status'], json.dumps(b.get('error'))[:300] if b.get('error') else 'ok')"

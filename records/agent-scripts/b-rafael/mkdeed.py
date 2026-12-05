import sys,json,re
t=sys.stdin.read(); i=t.find("{"); x=json.loads(t[i:])["text"]
m=re.search(r"<content>\n?(.*?)\n?</content>", x, re.S); body=m.group(1)
body=re.sub(r"^.*?Prepared by Rafael Nogueira.*?\n", "**For signature.** Prepared by Oosterkade Spaarbank, Thu 10 Dec 2026; checked against the credit committee decision of the same day.\n", body, count=1, flags=re.S)
json.dump({"parent":{"page_id":"a9ae270e1f814fc181f3f48dc26cd51f","type":"page_id"},"pages":[{"properties":{"title":"Deed of renewal — loan OK-L-003 (for signature)"},"icon":"✍️","content":body}]}, open("tmp/deed-stefan.json","w"), ensure_ascii=False)
print(body[:500])

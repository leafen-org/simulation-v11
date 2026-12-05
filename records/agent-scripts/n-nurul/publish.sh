#!/bin/zsh
# move edition under public Havenbrief page (publishes it), then update Editions list on the front page
cd $SIM_ROOT/persons/n-nurul
EID=7d8e349f8528496d84af58f17a4c4c69
FRONT=fd92f57a174c40819fcbdecb94794858
echo "{\"page_or_database_ids\":[\"$EID\"],\"new_parent\":{\"type\":\"page_id\",\"page_id\":\"$FRONT\"}}" > tmp/mv.json
LEAFEN_SERVER=press python3 tools/mcp.py call notion-move-pages - < tmp/mv.json
python3 - <<'PY'
import json
old = "- Friday 11 December 2026, 17:00 — <i>coming</i>"
new = "- **Friday 11 December 2026, 17:00 — [Oosthaven's flood line moved in October. The city learned it three days after the storm.](https://press.leafen.example/p/7d8e349f8528496d84af58f17a4c4c69)**"
json.dump({"page_id":"fd92f57a174c40819fcbdecb94794858","command":"update_content","content_updates":[{"old_str":old,"new_str":new}]}, open('tmp/front.json','w'))
PY
LEAFEN_SERVER=press python3 tools/mcp.py call notion-update-page - < tmp/front.json

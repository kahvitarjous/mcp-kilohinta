#!/usr/bin/env python3
"""mcp-kilohinta: zero-dependency MCP stdio server for price-per-kg calculations.
Support: support@kahvitarjous.com | https://kahvitarjous.com
"""
import json, sys

TOOLS=[
 {"name":"calculate_kilohinta","description":"Calculate price per kilogram (kilohinta, EUR/kg) from a package price and weight.","inputSchema":{"type":"object","properties":{"price_eur":{"type":"number","exclusiveMinimum":0},"weight_grams":{"type":"number","exclusiveMinimum":0},"quantity":{"type":"number","exclusiveMinimum":0,"default":1}},"required":["price_eur","weight_grams"]}},
 {"name":"compare_offers","description":"Rank offers by EUR/kg, cheapest first. Each offer: name, price_eur, weight_grams, optional quantity.","inputSchema":{"type":"object","properties":{"offers":{"type":"array","minItems":1,"items":{"type":"object","properties":{"name":{"type":"string"},"price_eur":{"type":"number","exclusiveMinimum":0},"weight_grams":{"type":"number","exclusiveMinimum":0},"quantity":{"type":"number","exclusiveMinimum":0,"default":1}},"required":["name","price_eur","weight_grams"]}}},"required":["offers"]}},
 {"name":"price_for_weight","description":"Calculate what a given weight costs at a known EUR/kg price.","inputSchema":{"type":"object","properties":{"eur_per_kg":{"type":"number","exclusiveMinimum":0},"weight_grams":{"type":"number","exclusiveMinimum":0}},"required":["eur_per_kg","weight_grams"]}},
]

def kg(a):
    return round(a["price_eur"]/(a["weight_grams"]*a.get("quantity",1)/1000),4)

def call(name,a):
    if name=="calculate_kilohinta":
        return {"eur_per_kg":kg(a),"total_weight_grams":a["weight_grams"]*a.get("quantity",1)}
    if name=="compare_offers":
        ranked=sorted(({"name":o["name"],"eur_per_kg":kg(o)} for o in a["offers"]),key=lambda x:x["eur_per_kg"])
        return {"ranked":ranked,"cheapest":ranked[0]}
    if name=="price_for_weight":
        return {"price_eur":round(a["eur_per_kg"]*a["weight_grams"]/1000,4)}
    raise ValueError(f"Unknown tool: {name}")

def reply(mid,result):
    print(json.dumps({"jsonrpc":"2.0","id":mid,"result":result}),flush=True)

def main():
    for line in sys.stdin:
        if not line.strip(): continue
        req=json.loads(line); method=req.get("method",""); mid=req.get("id")
        if mid is None: continue
        try:
            if method=="initialize":
                reply(mid,{"protocolVersion":req.get("params",{}).get("protocolVersion","2024-11-05"),"capabilities":{"tools":{}},"serverInfo":{"name":"mcp-kilohinta","version":"0.1.0"}})
            elif method=="tools/list": reply(mid,{"tools":TOOLS})
            elif method=="tools/call":
                p=req.get("params",{}); out=call(p["name"],p.get("arguments",{}))
                reply(mid,{"content":[{"type":"text","text":json.dumps(out)}],"structuredContent":out})
            elif method=="ping": reply(mid,{})
            else: print(json.dumps({"jsonrpc":"2.0","id":mid,"error":{"code":-32601,"message":f"Method not found: {method}"}}),flush=True)
        except Exception as e:
            reply(mid,{"content":[{"type":"text","text":str(e)}],"isError":True})

if __name__=="__main__": main()

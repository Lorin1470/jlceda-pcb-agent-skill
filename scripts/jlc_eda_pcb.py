#!/usr/bin/env python3
"""Read-only JLCEDA V3 .epro2 parser and analysis CLI."""
from __future__ import annotations
import argparse, json, math, re, zipfile
from collections import Counter, defaultdict
from pathlib import Path

VERSION = "0.1.0"

def _json_id(value):
    try: return json.loads(value) if isinstance(value, str) and value.startswith("[") else value
    except json.JSONDecodeError: return value

def _records(text):
    rows, warnings = [], []
    for line_no, line in enumerate(text.splitlines(), 1):
        if "||" not in line: continue
        left, right = line.split("||", 1)
        try:
            meta = json.loads(left)
            payload = right.rstrip("|")
            data = json.loads(payload) if payload else {}
            rows.append((meta, data))
        except (json.JSONDecodeError, TypeError) as exc:
            warnings.append(f"line {line_no}: {exc}")
    return rows, warnings

def _id_part(meta, index, default=None):
    ident = _json_id(meta.get("id"))
    return ident[index] if isinstance(ident, list) and len(ident) > index else default

def _attrs(rows):
    out = defaultdict(dict)
    for meta, data in rows:
        if meta.get("type") == "ATTR" and data.get("parentId"):
            out[data["parentId"]][data.get("key", "")] = data.get("value")
    return out

def _layer_id(meta, data):
    ident = _json_id(meta.get("id"));
    if isinstance(ident, list) and len(ident) > 1 and ident[0] == "LAYER": return ident[1]
    return data.get("layerId")

def _clean_attrs(values):
    return {k: v for k, v in values.items() if k and v not in (None, "")}

def _length(d):
    try: return math.hypot(float(d["endX"])-float(d["startX"]), float(d["endY"])-float(d["startY"]))
    except (KeyError, TypeError, ValueError): return None

def _geometry_numbers(data):
    vals=[]
    for key in ("startX","startY","endX","endY","x","y","centerX","centerY"):
        if isinstance(data.get(key), (int,float)): vals.append((data[key], key))
    return vals

def _outline_xy(data):
    points=[]
    if all(isinstance(data.get(k),(int,float)) for k in ("startX","startY","endX","endY")):
        points.extend([(data["startX"],data["startY"]),(data["endX"],data["endY"])])
    path=data.get("path")
    if isinstance(path,list) and path and path[0] == "R" and len(path) >= 5:
        try:
            x,y,w,h=map(float,path[1:5]); points.extend([(x,y),(x+w,y+h)])
        except (TypeError,ValueError): pass
    elif isinstance(path,list):
        nums=[float(v) for v in path if isinstance(v,(int,float))]
        points.extend(list(zip(nums[0::2],nums[1::2])))
    return points

def parse(path):
    source = Path(path)
    with zipfile.ZipFile(source) as archive:
        names = archive.namelist()
        project = json.loads(archive.read("project2.json")) if "project2.json" in names else {}
        epru_names = [n for n in names if n.lower().endswith(".epru")]
        if not epru_names: raise ValueError("No .epru member found in .epro2 archive")
        member = epru_names[0]
        rows, warnings = _records(archive.read(member).decode("utf-8-sig"))
    by = defaultdict(list)
    for meta, data in rows: by[meta.get("type", "UNKNOWN")].append((meta, data))
    attr_map = _attrs(rows)
    layers=[]; layer_names={}; seen_layers=set()
    for m,d in by["LAYER"]:
        lid=_layer_id(m,d)
        if lid is None or lid in seen_layers: continue
        seen_layers.add(lid)
        item={"id":m.get("id"),"layer_id":lid,**d}; layers.append(item); layer_names[lid]=d.get("layerName")
    pcb_components=[]
    for m,d in by["COMPONENT"]:
        if "angle" not in d or "layerId" not in d: continue
        attrs={**d.get("attrs",{}), **attr_map.get(m.get("id"),{})}
        ref=attrs.get("Designator") or attrs.get("Name") or attrs.get("Reference")
        pcb_components.append({"id":m.get("id"),"ref":ref,"value":attrs.get("Value") or attrs.get("Name"),"footprint":attrs.get("Origin Footprint") or attrs.get("Footprint"),"x_native":d.get("x"),"y_native":d.get("y"),"rotation":d.get("angle"),"layer_id":d.get("layerId"),"layer_name":layer_names.get(d.get("layerId")),"is_mirror":d.get("isMirror",False),"attrs":_clean_attrs(attrs),"pads":[]})
    comp_by_id={c["id"]:c for c in pcb_components}
    pads=[]; pad_by_id={}
    for m,d in by["PAD"]:
        p={"id":m.get("id"),"num":d.get("num"),"net_name":d.get("netName") or None,"layer_id":d.get("layerId"),"layer_name":layer_names.get(d.get("layerId")),"x_native":d.get("centerX"),"y_native":d.get("centerY"),"pad_angle":d.get("padAngle"),"hole":d.get("hole"),"default_pad":d.get("defaultPad"),"plated":d.get("plated"),"raw":d}
        pads.append(p); pad_by_id[m.get("id")]=p
    pad_net=[]; net_names=set()
    for m,d in by["PAD_NET"]:
        comp_id=_id_part(m,1); pad_id=_id_part(m,3); net=d.get("padNet")
        item={"id":m.get("id"),"component_id":comp_id,"pad_id":pad_id,"pad_num":_id_part(m,2),"net_name":net,"partition_id":d.get("partitionId"),"pad_len":d.get("padLen")}
        pad_net.append(item); net_names.add(net)
        if pad_id in pad_by_id:
            pad_by_id[pad_id]["net_name"]=net; pad_by_id[pad_id]["component_id"]=comp_id
            if comp_id in comp_by_id: comp_by_id[comp_id]["pads"].append(pad_by_id[pad_id])
    nets=[]
    for m,d in by["NET"]:
        name=_id_part(m,1,""); nets.append({"name":name,"attrs":d})
        if name is not None: net_names.add(name)
    tracks=[]
    for m,d in by["LINE"]:
        if "netName" not in d or "layerId" not in d: continue
        tracks.append({"id":m.get("id"),"net_name":d.get("netName"),"layer_id":d.get("layerId"),"layer_name":layer_names.get(d.get("layerId")),"width_native":d.get("width"),"start":{"x_native":d.get("startX"),"y_native":d.get("startY")},"end":{"x_native":d.get("endX"),"y_native":d.get("endY")},"length_native":_length(d),"raw":d})
    vias=[{"id":m.get("id"),**d} for m,d in by["VIA"]]
    pours=[{"id":m.get("id"),"net_name":d.get("netName"),"layer_id":d.get("layerId"),"layer_name":layer_names.get(d.get("layerId")),"width_native":d.get("width"),"path":d.get("path"),"pour_type":d.get("pourType"),"name":d.get("name")} for m,d in by["POUR"]]
    outline=[]
    for typ in ("LINE","POLY","RECT","ARC","CIRCLE","ELLIPSE"):
        for m,d in by[typ]:
            if d.get("layerId")==11: outline.append({"type":typ,"id":m.get("id"),"data":d})
    schematic_components=[]
    for m,d in by["COMPONENT"]:
        if "rotation" in d and "partId" in d: schematic_components.append({"id":m.get("id"),"part_id":d.get("partId"),"x":d.get("x"),"y":d.get("y"),"rotation":d.get("rotation"),"is_mirror":d.get("isMirror",False),"attrs":_clean_attrs({**d.get("attrs",{}),**attr_map.get(m.get("id"),{})})})
    rules=[{"id":m.get("id"),**d} for m,d in by["RULE"]]
    selectors=[{"id":m.get("id"),**d} for m,d in by["RULE_SELECTOR"]]
    net_lengths=defaultdict(float)
    for t in tracks:
        if t["length_native"] is not None: net_lengths[t["net_name"]]+=t["length_native"]
    xs=[]; ys=[]
    for item in outline:
        for x,y in _outline_xy(item["data"]): xs.append(x); ys.append(y)
    bbox={"min_x_native":min(xs),"max_x_native":max(xs),"min_y_native":min(ys),"max_y_native":max(ys),"width_native":max(xs)-min(xs),"height_native":max(ys)-min(ys)} if xs and ys else None
    return {"parser":{"version":VERSION,"source":source.name,"epru_member":member,"coordinate_unit":"native","warnings":warnings},"project":{**project,"archive_members":names},"schematic":{"components":schematic_components,"record_counts":{k:len(v) for k,v in by.items()}},"pcb":{"components":pcb_components,"footprints":[{"id":c["id"],"ref":c["ref"],"footprint":c["footprint"],"component_id":c["id"]} for c in pcb_components],"pads":pads,"nets":nets,"pad_net":pad_net,"tracks":tracks,"vias":vias,"layers":layers,"board_outline":outline,"copper_pours":pours,"design_rules":rules,"rule_selectors":selectors,"record_counts":{k:len(v) for k,v in by.items()}},"analysis":{"board_bbox_native":bbox,"net_names":sorted(net_names,key=lambda n: "" if n is None else str(n)),"track_length_by_net_native":dict(sorted(net_lengths.items(),key=lambda item: "" if item[0] is None else str(item[0]))),"counts":{"pcb_components":len(pcb_components),"pads":len(pads),"nets":len(nets),"pad_net":len(pad_net),"tracks":len(tracks),"vias":len(vias),"layers":len(layers),"board_outline":len(outline),"copper_pours":len(pours),"design_rules":len(rules),"rule_selectors":len(selectors)}}}

def summary(board):
    c=board["analysis"]["counts"]; b=board["analysis"]["board_bbox_native"]
    lines=[f"# JLCEDA PCB summary: {board['project'].get('title') or board['parser']['source']}","","Read-only parser output. Coordinates and geometry are in JLCEDA native units; no conversion was assumed.","", "## Counts", ""]
    lines += [f"- {k}: {v}" for k,v in c.items()]
    if b: lines += ["", "## Outline bounding box", "", "```json", json.dumps(b,indent=2), "```"]
    lines += ["", "## PCB components", "", "| Ref | Value | Footprint | X | Y | Rotation | Layer | Pads |", "|---|---|---|---:|---:|---:|---|---:|"]
    for x in sorted(board["pcb"]["components"],key=lambda i:(i.get("ref") or "",i["id"])):
        lines.append(f"| {x.get('ref') or '?'} | {x.get('value') or ''} | {x.get('footprint') or ''} | {x.get('x_native')} | {x.get('y_native')} | {x.get('rotation')} | {x.get('layer_name') or x.get('layer_id')} | {len(x['pads'])} |")
    lines += ["", "## Track length by net (native units)", "", "```json", json.dumps(board["analysis"]["track_length_by_net_native"],indent=2), "```"]
    if board["parser"]["warnings"]: lines += ["", "## Parser warnings", "", *[f"- {w}" for w in board["parser"]["warnings"]]]
    return "\n".join(lines)+"\n"

def main():
    ap=argparse.ArgumentParser(description="Read-only parser for JLCEDA V3 .epro2")
    sub=ap.add_subparsers(dest="cmd",required=True)
    pi=sub.add_parser("inspect"); pi.add_argument("input")
    pp=sub.add_parser("parse"); pp.add_argument("input"); pp.add_argument("-o","--output",required=True); pp.add_argument("--summary")
    args=ap.parse_args(); board=parse(args.input)
    if args.cmd=="inspect": print(json.dumps({"project":board["project"],"parser":board["parser"],"counts":board["analysis"]["counts"]},ensure_ascii=False,indent=2))
    else:
        Path(args.output).write_text(json.dumps(board,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if args.summary: Path(args.summary).write_text(summary(board),encoding="utf-8")
        print(json.dumps(board["analysis"]["counts"],ensure_ascii=False))
if __name__ == "__main__": main()

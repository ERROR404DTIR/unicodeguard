#!/usr/bin/env python3
"""Locate invisible and direction-changing Unicode characters."""
import argparse, json, sys, unicodedata
from pathlib import Path
BIDI={0x061C,0x200E,0x200F,0x202A,0x202B,0x202C,0x202D,0x202E,0x2066,0x2067,0x2068,0x2069}
ZERO_WIDTH={0x200B,0x2060,0xFEFF,0x034F}
PERSIAN_JOINER={0x200C}
def scan_text(text,strict=False):
    found=[]
    for line_no,line in enumerate(text.splitlines(),1):
        for col,char in enumerate(line,1):
            cp=ord(char); category=unicodedata.category(char)
            if cp in BIDI: kind="bidi-control"
            elif cp in ZERO_WIDTH: kind="zero-width"
            elif cp in PERSIAN_JOINER: kind="joiner"
            elif category=="Cf": kind="format-control"
            elif category=="Cc" and char not in "\t\r": kind="control"
            else: continue
            severity="info" if kind=="joiner" and not strict else "warning"
            found.append({"line":line_no,"column":col,"codepoint":f"U+{cp:04X}","name":unicodedata.name(char,"UNNAMED"),"kind":kind,"severity":severity})
    return found
def self_test():
    result=scan_text("safe"+chr(0x200B)+"text\nabc"+chr(0x202E)+"DEF")
    assert len(result)==2 and {x["kind"] for x in result}=={"zero-width","bidi-control"}
    assert scan_text("می"+chr(0x200C)+"روم")==[]
    assert scan_text("می"+chr(0x200C)+"روم",strict=True)[0]["kind"]=="joiner"
    print("unicodeguard self-test: OK")
def main():
    p=argparse.ArgumentParser(description="Scan text for invisible Unicode controls; input is never modified.")
    p.add_argument("files",nargs="*"); p.add_argument("--strict",action="store_true",help="also report joiners used in some natural languages")
    p.add_argument("--json",action="store_true"); p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test: self_test(); return 0
    if not a.files: p.error("provide one or more text files")
    all_found=[]
    for name in a.files:
        try:
            content=Path(name).read_text(encoding="utf-8",errors="replace")
            for item in scan_text(content,a.strict): item["file"]=name; all_found.append(item)
        except OSError as exc: print(f"unicodeguard: {name}: {exc}",file=sys.stderr)
    if a.json: print(json.dumps(all_found,indent=2,ensure_ascii=False))
    else:
        for x in all_found: print(f'{x["file"]}:{x["line"]}:{x["column"]}: {x["severity"]} {x["codepoint"]} {x["name"]} ({x["kind"]})')
        print(f"{len(all_found)} character(s) found")
    return 1 if any(x["severity"]=="warning" for x in all_found) else 0
if __name__=="__main__": raise SystemExit(main())

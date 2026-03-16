#!/usr/bin/env python3
"""treemap - Visualize disk usage as a text-based treemap. Zero deps."""
import os, sys

def get_sizes(root, max_depth=3):
    entries = []
    skip = {".git","node_modules","__pycache__",".venv","venv",".Trash"}
    
    try:
        for item in os.scandir(root):
            if item.name in skip or item.name.startswith("."): continue
            try:
                if item.is_dir(follow_symlinks=False):
                    size = dir_size(item.path, max_depth-1) if max_depth > 0 else 0
                    entries.append({"name": item.name + "/", "size": size, "type": "dir"})
                else:
                    entries.append({"name": item.name, "size": item.stat().st_size, "type": "file"})
            except PermissionError:
                continue
    except PermissionError:
        pass
    
    return sorted(entries, key=lambda x: -x["size"])

def dir_size(path, depth=3):
    total = 0
    try:
        for item in os.scandir(path):
            try:
                if item.is_dir(follow_symlinks=False):
                    if depth > 0: total += dir_size(item.path, depth-1)
                else:
                    total += item.stat().st_size
            except: pass
    except: pass
    return total

def fmt_size(b):
    if b >= 1073741824: return f"{b/1073741824:.1f}G"
    if b >= 1048576: return f"{b/1048576:.1f}M"
    if b >= 1024: return f"{b/1024:.1f}K"
    return f"{b}B"

def cmd_show(args):
    root = args[0] if args and not args[0].startswith("-") else "."
    root = os.path.abspath(root)
    depth = 2
    top = 20
    for i, a in enumerate(args):
        if a == "--depth" and i+1 < len(args): depth = int(args[i+1])
        if a in ("-n","--top") and i+1 < len(args): top = int(args[i+1])
    
    entries = get_sizes(root, depth)
    if not entries: print("Empty directory"); return
    
    total = sum(e["size"] for e in entries)
    
    print(f"📊 {root} ({fmt_size(total)} total)\n")
    
    width = 40
    for e in entries[:top]:
        pct = e["size"] / total * 100 if total else 0
        bar_len = int(pct / 100 * width)
        bar = "█" * bar_len + "░" * (width - bar_len)
        icon = "📁" if e["type"] == "dir" else "📄"
        name = e["name"][:25]
        print(f"  {icon} {name:25s} {fmt_size(e['size']):>7s} {pct:5.1f}% {bar}")
    
    if len(entries) > top:
        rest_size = sum(e["size"] for e in entries[top:])
        rest_pct = rest_size / total * 100 if total else 0
        print(f"  ⋯  ({len(entries)-top} more)            {fmt_size(rest_size):>7s} {rest_pct:5.1f}%")

CMDS = {"show":cmd_show,"s":cmd_show}

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h","--help"):
        print("treemap - Disk usage visualization")
        print("Usage: treemap [directory] [--depth N] [-n top]")
        sys.exit(0)
    cmd = args[0]
    if cmd in CMDS: CMDS[cmd](args[1:])
    else: cmd_show(args)

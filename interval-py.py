#!/usr/bin/env python3
"""Interval operations — merge, intersect, gaps, contains."""
import argparse, json, sys
def merge(intervals):
    if not intervals: return []
    intervals.sort(); merged=[intervals[0]]
    for s,e in intervals[1:]:
        if s<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],e)
        else: merged.append([s,e])
    return merged
def gaps(intervals):
    m=merge(intervals); g=[]
    for i in range(1,len(m)): g.append([m[i-1][1],m[i][0]])
    return g
def intersect(a, b):
    r=[]; i=j=0
    while i<len(a) and j<len(b):
        lo=max(a[i][0],b[j][0]); hi=min(a[i][1],b[j][1])
        if lo<=hi: r.append([lo,hi])
        if a[i][1]<b[j][1]: i+=1
        else: j+=1
    return r
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("merge"); a.add_argument("file")
    a=sub.add_parser("gaps"); a.add_argument("file")
    a=sub.add_parser("intersect"); a.add_argument("a"); a.add_argument("b")
    a=sub.add_parser("contains"); a.add_argument("file"); a.add_argument("point", type=float)
    args=p.parse_args()
    if args.cmd=="merge": print(json.dumps(merge(json.load(open(args.file)))))
    elif args.cmd=="gaps": print(json.dumps(gaps(json.load(open(args.file)))))
    elif args.cmd=="intersect": print(json.dumps(intersect(json.load(open(args.a)),json.load(open(args.b)))))
    elif args.cmd=="contains":
        ivs=merge(json.load(open(args.file)))
        print("yes" if any(a<=args.point<=b for a,b in ivs) else "no")
if __name__ == "__main__": main()

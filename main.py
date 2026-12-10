"""Analyze a supplied directed web-link graph to find reachable pages, unreachable nodes and shortest hop distances."""
import argparse
import json
import math
import re
from pathlib import Path
from collections import Counter, deque
from datetime import date


def schema(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('unexpected fields')


def integer(value, low=0, high=10**12):
    if type(value) is not int or not low <= value <= high:
        raise ValueError('integer out of range')
    return value


def items(value, limit=10000):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError('expected bounded list')
    return value


def label(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', value):
        raise ValueError('invalid label')
    return value


def finite(value):
    if type(value) not in (int, float) or not -10**12 <= value <= 10**12:
        raise ValueError('invalid number')
    return value


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value, re.ASCII):
        raise ValueError('expected ISO date')
    return date.fromisoformat(value)


def run(p):
    schema(p,['pages','links','start'])
    pages=[label(x) for x in items(p['pages'])]; nodes=set(pages); start=label(p['start'])
    if len(nodes)!=len(pages) or start not in nodes: raise ValueError('invalid pages')
    graph={x:set() for x in nodes}
    for edge in items(p['links'],50000):
        if not isinstance(edge,list) or len(edge)!=2: raise ValueError('invalid edge')
        a,b=map(label,edge)
        if a not in nodes or b not in nodes: raise ValueError('unknown node')
        graph[a].add(b)
    dist={start:0}; queue=deque([start])
    while queue:
        a=queue.popleft()
        for b in sorted(graph[a]):
            if b not in dist: dist[b]=dist[a]+1; queue.append(b)
    return {'distances':dict(sorted(dist.items())),'unreachable':sorted(nodes-dist.keys())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        print(json.dumps(run(json.loads(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()

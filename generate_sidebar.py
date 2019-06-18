#!/usr/bin/env python3

import glob
from typing import Dict, List


class Node:
    def __init__(self, depth: int, name: str) -> None:
        self.depth = depth
        self.name = name
        self.children = {}

    def __getitem__(self, name: str) -> "Node":
        if name not in self.children:
            self.children[name] = Node(self.depth + 1, name)
        return self.children[name]


    def generate_markdown(self) -> List[str]:
        if self.depth >= 0:
            lines = [self.depth * "  " + f"* [{self.name}]({self.name})"]
        else:
            lines = []
        for subfolder in self.children.values():
            lines += subfolder.generate_markdown()
        return lines


root = Node(-1, "")


for path in glob.glob("**/*.md", recursive=True):
    if path == "_Sidebar.md" or path == "Home.md":
        continue
    path_segments = path.split("/")
    filename = path_segments.pop()[:-3]
    doc = root
    for segment in path_segments:
        doc = doc[segment]
    doc[filename]


print("* [Home](Home)")
lines = root.generate_markdown()
for line in lines:
    print(line)
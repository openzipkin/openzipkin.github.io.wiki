#!/usr/bin/env python3

import glob
from typing import Dict, List


class Node:
    def __init__(self, path: str, name: str) -> None:
        self.path = path
        self.name = name
        self.children = {}

    def __getitem__(self, name: str) -> "Node":
        if name not in self.children:
            if self.path:
                path = f"{self.path}{name}/"
            else:
                path = f"{name}/"
            self.children[name] = Node(path, name)
        return self.children[name]


    def generate_markdown(self) -> List[str]:
        path = self.path.strip("/")
        depth = path.count("/")
        lines = [depth * "  " + f"* [{self.name}]({path})"]
        for subfolder in self.children.values():
            lines += subfolder.generate_markdown()
        return lines


root = Node("", "")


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
lines = root.generate_markdown()[1:]
for line in lines:
    print(line)
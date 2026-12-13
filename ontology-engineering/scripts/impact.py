"""Report possible impact with one path per dependent."""

from collections import deque

from ontology_io import cli, load, names, require, string


def impact(dependencies, changed):
    """Walk reverse dependency edges, including cycles, without inferring loss of support."""
    links = load(dependencies, "requires")["requires"]
    require(isinstance(links, dict) and 0 < len(links) <= 1000, "expected 1-1000 nodes")
    require(all(len(k) <= 256 for k in links), "node ID exceeds 256 characters")
    reverse = {string(k): [] for k in links}
    require(changed in links, "unknown start")
    for target, parents in links.items():
        for parent in names(parents, True):
            require(parent in reverse, "dangling dependency")
            reverse[parent].append(target)
    queue = deque([changed])
    paths = {changed: [changed]}
    while queue:
        node = queue.popleft()
        for child in sorted(reverse[node]):
            if child not in paths:
                paths[child] = paths[node] + [child]
                queue.append(child)
    return True, {
        "paths": paths,
        "other_inputs_to_review": {
            k: sorted(set(links[k]) - set(paths)) for k in paths if set(links[k]) - set(paths)
        },
        "invalidation": "unassessed",
    }


if __name__ == "__main__":
    raise SystemExit(
        cli(
            impact,
            {"dependencies": "JSON node to prerequisites map", "changed": "starting node ID"},
        )
    )

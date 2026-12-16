import os

def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ints = list(map(int, data.split()))
    out_path = "/output/" + name.rsplit(".", 1)[0] + ".out"
    if not ints:
        with open(out_path, "w") as f:
            f.write("")
        return
    t_maps = ints[0]
    p = 1
    out_lines = []
    INF = 1 << 62
    for _ in range(t_maps):
        n = ints[p]; m = ints[p + 1]; s = ints[p + 2]; p += 3
        hubs = ints[p:p + s]; p += s
        edge_start = p
        edge_end = p + 3 * m
        p = edge_end

        # CSR adjacency: flat head/to/wt arrays.
        head = [0] * (n + 1)
        for i in range(edge_start, edge_end, 3):
            head[ints[i] + 1] += 1
        for i in range(n):
            head[i + 1] += head[i]
        to_arr = [0] * m
        wt_arr = [0] * m
        cur = head[:n]
        for i in range(edge_start, edge_end, 3):
            u = ints[i]
            idx = cur[u]
            cur[u] = idx + 1
            to_arr[idx] = ints[i + 1]
            wt_arr[idx] = ints[i + 2]

        dist = [INF] * n
        # Inline binary heap of packed ints (dist << 13 | node; node < 8192).
        # No heapq import. Hub keys are just the node id (dist 0), already a heap.
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heap.append(h)
        heap.sort()

        reachable = 0
        total = 0
        while heap:
            key = heap[0]
            last = heap.pop()
            if heap:
                size = len(heap)
                i = 0
                while True:
                    left = i + i + 1
                    if left >= size:
                        break
                    right = left + 1
                    child = left
                    if right < size and heap[right] < heap[left]:
                        child = right
                    if heap[child] < last:
                        heap[i] = heap[child]
                        i = child
                    else:
                        break
                heap[i] = last
            d = key >> 13
            v = key & 8191
            if d != dist[v]:
                continue
            reachable += 1
            total += d
            for idx in range(head[v], head[v + 1]):
                nd = d + wt_arr[idx]
                to = to_arr[idx]
                if nd < dist[to]:
                    dist[to] = nd
                    nkey = (nd << 13) | to
                    heap.append(nkey)
                    i = len(heap) - 1
                    while i > 0:
                        parent = (i - 1) >> 1
                        if heap[parent] > nkey:
                            heap[i] = heap[parent]
                            i = parent
                        else:
                            break
                    heap[i] = nkey
        out_lines.append(str(reachable) + " " + str(total))

    with open(out_path, "w") as f:
        f.write("\n".join(out_lines))
        if out_lines:
            f.write("\n")

main()

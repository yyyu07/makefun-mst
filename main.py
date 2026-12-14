import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n = nums[0]
    if n <= 1:
        return b"0\n"
    # Strided slices pull u / v / w columns at C speed; zip + sort orders
    # edges by weight (then endpoints, harmless) for Kruskal.
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    par = parent
    siz = size
    for w, u, v in edges:
        # find with path halving
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if siz[ru] < siz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            siz[ru] += siz[rv]
            total += w
            taken += 1
            if taken == need:
                return str(total).encode() + b"\n"
    return b"-1\n"


def main():
    try:
        names = [x for x in os.listdir("/input") if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

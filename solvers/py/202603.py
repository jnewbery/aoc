from utils import exit_not_implemented

def part1(ll: list[str]) -> str:
    sol = 0
    for y in range(len(ll)):
        for x in range(len(ll[y])):
            for d in range(1, min(len(ll) - y, len(ll[y]) - x)):
                corners = [ll[y][x], ll[y+d][x], ll[y][x+d], ll[y+d][x+d]]
                if all([corner == "#" for corner in corners]):
                    sol += 1
    return str(sol)

def part2(ll: list[str], args=None) -> str:
    del args
    exit_not_implemented()
    del ll
    return ""

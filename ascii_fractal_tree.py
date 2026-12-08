"""ASCII Fractal Tree - grow a recursive fractal tree in ASCII art."""
import argparse, math, sys

def draw_tree(depth=5, width=61, height=25):
    grid = [[" "] * width for _ in range(height)]
    def branch(x, y, angle, length, d):
        if d == 0 or length < 1:
            return
        x2 = x + length * math.cos(angle)
        y2 = y - length * math.sin(angle)
        steps = max(1, int(length))
        for i in range(steps + 1):
            px = round(x + (x2 - x) * i / steps)
            py = round(y + (y2 - y) * i / steps)
            if 0 <= py < height and 0 <= px < width:
                grid[py][px] = "#" if d > 1 else "*"
        branch(x2, y2, angle + 0.45, length * 0.72, d - 1)
        branch(x2, y2, angle - 0.45, length * 0.72, d - 1)
    branch(width // 2, height - 1, math.pi / 2, height // 3, depth)
    return "\n".join("".join(row).rstrip() for row in grid)

def main():
    p = argparse.ArgumentParser(description="Grow a fractal tree in ASCII art.")
    p.add_argument("--depth", type=int, default=5, help="Recursion depth (default 5)")
    p.add_argument("--width", type=int, default=61, help="Canvas width (default 61)")
    p.add_argument("--height", type=int, default=25, help="Canvas height (default 25)")
    args = p.parse_args()
    if not (1 <= args.depth <= 8):
        print("Error: --depth must be between 1 and 8.")
        return 1
    print(draw_tree(args.depth, args.width, args.height))
    return 0

if __name__ == "__main__":
    sys.exit(main())

import sys

def main():
    s = sys.stdin.read().strip()
    h = int(s[0:2])
    rest = s[2:8]
    ap = s[8:10]
    if ap == 'AM':
        if h == 12:
            h = 0
    else:
        if h != 12:
            h += 12
    print('%02d%s' % (h, rest))

main()

import os


# One low bit in each of 13 fields (12 press rows and a residual).
# Leaving a spare bit between rows prevents horizontal shifts from wrapping.
ROW_ONES = ((1 << (13 * 13)) - 1) // ((1 << 13) - 1)


def chase(rows, row, mask):
    # Given the first press row, each light left on forces a press below.
    # Append the bottom residual after the last press row.
    above = path = 0
    for lights in rows:
        path = (path << 13) | row
        above, row = row, (lights ^ above ^ row ^ (row << 1) ^ (row >> 1)) & mask
    return (path << 13) | row


def solve(lines):
    answers = []
    cache = {}
    next(lines)  # board count
    for header in lines:
        h, w = map(int, header.split())
        mask = (1 << w) - 1
        rows = [int(next(lines), 2) for _ in range(h)]
        if not any(rows):
            answers.append('0')
            continue

        size = h, w
        if size not in cache:
            pivots = [0] * (w + 1)
            kernel = [0]
            fields = mask * ROW_ONES
            previous = 0
            column = chase([0] * h, 1, mask)
            for _ in range(w):
                # Eliminate the residual while carrying its press mask.
                value = column
                while pivot := pivots[(value & mask).bit_length()]:
                    value ^= pivot
                index = (value & mask).bit_length()
                if index:
                    pivots[index] = value
                else:
                    # Each dependency doubles the set of zero-effect patterns.
                    kernel += [value ^ k for k in kernel]

                # A horizontal shift in both directions gives the XOR
                # of the two adjacent first-row responses.
                adjacent = ((column << 1) ^ (column >> 1)) & fields
                previous, column = column, previous ^ adjacent
            cache[size] = pivots, kernel

        pivots, kernel = cache[size]
        value = chase(rows, 0, mask)
        while pivot := pivots[(value & mask).bit_length()]:
            value ^= pivot
        if value & mask:
            answers.append('-1')
        elif len(kernel) == 1:
            answers.append(str(value.bit_count()))
        else:
            answers.append(str(min([(value ^ k).bit_count() for k in kernel])))
    return ('\n'.join(answers) + '\n').encode()


if __name__ == '__main__':
    src = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dst = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name, = os.listdir(src)
    with open(src + '/' + name, 'rb', 0) as f:
        lines = iter(f.read().splitlines())
    with open(dst + '/' + name[:-3] + '.out', 'wb') as f:
        f.write(solve(lines))
    # The output is closed. Skip interpreter teardown.
    os._exit(0)

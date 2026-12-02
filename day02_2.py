with open('inputs/day02.txt') as f:
    line = f.readline()

order = 'roygbv'
order_length = len(order)

index_map = [order.index(chr(c)) if chr(c) in order else -1 for c in range(ord('a'), ord('a') + 26)]
sort_value_map = [(order.index(chr(c)) - 1 + order_length) % order_length if chr(c) in order else -1 for c in range(ord('a'), ord('a') + 26)]

line = ''.join(sorted(line, key=lambda c: sort_value_map[ord(c) - ord('a')], reverse=True))

total_index = 0

for c in line:
    alphabet_offset = ord(c) - ord('a')
    index = index_map[alphabet_offset]

    step_size = (order_length + index - (total_index % order_length) - 1) % order_length + 1
    total_index += step_size

print(total_index)
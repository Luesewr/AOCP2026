with open('inputs/day04.txt') as f:
    lines = [''.join([line.strip() for line in f.readlines()])]

total_instructions = 0

for barcode in lines:
    for i in range(len(barcode)):
        instruction_length = i + 1
        instruction: list[str | None] = [None for _ in range(instruction_length)]
        
        for cycle_index, _ in enumerate(range(0, len(barcode), instruction_length)):
            cycle_sample = barcode[cycle_index * instruction_length:(cycle_index + 1) * instruction_length]

            for instruction_index, color in enumerate(cycle_sample):
                if color == '?':
                    continue

                instruction_color = instruction[instruction_index]

                if instruction_color is not None and instruction_color != color:
                    break
                elif instruction_color is None:
                    instruction[instruction_index] = color
            else:
                continue

            break
        else:
            total_instructions += instruction_length
            break

print(total_instructions)
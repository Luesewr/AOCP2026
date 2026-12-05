with open('inputs/day05.txt') as f:
    buttons = [button.strip('[]') for button in f.readline().strip().split(' ')]

visited_numbers = {0}
total_visited_numbers = visited_numbers.copy()

while len(visited_numbers) > 0:
    next_visited_numbers = set()

    for number in visited_numbers:
        for button in buttons:
            new_number = number

            if button == 'bksp':
                if len(str(number)) <= 1:
                    new_number = 0
                else:
                    new_number = int(str(number)[:-1])
            elif button == 'oct':
                new_number = int(oct(number)[2:])
            elif button.startswith('*'):
                new_number *= int(button[1:])
            elif button.startswith('/'):
                new_number //= int(button[1:])
            elif '->' in button:
                target, replacement = button.split('->')
                new_number = int(str(number).replace(target, replacement))
            else:
                new_number = int(('' if number == 0 else str(number)) + button)

            if new_number not in total_visited_numbers and new_number < 10000:
                total_visited_numbers.add(new_number)
                next_visited_numbers.add(new_number)

    visited_numbers = next_visited_numbers

print(sum(total_visited_numbers))

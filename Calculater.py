def find_mean(dates):
    if not dates:
        return None
    return sum(dates) / len(dates)


def find_dispersion(dates):
    if not dates:
        return None
    mean_value = find_mean(dates)
    return sum((x - mean_value) ** 2 for x in dates) / len(dates)
    

def find_standard_deviation(dates):
    import math
    return math.sqrt(find_dispersion(dates))


print('What do you want calculate?')
print('1 - Mean')
print('2 - Dispersion')
print('3 - Standard Deviation')

choice = input('Enter choice (1/2/3): ')
dates = [int(i) for i in input('Write the dates: ').split()]

if choice == '1':
    print('The Mean is ', find_mean(dates))
elif choice == '2':
    print('The Dispersion is ', find_dispersion(dates))
elif choice == '3':
    print('The Standard Deviation is ', find_standard_deviation(dates)) hello
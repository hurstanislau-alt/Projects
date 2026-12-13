def isprime(num):
    if num <= 1:
        return True
    else:
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
    return True     

def search_disable(log):
    from collections import Counter
    dic = Counter(log.split(' '))
    count = 0
    for i in dic:
        if isprime(int(i)) and dic[i] > 3 and len(i) == 4 and i[2] in '23':
            count += dic[i]
        if count > 50:
            return "match disable bot"
    return 'no match continue'

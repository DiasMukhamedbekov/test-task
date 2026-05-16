# Задание 1 — Изоморфизмы

def is_isomorphic(s, t):
    if len(s) != len(t):
        return False

    map_s_t = {}
    map_t_s = {}

    for c1, c2 in zip(s, t):

        if c1 in map_s_t:
            if map_s_t[c1] != c2:
                return False
        else:
            map_s_t[c1] = c2

        if c2 in map_t_s:
            if map_t_s[c2] != c1:
                return False
        else:
            map_t_s[c2] = c1

    return True


# Задание 2 — Натуральная последовательность

def missing_number(nums):
    n = len(nums) + 1

    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)

    return expected_sum - actual_sum


# Задание 3 — Факторизация

def prime_factors(n):
    factors = []

    d = 2

    while d * d <= n:

        while n % d == 0:
            factors.append(d)
            n //= d

        d += 1

    if n > 1:
        factors.append(n)

    return factors


if __name__ == "__main__":

    print(is_isomorphic("paper", "title"))

    nums = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]
    print(missing_number(nums))

    print(prime_factors(56))
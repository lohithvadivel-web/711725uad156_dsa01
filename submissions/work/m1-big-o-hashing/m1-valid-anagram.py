def is_anagram(s, t):
    # Count each letter of s, then take away each letter of t.
    if len(s) != len(t):
        return False
    counts = {}
    for letter in s:
        counts[letter] = counts.get(letter, 0) + 1
    for letter in t:
        if counts.get(letter, 0) == 0:
            return False
        counts[letter] -= 1
    return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))

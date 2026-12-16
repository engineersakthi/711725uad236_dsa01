def is_anagram(s, t):
    if len(s) != len(t):
        return False

    counts = {}

    # Count each letter in s
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1

    # Subtract each letter in t
    for ch in t:
        if ch not in counts or counts[ch] == 0:
            return False

        counts[ch] -= 1

    return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
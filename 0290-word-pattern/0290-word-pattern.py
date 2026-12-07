class Solution(object):
    def wordPattern(self, pattern, s):
        f = {}
        r = {}
        a = s.split()

        if len(pattern) != len(a):
            return False

        for i in range(len(pattern)):
            if pattern[i] in f:
                if f[pattern[i]] != a[i]:
                    return False
            else:
                f[pattern[i]] = a[i]

            if a[i] in r:
                if r[a[i]] != pattern[i]:
                    return False
            else:
                r[a[i]] = pattern[i]

        return True
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        f = {}
        g = {}

        for i in range(len(ransomNote)):
            if ransomNote[i] in f:
                f[ransomNote[i]] += 1
            else:
                f[ransomNote[i]] = 1

        for i in range(len(magazine)):
            if magazine[i] in g:
                g[magazine[i]] += 1
            else:
                g[magazine[i]] = 1
        for i in f:
            if i not in g:
                return False
            elif f[i]>g[i]:
                return False
        return True
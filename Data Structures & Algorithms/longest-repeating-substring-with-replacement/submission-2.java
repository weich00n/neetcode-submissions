class Solution {
    public int characterReplacement(String s, int k) {
        // sliding window
        // we need to ensure that the window <= maxCountOfLetters + k
        int l = 0;
        int maxf = 0;
        int seen[] = new int[26]; 
        int res = 0;

        for (int r = 0; r < s.length(); r++) {
            int index = s.charAt(r) - 'A';
            seen[index]++;
            maxf = Math.max(maxf, seen[index]);

            while (r - l + 1 > maxf + k) {
                seen[s.charAt(l) - 'A']--;
                l++;
            }
            res = Math.max(r - l + 1, res);
        }

        return res;
    }
}

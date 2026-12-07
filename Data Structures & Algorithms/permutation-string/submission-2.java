class Solution {
    public boolean checkInclusion(String s1, String s2) {
        // sliding window, i need two matches

        int m = s1.length();
        int n = s2.length();
        if (m>n) return false;

        int s1check[] = new int[26];
        int s2check[] = new int[26]; 

        // update s1/s2 accordingly, count matches
        for (int i = 0; i < m; i++) {
            char c1 = s1.charAt(i);
            char c2 = s2.charAt(i);
            s1check[c1-'a']++;
            s2check[c2-'a']++;
        }

        int matches = 0;

        for (int i = 0; i < 26; i++) {
            if (s1check[i] == s2check[i]) {
                matches++;
            }
        }
        int l = 0;
        for (int r = m; r < n; r++) {
            if (matches == 26) return true;
            
            // slide right
            char right = s2.charAt(r);
            int idx = right - 'a';
            s2check[idx]++;

            if (s2check[idx] == s1check[idx]) {
                matches++;
            // extra
            } else if (s1check[idx] + 1 == s2check[idx]) {
                matches--;
            }

            char left = s2.charAt(l);
            idx = left - 'a';
            s2check[idx]--;

            if (s2check[idx] == s1check[idx]) {
                matches++;
            // i removed an important digit
            } else if (s1check[idx] - 1 == s2check[idx]) {
                matches--;
            }
            
            l++;
        }
        return (matches == 26);
    }
}

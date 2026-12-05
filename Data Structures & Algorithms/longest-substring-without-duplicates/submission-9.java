class Solution {
    public int lengthOfLongestSubstring(String s) {
        HashMap<Character, Integer> seen = new HashMap<>();
        int longest = 0;
        int l = 0;
        int n = s.length();
        for (int r = 0; r < n; r++) {
            char key = s.charAt(r);
            if (seen.containsKey(key)) {
                l = Math.max(l, seen.get(key) + 1);
            } 
            seen.put(key, r);
            longest = Math.max(r - l + 1, longest);
        }
        return longest;
    }
}

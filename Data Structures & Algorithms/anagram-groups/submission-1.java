class Solution {
    public String key(String s) {
        int[] ans = new int[26];
        for (char c: s.toCharArray()) {
            ans[c - 'a']++;
        }
        return Arrays.toString(ans);
    }
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> res = new HashMap<>();

        for (String s: strs) {
            String k = key(s);
            res.putIfAbsent(k, new ArrayList<>());
            res.get(k).add(s);
        }

        return new ArrayList<>(res.values());
    }
}

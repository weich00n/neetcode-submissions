class Solution {
    public String minWindow(String s, String t) {
        // also sliding window, need to check if if present using have && need
        HashMap<Character, Integer> sMap = new HashMap<>();
        HashMap<Character, Integer> tMap = new HashMap<>();

        int m = s.length();
        int n = t.length();

        if (n > m) return "";

        int result[] = {-1, -1};
        int minLength = m + 1;
        int l = 0;
        for (char c : t.toCharArray()) {
            tMap.put(c, tMap.getOrDefault(c,0) + 1);
        }
        int need = tMap.size();
        int have = 0;

        for (int r = 0; r < m; r++) {
            char c = s.charAt(r);
            sMap.put(c, sMap.getOrDefault(c, 0) + 1);

            if (tMap.containsKey(c) && tMap.get(c).equals(sMap.get(c))) {
                have++;
            }

            while (have == need) {
                if (r -l + 1 < minLength) {
                    minLength = r - l + 1;
                    result[0] = l;
                    result[1] = r;
                }
                
                char left = s.charAt(l);
                sMap.put(left, sMap.get(left)-1);
                
                if (tMap.containsKey(left) && sMap.get(left) < tMap.get(left)) {
                    have--;
                }
                l++; 
            }
        }

        return minLength == m + 1 ? "" : s.substring(result[0], result[1] + 1);


    }
}

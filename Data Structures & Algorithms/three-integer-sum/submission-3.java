class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < n-2; i++) {
            if (i > 0 && nums[i] == nums[i-1]) {
                continue;
            }
            int l = i + 1;
            int r = n-1;

            while (l < r) {
                int total = nums[l] + nums[r] + nums[i];

                if (total == 0) {
                    List<Integer> ans = new ArrayList<>();
                    ans.add(nums[i]);
                    ans.add(nums[l]);
                    ans.add(nums[r]);
                    res.add(ans);
                    while (l < r && nums[l+1] == nums[l]) {
                        l++;
                    }

                    while (r > l && nums[r-1] == nums[r]) {
                        r--;
                    }
                    l++;
                    r--;
                } else if (total < 0) {
                    l++;
                } else {
                    r--;
                }
            }
        }

        return res;
    }
}

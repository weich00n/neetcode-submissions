class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        Deque<Integer> window= new ArrayDeque<>();
        int res[] = new int[n-k+1];

        int l = 0;
        int r = 0;

        while (r < n) {
            while (!window.isEmpty() && nums[window.getLast()] < nums[r])   {
                window.removeLast();
            }
            window.addLast(r);

            if (l > window.getFirst()) {
                window.removeFirst();
            }

            if (r >= k - 1) {
                res[l] = nums[window.getFirst()];
                l++;
            }
            r++;
        }
        return res;
    }
}

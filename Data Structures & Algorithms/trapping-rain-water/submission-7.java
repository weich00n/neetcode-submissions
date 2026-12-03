class Solution {
    public int trap(int[] height) {
        int n = height.length;
        int leftMax = height[0];
        int rightMax = height[n-1];
        int l = 0;
        int r = n-1; 
        int water = 0;
        
        while (l < r) {
            if (leftMax < rightMax) {
                water += Math.max(leftMax - height[l], 0);
                l++;
                leftMax = Math.max(leftMax, height[l]);
            } else {
                water += Math.max(rightMax - height[r], 0);
                r--;
                rightMax = Math.max(rightMax, height[r]);
            }
        }

        return water;
    }
}

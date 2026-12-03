// 최대한 많은 종류의 포켓몬
// N개 중 N/2개를 가져도됨.

import java.util.HashSet;
import java.util.Set;

class Solution {
    public int solution(int[] nums) {
        int max = nums.length / 2;
        Set<Integer> st = new HashSet<>();
        for ( int num : nums ) {
            st.add(num);
        }
        return Math.min(max, st.size());
    }
}
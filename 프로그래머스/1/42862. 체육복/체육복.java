import java.util.HashSet;
import java.util.Set;

class Solution {
    public int solution(int n, int[] lost, int[] reserve) {    
        Set<Integer> lostSet = new HashSet<>();
        Set<Integer> reserveSet = new HashSet<>();
        
        for (int x : lost) lostSet.add(x);
        for (int y : reserve) reserveSet.add(y);
        
        Set<Integer> intersection = new HashSet<>(lostSet);
        intersection.retainAll(reserveSet);
        lostSet.removeAll(intersection);
        reserveSet.removeAll(intersection);
        
        for (int r : reserveSet) {
            if(lostSet.contains(r-1)) {
                lostSet.remove(r-1);
            } else if (lostSet.contains(r+1)) {
                lostSet.remove(r+1);
            }
        }
        
        return n - lostSet.size();
        
    }
}
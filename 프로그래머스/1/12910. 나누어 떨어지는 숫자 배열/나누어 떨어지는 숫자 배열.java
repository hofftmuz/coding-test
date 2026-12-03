import java.util.*;

class Solution {
    public int[] solution(int[] arr, int divisor) {
        List<Integer> tmp = new ArrayList<>();
        
        for(int val : arr) {
            if ( val % divisor == 0){
                tmp.add(val);
            }
        }
        if (tmp.size() == 0) {
            return new int[]{-1};
        } else {
            int[] answer = new int[tmp.size()];
            Collections.sort(tmp);
            for(int i = 0; i < tmp.size(); i++) {
                answer[i] = tmp.get(i);
            }
            
            return answer;
        }
        
    }
}
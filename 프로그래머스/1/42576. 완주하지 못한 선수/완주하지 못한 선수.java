import java.util.HashMap;
import java.util.Map;


class Solution {
    public String solution(String[] participant, String[] completion) {
        Map<String, Integer> count = new HashMap<>();
        
        // 1. participant의 각 사람 카운트 +1

        for (String person: participant) {
            count.put(person, count.getOrDefault(person, 0) + 1);
        }
        
        // 2. completion의 각 사람 카운트 - 1
        for (String c: completion) {
            count.put(c, count.get(c) -1 );
        }
        
        // 3. 카운트가 1 이상 남은 사람 찾기
        for (Map.Entry<String, Integer> entry: count.entrySet()) {
            if (entry.getValue() > 0) {
                return entry.getKey();
            }
        }
        return "";
    }
}
class Solution {
    boolean solution(String s) {
        int pValue = 0;
        int yValue = 0;
        
        for (int i = 0; i < s.length(); i++) {
            if ( s.charAt(i) == 'p' || s.charAt(i) == 'P') {
                pValue += 1;
            } else if (s.charAt(i) == 'y' || s.charAt(i) == 'Y') {
                yValue += 1;
            }
        }
        return pValue == yValue;
    }
}
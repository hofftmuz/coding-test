class Solution {
    public String solution(String s) {
        // if ( s.length() % 2 == 0) { s.substring(mid-1,mid)}
        // else { mid = charAt(s.length()/2)}
        
        if ( s.length() % 2  == 0 ){
            int mid_idx = s.length() / 2;
            return s.substring(mid_idx-1, mid_idx+1);
        } else {
            int mid_idx = s.length() / 2;
            //return s.charAt(mid_idx);
            return String.valueOf(s.charAt(mid_idx));
        }
    }
}
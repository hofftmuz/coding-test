class Solution {
    public int[] solution(int[] arr) {
        if (arr.length == 1) return new int[]{-1};
        
        int minIndex = 0;
        
        for (int i = 1; i < arr.length; i++) {
            if (arr[minIndex] > arr[i]) {
                minIndex = i;
            }
        }
        
        int[] answer = new int[arr.length-1];
        
        int writeIndex = 0;
        
        for(int i = 0; i < arr.length; i++) {
            if(i != minIndex) {
                answer[writeIndex] = arr[i];
                writeIndex++;
            }
        }
        return answer;
    }
}
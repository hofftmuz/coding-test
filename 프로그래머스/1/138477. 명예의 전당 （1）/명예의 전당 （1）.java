import java.util.PriorityQueue;


class Solution {
    public int[] solution(int k, int[] score) {
        int[] answer = new int[score.length];
        PriorityQueue<Integer> pq = new PriorityQueue<>(); // 최소힙
        
        for (int day = 0; day < score.length; day++) {
            pq.offer(score[day]);
            
            if (pq.size() > k) {
                pq.poll(); // 크기 초과 시 최솟값 제거
            }
            
            answer[day] = pq.peek();
        }
        return answer;
    }
}
import java.util.Arrays;

class Solution {
    public int[] solution(int[] array, int[][] commands) {
        return Arrays.stream(commands)
                    .mapToInt(cmd -> {
                        int [] sliced = Arrays.copyOfRange(array, cmd[0] - 1, cmd [1]);
                        Arrays.sort(sliced);
                        return sliced[cmd[2] - 1];
                    })
                    .toArray();
    }
}
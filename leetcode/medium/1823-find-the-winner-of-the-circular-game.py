r"""1823. Find the Winner of the Circular Game
LeetCode - Medium

There are n friends that are playing a game. The friends are sitting in a circle and are numbered from 1 to n in clockwise order. More formally, moving clockwise from the ith friend brings you to the (i+1)th friend for 1 <= i < n, and moving clockwise from the nth friend brings you to the 1st friend.

The rules of the game are as follows:

Start at the 1st friend.
Count the next k friends in the clockwise direction including the friend you started at. The counting wraps around the circle and may count some friends more than once.
The last friend you counted leaves the circle and loses the game.
If there is still more than one friend in the circle, go back to step 2 starting from the friend immediately clockwise of the friend who just lost and repeat.
Else, the last friend in the circle wins the game.
Given the number of friends, n, and an integer k, return the winner of the game.

Example 1:

Input: n = 5, k = 2
Output: 3
Explanation: Here are the steps of the game:
1) Start at friend 1.
2) Count 2 friends clockwise, which are friends 1 and 2.
3) Friend 2 leaves the circle. Next start is friend 3.
4) Count 2 friends clockwise, which are friends 3 and 4.
5) Friend 4 leaves the circle. Next start is friend 5.
6) Count 2 friends clockwise, which are friends 5 and 1.
7) Friend 1 leaves the circle. Next start is friend 3.
8) Count 2 friends clockwise, which are friends 3 and 5.
9) Friend 5 leaves the circle. Only friend 3 is left, so they are the winner.
Example 2:

Input: n = 6, k = 5
Output: 1
Explanation: The friends leave in this order: 5, 4, 6, 2, 3. The winner is friend 1.

Constraints:

1 <= k <= n <= 500

Solution Approach:

1. **Base Case**:
   - If there is only one person, that person is the winner.

2. **Recursive Case**:
   - If there are `n` people and the elimination number is `k`, the position of the winner can be found using the formula:
     J(n, k) = (J(n-1, k) + k) \% n
   - Where `J(n-1, k)` represents the position of the winner among `n-1` people.

3. **Initial Condition**:
   - When there is only one person left, the winner is at position `0`.

4. **Final Adjustment**:
   - Since the positions are numbered starting from `1` (not `0`), the final position should be adjusted by adding `1` to the result.

Explanation:

1. **Base Case**:
   - If there is only one person (`n = 1`), they are the winner, so return `0`.

2. **Recursive Case**:
   - The function `josephus(n-1, k)` is called to find the winner for `n-1` people. The result is then adjusted by adding `k` and taking modulo `n` to account for the circular nature of the problem.

3. **Final Adjustment**:
   - After computing the position using the Josephus problem formula, add `1` to convert from `0`-based indexing to `1`-based indexing.

This solution is efficient and works within the given constraints, providing the correct position of the winner in O(n) time complexity.
"""

class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        def josephus(n, k):
            if n == 1:
                return 0
            return (josephus(n - 1, k) + k) % n
        
        return josephus(n, k) + 1

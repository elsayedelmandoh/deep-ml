"""2285. Maximum Total Importance of Roads
LeetCode - Medium

You are given an integer n denoting the number of cities in a country. The cities are numbered from 0 to n - 1.

You are also given a 2D integer array roads where roads[i] = [ai, bi] denotes that there exists a bidirectional road connecting cities ai and bi.

You need to assign each city with an integer value from 1 to n, where each value can only be used once. The importance of a road is then defined as the sum of the values of the two cities it connects.

Return the maximum total importance of all roads possible after assigning the values optimally.

Example 1:

Input: n = 5, roads = [[0,1],[1,2],[2,3],[0,2],[1,3],[2,4]]
Output: 43
Explanation: The figure above shows the country and the assigned values of [2,4,5,3,1].
- The road (0,1) has an importance of 2 + 4 = 6.
- The road (1,2) has an importance of 4 + 5 = 9.
- The road (2,3) has an importance of 5 + 3 = 8.
- The road (0,2) has an importance of 2 + 5 = 7.
- The road (1,3) has an importance of 4 + 3 = 7.
- The road (2,4) has an importance of 5 + 1 = 6.
The total importance of all roads is 6 + 9 + 8 + 7 + 7 + 6 = 43.
It can be shown that we cannot obtain a greater total importance than 43.
Example 2:

Input: n = 5, roads = [[0,3],[2,4],[1,3]]
Output: 20
Explanation: The figure above shows the country and the assigned values of [4,3,2,5,1].
- The road (0,3) has an importance of 4 + 5 = 9.
- The road (2,4) has an importance of 2 + 1 = 3.
- The road (1,3) has an importance of 3 + 5 = 8.
The total importance of all roads is 9 + 3 + 8 = 20.
It can be shown that we cannot obtain a greater total importance than 20.

Constraints:

2 <= n <= 5 * 104
1 <= roads.length <= 5 * 104
roads[i].length == 2
0 <= ai, bi <= n - 1
ai != bi
There are no duplicate roads.

Approach:

1. **Calculate the Degree of Each City**:
   - The degree of a city is defined as the number of roads connected to it. We can count this using a dictionary where keys are cities and values are their respective degrees.

2. **Sort Cities Based on Degree**:
   - Sort the cities in descending order based on their degree. This allows us to prioritize assigning higher values to cities that are more connected.

3. **Assign Values to Cities**:
   - Start assigning values from `n` down to `1` based on the sorted order of cities. This ensures that cities with higher degrees (more connections) receive higher values.

4. **Calculate Total Importance**:
   - Iterate through the list of roads. For each road connecting cities `a` and `b`, compute the importance as `values[a] + values[b]` and sum these values to get the total importance.

5. **Edge Cases**:
   - Handle cases where some cities might not have any roads connected to them by assigning them values after all others have been assigned.

Explanation:

- **Step 1**: We use a `defaultdict` to count the number of roads connected to each city (`degree`). This helps us understand the connectivity of each city.

- **Step 2**: We sort the cities based on their degrees in descending order (`sorted_cities`). This allows us to prioritize assigning higher values to cities that are more central in the road network.

- **Step 3**: We assign values to cities (`values`) starting from `n` down to `1` based on their position in the `sorted_cities` list. This ensures that cities with higher degrees (more connections) get higher values.

- **Step 4**: We calculate the total importance of all roads by iterating through the list of roads and summing up the values of the cities each road connects (`total_importance`).
"""
from typing import List

class Solution:
    def maximumImportance(self, n: int, roads: List[List[int]]) -> int:
        from collections import defaultdict
        
        # Calculate the degree of each city
        degree = defaultdict(int)
        for a, b in roads:
            degree[a] += 1
            degree[b] += 1
        
        # Create a list of cities sorted by their degree in descending order
        sorted_cities = sorted(degree.keys(), key=lambda x: degree[x], reverse=True)
        
        # Assign values to cities based on their rank in the sorted list
        values = [0] * n
        current_value = n
        for city in sorted_cities:
            values[city] = current_value
            current_value -= 1
        
        # If some cities have no roads, they will still need values
        remaining_cities = [i for i in range(n) if values[i] == 0]
        for city in remaining_cities:
            values[city] = current_value
            current_value -= 1
        
        # Calculate the total importance of all roads
        total_importance = 0
        for a, b in roads:
            total_importance += values[a] + values[b]
        
        return total_importance

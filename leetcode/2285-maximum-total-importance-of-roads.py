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

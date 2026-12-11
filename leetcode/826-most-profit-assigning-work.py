class Solution:
    def maxProfitAssignment(self, difficulty: List[int], profit: List[int], worker: List[int]) -> int:
        # Combine difficulty and profit into tuples and sort by difficulty
        jobs = sorted(zip(difficulty, profit))
        # Sort workers by their ability
        worker.sort()

        # Initialize pointers and variables
        max_profit = 0
        total_profit = 0
        j = 0

        # Iterate over each worker
        for ability in worker:
            # Update the max profit for the jobs the worker can do
            while j < len(jobs) and jobs[j][0] <= ability:
                max_profit = max(max_profit, jobs[j][1])
                j += 1
            # Add the max profit for this worker to the total profit
            total_profit += max_profit

        return total_profit
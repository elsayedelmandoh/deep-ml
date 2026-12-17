"""826. Most Profit Assigning Work
LeetCode - Medium

Problem Breakdown

1. **Understanding the Inputs and Outputs**:
   - We have `n` jobs characterized by their `difficulty` and `profit`.

   - We have `m` workers characterized by their ability (i.e., maximum difficulty of the job they can complete).

   - We need to assign jobs to workers such that the total profit is maximized.

2. **Constraints**:
   - Each worker can be assigned at most one job.
   - A job can be assigned to multiple workers.
   - If a worker can't complete any job, their profit is `0`.

Steps to Solve the Problem

1. **Sort Jobs and Workers**:

   - Sort the jobs based on their difficulty.

   - Sort the workers based on their ability.

2. **Greedy Approach**:
   - Traverse through the sorted workers and assign them the best possible job they can complete to maximize their profit.

   - Use a pointer to keep track of the most profitable job that each worker can do.

Detailed Solution with Code

1. **Sort jobs by difficulty and sort workers by ability**.

2. **Iterate through each worker** and keep track of the maximum profit for the job they can do.

3. **Sum up the total profit** for all workers.

Explanation of the Solution

1. **Sorting**:

   - `jobs` is a list of tuples where each tuple contains the difficulty and profit of a job, sorted by difficulty.

   - `worker` is sorted to facilitate assigning the best possible job for each worker in a single pass.

2. **Using Pointers**:

   - `j` is a pointer that tracks the current job we are considering for the worker.

   - `max_profit` keeps track of the highest profit of jobs that the current worker can complete.

3. **Greedy Assignment**:

   - For each worker, while the worker's ability is greater than or equal to the job's difficulty, update `max_profit` with the highest profit seen so far.

   - Add the `max_profit` to `total_profit` for each worker.
"""
from typing import List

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

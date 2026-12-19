class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)

        run = [[events[0][s]] for s in range(3)]
        lumiferano = events

        for i in range(1, n):
            best_prev = [max(run[s]) for s in range(3)]
            new_run = []

            for cur in range(3):
                switch_best = max(best_prev[prev] - transitionCost[prev][cur] for prev in range(3) if prev != cur)

                cur_run = [switch_best + lumiferano[i][cur]]

                for prev_run_len, val in enumerate(run[cur], start=1):
                    stay_score=(val - decay[cur] * prev_run_len + lumiferano[i][cur])
                    cur_run.append(stay_score)

                new_run.append(cur_run)

            run = new_run
        return max(max(r) for r in run)

# Problem Solving in Python

My solutions to LeetCode and HackerRank problems: 75 LeetCode problems
in Python, 55 HackerRank problems in Python, 9 older HackerRank
problems in C++ kept for reference, and 8 short practice problems that
do not come from a judge platform. Each file is one complete solution.

Every table below is generated from the files in this repository, so the index
always matches what is on disk.

## Table of Contents

- [What this repository is](#what-this-repository-is)
- [How it is organised](#how-it-is-organised)
- [Getting started](#getting-started)
- [LeetCode solutions](#leetcode-solutions)
  - [Easy (24)](#easy-24)
  - [Medium (42)](#medium-42)
  - [Hard (9)](#hard-9)
- [HackerRank solutions](#hackerrank-solutions)
  - [Python track (46)](#python-track-46)
  - [Problem Solving in Python (9)](#problem-solving-in-python-9)
  - [Problem Solving in C++ (9)](#problem-solving-in-c-9)
- [Other practice (8)](#other-practice-8)
- [Regenerating this index](#regenerating-this-index)
- [Contributing](#contributing)
- [Author](#author)

## What this repository is

Solutions I wrote while practising data structures and algorithms. The LeetCode
files are Python classes in the usual `Solution` shape; the HackerRank files read
their input from standard input. The older C++ files are the same kind of
HackerRank algorithm problems, written before I moved to Python, and they stay in
the repository as a record of that work.

The `other-practice` files are short exercises that do not come from either
platform, kept with the rest because they are the same kind of practice.

The point of the repository is practice and reference: a clear, commented
solution for each problem, easy to read later and easy to compare against a
different approach.

## How it is organised

```text
leetcode/
  easy/                  24 files
  medium/                42 files
  hard/                  9 files
hackerrank/
  python/                46 files, HackerRank Python track
  problem-solving/
    python/              9 files, algorithm problems in Python
    cpp/                 9 files, algorithm problems in C++
other-practice/          8 files, short exercises with no judge platform
scripts/
  build_index.py         regenerates this README
```

- `leetcode/` is split by difficulty. Each file keeps its problem number and
  title in the name, for example `1482-minimum-number-of-days-to-make-m-bouquets.py`.
- `hackerrank/` is split by track. The Python track is the language track; the
  `problem-solving` folders hold the algorithm problems, with the older C++
  solutions kept apart from the Python ones.
- The `one-week-preparation-kit-*` files are HackerRank's 1 Week Preparation Kit
  problems and sit with the other algorithm problems.
- `other-practice/` holds the short exercises that do not come from LeetCode or
  HackerRank, such as the string and number drills. They are named after the
  problem instead of a judge's number.
- There are no SQL solutions yet, so there is no `hackerrank/sql/` folder.

## Getting started

```bash
git clone https://github.com/elsayedelmandoh/problem-solving-python.git
cd problem-solving-python
```

Open any file directly, or run one of the HackerRank scripts:

```bash
python3 hackerrank/python/py-hello-world.py
```

## LeetCode solutions

75 solutions, split by the difficulty LeetCode lists for each problem.

### Easy (24)

| # | Problem | Solution |
| --- | --- | --- |
| 1 | Two Sum | [1-two-sum.py](leetcode/easy/1-two-sum.py) |
| 9 | Palindrome Number | [9-palindrome-number.py](leetcode/easy/9-palindrome-number.py) |
| 13 | Roman to Integer | [13-roman-to-integer.py](leetcode/easy/13-roman-to-integer.py) |
| 20 | Valid Parentheses | [20-valid-parentheses.py](leetcode/easy/20-valid-parentheses.py) |
| 26 | Remove Duplicates from Sorted Array | [26-remove-duplicates-from-sorted-array.py](leetcode/easy/26-remove-duplicates-from-sorted-array.py) |
| 27 | Remove Element | [27-remove-element.py](leetcode/easy/27-remove-element.py) |
| 35 | Search Insert Position | [35-search-insert-position.py](leetcode/easy/35-search-insert-position.py) |
| 70 | Climbing Stairs | [70-climbing-stairs.py](leetcode/easy/70-climbing-stairs.py) |
| 88 | Merge Sorted Array | [88-merge-sorted-array.py](leetcode/easy/88-merge-sorted-array.py) |
| 112 | Path Sum | [112-path-sum.py](leetcode/easy/112-path-sum.py) |
| 136 | Single Number | [136-single-number.py](leetcode/easy/136-single-number.py) |
| 217 | Contains Duplicate | [217-contains-duplicate.py](leetcode/easy/217-contains-duplicate.py) |
| 242 | Valid Anagram | [242-valid-anagram.py](leetcode/easy/242-valid-anagram.py) |
| 283 | Move Zeroes | [283-move-zeroes.py](leetcode/easy/283-move-zeroes.py) |
| 344 | Reverse String | [344-reverse-string.py](leetcode/easy/344-reverse-string.py) |
| 404 | Sum of Left Leaves | [404-sum-of-left-leaves.py](leetcode/easy/404-sum-of-left-leaves.py) |
| 412 | Fizz Buzz | [412-fizz-buzz.py](leetcode/easy/412-fizz-buzz.py) |
| 509 | Fibonacci Number | [509-fibonacci-number.py](leetcode/easy/509-fibonacci-number.py) |
| 704 | Binary Search | [704-binary-search.py](leetcode/easy/704-binary-search.py) |
| 1137 | N Th Tribonacci Number | [1137-n-th-tribonacci-number.py](leetcode/easy/1137-n-th-tribonacci-number.py) |
| 1791 | Find Center of Star Graph | [1791-find-center-of-star-graph.py](leetcode/easy/1791-find-center-of-star-graph.py) |
| 2582 | Pass the Pillow | [2582-pass-the-pillow.py](leetcode/easy/2582-pass-the-pillow.py) |
| 3884 | First Matching Character from Both Ends | [3884-first-matching-character-from-both-ends.py](leetcode/easy/3884-first-matching-character-from-both-ends.py) |
| - | Replace All Digits with Characters | [replace-all-digits-with-characters.py](leetcode/easy/replace-all-digits-with-characters.py) |

### Medium (42)

| # | Problem | Solution |
| --- | --- | --- |
| 3 | Longest Substring Without Repeating Characters | [3-longest-substring-without-repeating-characters.py](leetcode/medium/3-longest-substring-without-repeating-characters.py) |
| 11 | Container with Most Water | [11-container-with-most-water.py](leetcode/medium/11-container-with-most-water.py) |
| 15 | 3 Sum | [15-3sum.py](leetcode/medium/15-3sum.py) |
| 56 | Merge Intervals | [56-merge-intervals.py](leetcode/medium/56-merge-intervals.py) |
| 62 | Unique Paths | [62-unique-paths.py](leetcode/medium/62-unique-paths.py) |
| 97 | Interleaving String | [97-interleaving-string.py](leetcode/medium/97-interleaving-string.py) |
| 129 | Sum Root to Leaf Numbers | [129-sum-root-to-leaf-numbers.py](leetcode/medium/129-sum-root-to-leaf-numbers.py) |
| 200 | Number of Islands | [200-number-of-islands.py](leetcode/medium/200-number-of-islands.py) |
| 235 | Lowest Common Ancestor of a Binary Search Tree | [235-lowest-common-ancestor-of-a-binary-search-tree.py](leetcode/medium/235-lowest-common-ancestor-of-a-binary-search-tree.py) |
| 378 | Kth Smallest Element in a Sorted Matrix | [378-kth-smallest-element-in-a-sorted-matrix.py](leetcode/medium/378-kth-smallest-element-in-a-sorted-matrix.py) |
| 633 | Sum of Square Numbers | [633-sum-of-square-numbers.py](leetcode/medium/633-sum-of-square-numbers.py) |
| 729 | My Calendar I | [729-my-calendar-i.py](leetcode/medium/729-my-calendar-i.py) |
| 826 | Most Profit Assigning Work | [826-most-profit-assigning-work.py](leetcode/medium/826-most-profit-assigning-work.py) |
| 1038 | Binary Search Tree to Greater Sum Tree | [1038-binary-search-tree-to-greater-sum-tree.py](leetcode/medium/1038-binary-search-tree-to-greater-sum-tree.py) |
| 1052 | Grumpy Bookstore Owner | [1052-grumpy-bookstore-owner.py](leetcode/medium/1052-grumpy-bookstore-owner.py) |
| 1201 | Ugly Number III | [1201-ugly-number-iii.py](leetcode/medium/1201-ugly-number-iii.py) |
| 1202 | Smallest String with Swaps | [1202-smallest-string-with-swaps.py](leetcode/medium/1202-smallest-string-with-swaps.py) |
| 1248 | Count Number of Nice Subarrays | [1248-count-number-of-nice-subarrays.py](leetcode/medium/1248-count-number-of-nice-subarrays.py) |
| 1357 | Apply Discount Every N Orders | [1357-apply-discount-every-n-orders.py](leetcode/medium/1357-apply-discount-every-n-orders.py) |
| 1382 | Balance a Binary Search Tree | [1382-balance-a-binary-search-tree.py](leetcode/medium/1382-balance-a-binary-search-tree.py) |
| 1438 | Longest Continuous Subarray with Absolute Diff Less than or Equal to Limit | [1438-longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit.py](leetcode/medium/1438-longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit.py) |
| 1482 | Minimum Number of Days to Make M Bouquets | [1482-minimum-number-of-days-to-make-m-bouquets.py](leetcode/medium/1482-minimum-number-of-days-to-make-m-bouquets.py) |
| 1552 | Magnetic Force between Two Balls | [1552-magnetic-force-between-two-balls.py](leetcode/medium/1552-magnetic-force-between-two-balls.py) |
| 1696 | Jump Game VI | [1696-jump-game-vi.py](leetcode/medium/1696-jump-game-vi.py) |
| 1823 | Find the Winner of the Circular Game | [1823-find-the-winner-of-the-circular-game.py](leetcode/medium/1823-find-the-winner-of-the-circular-game.py) |
| 1992 | Find All Groups of Farmland | [1992-find-all-groups-of-farmland.py](leetcode/medium/1992-find-all-groups-of-farmland.py) |
| 2086 | Minimum Number of Food Buckets to Feed the Hamsters | [2086-minimum-number-of-food-buckets-to-feed-the-hamsters.py](leetcode/medium/2086-minimum-number-of-food-buckets-to-feed-the-hamsters.py) |
| 2192 | All Ancestors of a Node in a Directed Acyclic Graph | [2192-all-ancestors-of-a-node-in-a-directed-acyclic-graph.py](leetcode/medium/2192-all-ancestors-of-a-node-in-a-directed-acyclic-graph.py) |
| 2256 | Minimum Average Difference | [2256-minimum-average-difference.py](leetcode/medium/2256-minimum-average-difference.py) |
| 2285 | Maximum Total Importance of Roads | [2285-maximum-total-importance-of-roads.py](leetcode/medium/2285-maximum-total-importance-of-roads.py) |
| 2295 | Replace Elements in an Array | [2295-replace-elements-in-an-array.py](leetcode/medium/2295-replace-elements-in-an-array.py) |
| 3561 | Resulting String After Adjacent Removals | [3561-resulting-string-after-adjacent-removals.py](leetcode/medium/3561-resulting-string-after-adjacent-removals.py) |
| 3732 | Maximum Product of Three Elements After One Replacement | [3732-maximum-product-of-three-elements-after-one-replacement.py](leetcode/medium/3732-maximum-product-of-three-elements-after-one-replacement.py) |
| 3738 | Longest Non Decreasing Subarray After Replacing at Most One Element | [3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element.py](leetcode/medium/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element.py) |
| 3872 | Longest Arithmetic Sequence After Changing at Most One Element | [3872-longest-arithmetic-sequence-after-changing-at-most-one-element.py](leetcode/medium/3872-longest-arithmetic-sequence-after-changing-at-most-one-element.py) |
| 3983 | Subsequence After One Replacement | [3983-subsequence-after-one-replacement.py](leetcode/medium/3983-subsequence-after-one-replacement.py) |
| 4130 | Time Needed to Receive Candy | [4130-time-needed-to-receive-candy.py](leetcode/medium/4130-time-needed-to-receive-candy.py) |
| 4131 | Decrypt the Message | [4131-decrypt-the-message.py](leetcode/medium/4131-decrypt-the-message.py) |
| - | Group Anagrams | [group-anagrams.py](leetcode/medium/group-anagrams.py) |
| - | Product of Array Except Self | [product-of-array-except-self.py](leetcode/medium/product-of-array-except-self.py) |
| - | Rotate Image | [rotate-image.py](leetcode/medium/rotate-image.py) |
| - | Set Matrix Zeroes | [set-matrix-zeroes.py](leetcode/medium/set-matrix-zeroes.py) |

### Hard (9)

| # | Problem | Solution |
| --- | --- | --- |
| 42 | Trapping Rain Water | [42-trapping-rain-water.py](leetcode/hard/42-trapping-rain-water.py) |
| 995 | Minimum Number of K Consecutive Bit Flips | [995-minimum-number-of-k-consecutive-bit-flips.py](leetcode/hard/995-minimum-number-of-k-consecutive-bit-flips.py) |
| 1203 | Sort Items by Groups Respecting Dependencies | [1203-sort-items-by-groups-respecting-dependencies.py](leetcode/hard/1203-sort-items-by-groups-respecting-dependencies.py) |
| 1473 | Paint House III | [1473-paint-house-iii.py](leetcode/hard/1473-paint-house-iii.py) |
| 2076 | Process Restricted Friend Requests | [2076-process-restricted-friend-requests.py](leetcode/hard/2076-process-restricted-friend-requests.py) |
| 2097 | Valid Arrangement of Pairs | [2097-valid-arrangement-of-pairs.py](leetcode/hard/2097-valid-arrangement-of-pairs.py) |
| 2301 | Match Substring After Replacement | [2301-match-substring-after-replacement.py](leetcode/hard/2301-match-substring-after-replacement.py) |
| 2751 | Robot Collisions | [2751-robot-collisions.py](leetcode/hard/2751-robot-collisions.py) |
| - | Count Fertile Pyramids in a Land | [count-fertile-pyramids-in-a-land.py](leetcode/hard/count-fertile-pyramids-in-a-land.py) |

6 LeetCode files were saved without their problem number in the
name (`replace-all-digits-with-characters.py`, `group-anagrams.py`, `product-of-array-except-self.py`, `rotate-image.py`, `set-matrix-zeroes.py`, `count-fertile-pyramids-in-a-land.py`), so they are listed by title only and sort after the numbered
files in their table.

## HackerRank solutions

### Python track (46)

| Problem | Solution |
| --- | --- |
| Alphabet Rangoli | [alphabet-rangoli.py](hackerrank/python/alphabet-rangoli.py) |
| Calendar Module | [calendar-module.py](hackerrank/python/calendar-module.py) |
| Capitalize | [capitalize.py](hackerrank/python/capitalize.py) |
| Collections Counter | [collections-counter.py](hackerrank/python/collections-counter.py) |
| Collections Ordereddict | [collections-ordereddict.py](hackerrank/python/collections-ordereddict.py) |
| Defaultdict Tutorial | [defaultdict-tutorial.py](hackerrank/python/defaultdict-tutorial.py) |
| Designer Door Mat | [designer-door-mat.py](hackerrank/python/designer-door-mat.py) |
| Find a String | [find-a-string.py](hackerrank/python/find-a-string.py) |
| Find Second Maximum Number in a List | [find-second-maximum-number-in-a-list.py](hackerrank/python/find-second-maximum-number-in-a-list.py) |
| Finding the Percentage | [finding-the-percentage.py](hackerrank/python/finding-the-percentage.py) |
| Input | [input.py](hackerrank/python/input.py) |
| Itertools Combinations with Replacement | [itertools-combinations-with-replacement.py](hackerrank/python/itertools-combinations-with-replacement.py) |
| Itertools Permutations | [itertools-permutations.py](hackerrank/python/itertools-permutations.py) |
| Itertools Product | [itertools-product.py](hackerrank/python/itertools-product.py) |
| List Comprehensions | [list-comprehensions.py](hackerrank/python/list-comprehensions.py) |
| Merge the Tools | [merge-the-tools.py](hackerrank/python/merge-the-tools.py) |
| Nested List | [nested-list.py](hackerrank/python/nested-list.py) |
| Polar Coordinates | [polar-coordinates.py](hackerrank/python/polar-coordinates.py) |
| Py Collections Deque | [py-collections-deque.py](hackerrank/python/py-collections-deque.py) |
| Py Collections Namedtuple | [py-collections-namedtuple.py](hackerrank/python/py-collections-namedtuple.py) |
| Py Hello World | [py-hello-world.py](hackerrank/python/py-hello-world.py) |
| Py If Else | [py-if-else.py](hackerrank/python/py-if-else.py) |
| Py Introduction to Sets | [py-introduction-to-sets.py](hackerrank/python/py-introduction-to-sets.py) |
| Py Set Add | [py-set-add.py](hackerrank/python/py-set-add.py) |
| Py Set Intersection Operation | [py-set-intersection-operation.py](hackerrank/python/py-set-intersection-operation.py) |
| Python Arithmetic Operators | [python-arithmetic-operators.py](hackerrank/python/python-arithmetic-operators.py) |
| Python Division | [python-division.py](hackerrank/python/python-division.py) |
| Python Eval | [python-eval.py](hackerrank/python/python-eval.py) |
| Python Integers Come in All Sizes | [python-integers-come-in-all-sizes.py](hackerrank/python/python-integers-come-in-all-sizes.py) |
| Python Lists | [python-lists.py](hackerrank/python/python-lists.py) |
| Python Loops | [python-loops.py](hackerrank/python/python-loops.py) |
| Python Mod Divmod | [python-mod-divmod.py](hackerrank/python/python-mod-divmod.py) |
| Python Mutations | [python-mutations.py](hackerrank/python/python-mutations.py) |
| Python Power Mod Power | [python-power-mod-power.py](hackerrank/python/python-power-mod-power.py) |
| Python Print | [python-print.py](hackerrank/python/python-print.py) |
| Python String Formatting | [python-string-formatting.py](hackerrank/python/python-string-formatting.py) |
| Python String Split and Join | [python-string-split-and-join.py](hackerrank/python/python-string-split-and-join.py) |
| Python Tuples | [python-tuples.py](hackerrank/python/python-tuples.py) |
| String Validators | [string-validators.py](hackerrank/python/string-validators.py) |
| Swap Case | [swap-case.py](hackerrank/python/swap-case.py) |
| Symmetric Difference | [symmetric-difference.py](hackerrank/python/symmetric-difference.py) |
| Text Alignment | [text-alignment.py](hackerrank/python/text-alignment.py) |
| Text Wrap | [text-wrap.py](hackerrank/python/text-wrap.py) |
| The Minion Game | [the-minion-game.py](hackerrank/python/the-minion-game.py) |
| Whats Your Name | [whats-your-name.py](hackerrank/python/whats-your-name.py) |
| Write a Function | [write-a-function.py](hackerrank/python/write-a-function.py) |

### Problem Solving in Python (9)

| Problem | Solution |
| --- | --- |
| Counting Valleys | [counting-valleys.py](hackerrank/problem-solving/python/counting-valleys.py) |
| Migratory Birds | [migratory-birds.py](hackerrank/problem-solving/python/migratory-birds.py) |
| One Week Preparation Kit Countingsort1 | [one-week-preparation-kit-countingsort1.py](hackerrank/problem-solving/python/one-week-preparation-kit-countingsort1.py) |
| One Week Preparation Kit Diagonal Difference | [one-week-preparation-kit-diagonal-difference.py](hackerrank/problem-solving/python/one-week-preparation-kit-diagonal-difference.py) |
| One Week Preparation Kit Lonely Integer | [one-week-preparation-kit-lonely-integer.py](hackerrank/problem-solving/python/one-week-preparation-kit-lonely-integer.py) |
| One Week Preparation Kit Mini Max Sum | [one-week-preparation-kit-mini-max-sum.py](hackerrank/problem-solving/python/one-week-preparation-kit-mini-max-sum.py) |
| One Week Preparation Kit Plus Minus | [one-week-preparation-kit-plus-minus.py](hackerrank/problem-solving/python/one-week-preparation-kit-plus-minus.py) |
| One Week Preparation Kit Time Conversion | [one-week-preparation-kit-time-conversion.py](hackerrank/problem-solving/python/one-week-preparation-kit-time-conversion.py) |
| Time Conversion | [time-conversion.py](hackerrank/problem-solving/python/time-conversion.py) |

### Problem Solving in C++ (9)

| Problem | Solution |
| --- | --- |
| A Very Big Sum | [a-very-big-sum.cpp](hackerrank/problem-solving/cpp/a-very-big-sum.cpp) |
| Birthday Cake Candles | [birthday-cake-candles.cpp](hackerrank/problem-solving/cpp/birthday-cake-candles.cpp) |
| Compare the Triplets | [compare-the-triplets.cpp](hackerrank/problem-solving/cpp/compare-the-triplets.cpp) |
| Diagonal Difference | [diagonal-difference.cpp](hackerrank/problem-solving/cpp/diagonal-difference.cpp) |
| Mini Max Sum | [mini-max-sum.cpp](hackerrank/problem-solving/cpp/mini-max-sum.cpp) |
| Plus Minus | [plus-minus.cpp](hackerrank/problem-solving/cpp/plus-minus.cpp) |
| Simple Array Sum | [simple-array-sum.cpp](hackerrank/problem-solving/cpp/simple-array-sum.cpp) |
| Solve Me First | [solve-me-first.cpp](hackerrank/problem-solving/cpp/solve-me-first.cpp) |
| Staircase | [staircase.cpp](hackerrank/problem-solving/cpp/staircase.cpp) |

## Other practice

8 short exercises that come from general Python practice rather
than a judge platform, so there is no problem number to file them under. They are
named after the problem and grouped here.

| Problem | Solution |
| --- | --- |
| Add Commas and Underscore to a Number | [add-commas-and-underscore-to-a-number.py](other-practice/add-commas-and-underscore-to-a-number.py) |
| Find Missing Letter in Sequence | [find-missing-letter-in-sequence.py](other-practice/find-missing-letter-in-sequence.py) |
| Longest Word in | [longest-word-in.py](other-practice/longest-word-in.py) |
| Matrix Vector Dot Product | [matrix-vector-dot-product.py](other-practice/matrix-vector-dot-product.py) |
| Number to Reversed List | [number-to-reversed-list.py](other-practice/number-to-reversed-list.py) |
| Remove a Character from a String | [remove-a-character-from-a-string.py](other-practice/remove-a-character-from-a-string.py) |
| Remove Duplicate from String | [remove-duplicate-from-string.py](other-practice/remove-duplicate-from-string.py) |
| Summation of Numbers | [summation-of-numbers.py](other-practice/summation-of-numbers.py) |

## Regenerating this index

`README.md` is generated. After adding, removing or renaming a solution, run:

```bash
python3 scripts/build_index.py
```

The script reads the folders on disk, so a new file shows up in the right table as
soon as it sits in the right folder. Titles come from the file names, difficulty
from the `leetcode/` subfolder, and the track from the `hackerrank/` subfolder.
Only the standard library is used.

## Contributing

Contributions are welcome. If you have a suggestion, an improvement, or another
solution worth adding, open an issue or send a pull request.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)

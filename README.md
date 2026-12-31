<!-- REVISION:START -->
# 🧠 LeetCode Revision Notebook

**38 solved** · 🟢 23 Easy · 🟡 14 Medium · 🔴 1 Hard

**How to revise:** pick a problem, say the approach and complexity out loud, then click *reveal* to check. Open the code only after that.

## Topics

| Topic | Solved |
|---|---|
| [Array](#array) | 12 |
| [String](#string) | 1 |
| [Matrix](#matrix) | 4 |
| [Binary Search](#binary-search) | 2 |
| [Stack](#stack) | 4 |
| [Queue](#queue) | 5 |
| [Dynamic Programming](#dynamic-programming) | 1 |
| [Math](#math) | 1 |
| [Database (SQL)](#database-sql) | 5 |
| [Tree](#tree) | 3 |

## Array

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | 🟢 Easy | <details><summary>reveal</summary>Look up `target - x` in a map before storing `x`<br>Time O(n) avg, space O(n)</details> | [view](0001-two-sum/0001-two-sum.cpp) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | 🟡 Medium | <details><summary>reveal</summary>Sort, fix one, move two pointers inward, skip duplicates<br>Time O(n²), space O(1) extra</details> | [view](0015-3sum/0015-3sum.cpp) |
| 18 | [4Sum](https://leetcode.com/problems/4sum/) | 🟡 Medium | <details><summary>reveal</summary>Sort, fix two, two pointers; use `long long` for the sum<br>Time O(n³), space O(1) extra</details> | [view](0018-4sum/0018-4sum.cpp) |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | 🟢 Easy | <details><summary>reveal</summary>Slow pointer marks the last unique value<br>Time O(n), space O(1)</details> | [view](0026-remove-duplicates-from-sorted-array/0026-remove-duplicates-from-sorted-array.cpp) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | 🟡 Medium | <details><summary>reveal</summary>Kadane: reset the running sum when it drops below 0<br>Time O(n), space O(1)</details> | [view](0053-maximum-subarray/0053-maximum-subarray.cpp) |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | 🟡 Medium | <details><summary>reveal</summary>Dutch National Flag: `low`, `mid`, `high`<br>Time O(n), space O(1)</details> | [view](0075-sort-colors/0075-sort-colors.cpp) |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | 🟢 Easy | <details><summary>reveal</summary>Boyer-Moore voting, then verify the candidate<br>Time O(n), space O(1)</details> | [view](0169-majority-element/0169-majority-element.cpp) |
| 189 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | 🟡 Medium | <details><summary>reveal</summary>Reverse all, then the first k, then the rest (`k %= n`)<br>Time O(n), space O(1)</details> | [view](0189-rotate-array/0189-rotate-array.cpp) |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | 🟢 Easy | <details><summary>reveal</summary>XOR all indices and values; pairs cancel<br>Time O(n), space O(1)</details> | [view](0268-missing-number/0268-missing-number.cpp) |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | 🟢 Easy | <details><summary>reveal</summary>Find the first zero, swap later non-zeros into it<br>Time O(n), space O(1)</details> | [view](0283-move-zeroes/0283-move-zeroes.cpp) |
| 485 | [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) | 🟢 Easy | <details><summary>reveal</summary>Current streak and best streak; reset on 0<br>Time O(n), space O(1)</details> | [view](0485-max-consecutive-ones/0485-max-consecutive-ones.cpp) |
| 2149 | [Rearrange Array Elements by Sign](https://leetcode.com/problems/rearrange-array-elements-by-sign/) | 🟡 Medium | <details><summary>reveal</summary>Positives go to even indices, negatives to odd<br>Time O(n), space O(n)</details> | [view](2149-rearrange-array-elements-by-sign/2149-rearrange-array-elements-by-sign.cpp) |

## String

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | 🟡 Medium | <details><summary>reveal</summary>Grow right; shrink left until the duplicate is gone<br>Time O(n) avg, space O(k)</details> | [view](0003-longest-substring-without-repeating-characters/0003-longest-substring-without-repeating-characters.cpp) |

## Matrix

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | 🟡 Medium | <details><summary>reveal</summary>Transpose, then reverse every row<br>Time O(n²), space O(1)</details> | [view](0048-rotate-image/0048-rotate-image.cpp) |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | 🟡 Medium | <details><summary>reveal</summary>Use first row and column as markers, plus `col0`<br>Time O(mn), space O(1)</details> | [view](0073-set-matrix-zeroes/0073-set-matrix-zeroes.cpp) |
| 118 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | 🟢 Easy | <details><summary>reveal</summary>Build each row as nCr: `ans = ans*(row-col)/col`<br>Time O(n²), space O(1) extra</details> | [view](0118-pascals-triangle/0118-pascals-triangle.cpp) |
| 119 | [Pascal's Triangle II](https://leetcode.com/problems/pascals-triangle-ii/) | 🟢 Easy | <details><summary>reveal</summary>One row of nCr values, built left to right<br>Time O(n), space O(1) extra</details> | [view](0119-pascals-triangle-ii/0119-pascals-triangle-ii.cpp) |

## Binary Search

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | 🟢 Easy | <details><summary>reveal</summary>Lower bound: when the loop ends, `low` is the answer<br>Time O(log n), space O(1)</details> | [view](0035-search-insert-position/0035-search-insert-position.cpp) |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | 🟢 Easy | <details><summary>reveal</summary>Classic `low <= high`; compare with `mid`<br>Time O(log n), space O(1)</details> | [view](704.%20Binary%20Search) |

## Stack

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | 🟢 Easy | <details><summary>reveal</summary>Push openers; each closer must match the top<br>Time O(n), space O(n)</details> | [view](0020-valid-parentheses/0020-valid-parentheses.cpp) |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | 🟡 Medium | <details><summary>reveal</summary>Push numbers; on an operator pop `b`, then `a`<br>Time O(n), space O(n)</details> | [view](0150-evaluate-reverse-polish-notation/0150-evaluate-reverse-polish-notation.cpp) |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | 🔴 Hard | <details><summary>reveal</summary>On `(` save result and sign; on `)` combine them<br>Time O(n), space O(n)</details> | [view](0224-basic-calculator/0224-basic-calculator.cpp) |
| 682 | [Baseball Game](https://leetcode.com/problems/baseball-game/) | 🟢 Easy | <details><summary>reveal</summary>Hand-made linked-list stack of scores<br>Time O(n), space O(n)</details> | [view](0682-baseball-game/0682-baseball-game.cpp) |

## Queue

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | 🟢 Easy | <details><summary>reveal</summary>Push into q2, drain q1 behind it, swap<br>Time push O(n), pop O(1), space O(n)</details> | [view](0225-implement-stack-using-queues/0225-implement-stack-using-queues.cpp) |
| 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | 🟢 Easy | <details><summary>reveal</summary>Refill the out-stack only when it is empty<br>Time amortized O(1), space O(n)</details> | [view](0232-implement-queue-using-stacks/0232-implement-queue-using-stacks.cpp) |
| 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | 🟡 Medium | <details><summary>reveal</summary>Wrap indices with `% capacity` and keep a count<br>Time O(1) per op, space O(k)</details> | [view](0622-design-circular-queue/0622-design-circular-queue.cpp) |
| 1700 | [Number of Students Unable to Eat Lunch](https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/) | 🟢 Easy | <details><summary>reveal</summary>Simulate; stop once everyone left has refused<br>Time O(n²) worst, space O(n)</details> | [view](1700-number-of-students-unable-to-eat-lunch/1700-number-of-students-unable-to-eat-lunch.cpp) |
| 2073 | [Time Needed to Buy Tickets](https://leetcode.com/problems/time-needed-to-buy-tickets/) | 🟢 Easy | <details><summary>reveal</summary>Up to k: `min(t[i], t[k])`; after k: `min(t[i], t[k]-1)`<br>Time O(n), space O(1)</details> | [view](2073-time-needed-to-buy-tickets/2073-time-needed-to-buy-tickets.cpp) |

## Dynamic Programming

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | 🟢 Easy | <details><summary>reveal</summary>Fibonacci with two variables<br>Time O(n), space O(1)</details> | [view](0070-climbing-stairs/0070-climbing-stairs.cpp) |

## Math

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | 🟢 Easy | <details><summary>reveal</summary>Reverse the number and compare; negatives fail<br>Time O(log x), space O(1)</details> | [view](0009-palindrome-number/0009-palindrome-number.cpp) |

## Database (SQL)

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 175 | [Combine Two Tables](https://leetcode.com/problems/combine-two-tables/) | 🟢 Easy | <details><summary>reveal</summary>`LEFT JOIN` keeps people without an address</details> | [view](0175-combine-two-tables/0175-combine-two-tables.sql) |
| 176 | [Second Highest Salary](https://leetcode.com/problems/second-highest-salary/) | 🟡 Medium | <details><summary>reveal</summary>`MAX` of salaries below the overall `MAX`</details> | [view](0176-second-highest-salary/0176-second-highest-salary.sql) |
| 181 | [Employees Earning More Than Their Managers](https://leetcode.com/problems/employees-earning-more-than-their-managers/) | 🟢 Easy | <details><summary>reveal</summary>Self join employee to manager</details> | [view](0181-employees-earning-more-than-their-managers/0181-employees-earning-more-than-their-managers.sql) |
| 184 | [Department Highest Salary](https://leetcode.com/problems/department-highest-salary/) | 🟡 Medium | <details><summary>reveal</summary>Correlated subquery for each department's max</details> | [view](0184-department-highest-salary/0184-department-highest-salary.sql) |
| 570 | [Managers with at Least 5 Direct Reports](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/) | 🟡 Medium | <details><summary>reveal</summary>Self join, `GROUP BY` manager, `HAVING COUNT(*) >= 5`</details> | [view](0570-managers-with-at-least-5-direct-reports/0570-managers-with-at-least-5-direct-reports.sql) |

## Tree

| # | Problem | Level | Approach | Code |
|--:|---|---|---|---|
| 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | 🟢 Easy | <details><summary>reveal</summary>Push nodes while going left; then pop, record the value and move right<br>Time O(n), space O(h), where h is tree height</details> | [view](0094-binary-tree-inorder-traversal/0094-binary-tree-inorder-traversal.cpp) |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | 🟢 Easy | <details><summary>reveal</summary>Pop a node and record it, then push right before left so left is processed first<br>Time O(n), space O(h), where h is tree height</details> | [view](0144-binary-tree-preorder-traversal/0144-binary-tree-preorder-traversal.cpp) |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | 🟢 Easy | <details><summary>reveal</summary>Two stacks: visit root, right, left into the second stack, then pop it to get left, right, root<br>Time O(n), space O(n)</details> | [view](0145-binary-tree-postorder-traversal/0145-binary-tree-postorder-traversal.cpp) |

<!-- REVISION:END -->

from collections import deque
import heapq


def find_min(a):
    if not a:
        raise ValueError("empty")
    best = a[0]
    for x in a[1:]:
        if x < best:
            best = x
    return best


def count_even(a):
    count = 0
    for x in a:
        if x % 2 == 0:
            count += 1
    return count


def is_sorted(a):
    for i in range(len(a) - 1):
        if a[i] > a[i + 1]:
            return False
    return True


def reverse_array(a):
    res = list(a)
    l, r = 0, len(res) - 1
    while l < r:
        res[l], res[r] = res[r], res[l]
        l += 1
        r -= 1
    return res


def second_largest(a):
    first = None
    second = None
    for x in a:
        if first is None or x > first:
            if first is not None and x != first:
                second = first
            first = x
        elif x != first and (second is None or x > second):
            second = x
    return second


def remove_duplicates(a):
    seen = set()
    res = []
    for x in a:
        if x not in seen:
            seen.add(x)
            res.append(x)
    return res


def is_palindrome(s):
    s = s.lower()
    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True


def first_unique_char(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in s:
        if freq[ch] == 1:
            return ch
    return None


class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt


def linked_list_search(head, target):
    cur = head
    while cur is not None:
        if cur.val == target:
            return True
        cur = cur.next
    return False


def reverse_linked_list(head):
    prev = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def valid_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0


class QueueTwoStacks:
    def __init__(self):
        self.in_st = []
        self.out_st = []

    def enqueue(self, x):
        self.in_st.append(x)

    def dequeue(self):
        if not self.out_st:
            while self.in_st:
                self.out_st.append(self.in_st.pop())
        if not self.out_st:
            raise IndexError("empty")
        return self.out_st.pop()

    def is_empty(self):
        return not self.in_st and not self.out_st


def binary_search(a, x):
    left, right = 0, len(a) - 1
    while left <= right:
        mid = (left + right) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def first_position(a, x):
    left, right = 0, len(a) - 1
    ans = -1
    while left <= right:
        mid = (left + right) // 2
        if a[mid] == x:
            ans = mid
            right = mid - 1
        elif a[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return ans


def most_frequent(a):
    if not a:
        return None
    freq = {}
    best_item = a[0]
    best_count = 0
    for x in a:
        freq[x] = freq.get(x, 0) + 1
        if freq[x] > best_count:
            best_count = freq[x]
            best_item = x
    return best_item


def bubble_sort_count(a):
    arr = list(a)
    n = len(arr)
    comparisons = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr, comparisons


def selection_sort(a):
    arr = list(a)
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


class BSTNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def bst_insert(root, val):
    if root is None:
        return BSTNode(val)
    if val < root.val:
        root.left = bst_insert(root.left, val)
    else:
        root.right = bst_insert(root.right, val)
    return root


def bst_inorder(root, out=None):
    if out is None:
        out = []
    if root is not None:
        bst_inorder(root.left, out)
        out.append(root.val)
        bst_inorder(root.right, out)
    return out


def bfs(g, start):
    seen = {start}
    q = deque([start])
    order = []
    while q:
        v = q.popleft()
        order.append(v)
        for u in g[v]:
            if u not in seen:
                seen.add(u)
                q.append(u)
    return order


def dfs(g, start):
    seen = set()
    order = []

    def visit(v):
        seen.add(v)
        order.append(v)
        for u in g[v]:
            if u not in seen:
                visit(u)

    visit(start)
    return order


def dijkstra(g, start):
    dist = {v: float("inf") for v in g}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, v = heapq.heappop(pq)
        if d > dist[v]:
            continue
        for u, w in g[v]:
            if d + w < dist[u]:
                dist[u] = d + w
                heapq.heappush(pq, (dist[u], u))
    return dist


def subset_sum(nums, target):
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for s in range(target, x - 1, -1):
            if dp[s - x]:
                dp[s] = True
    return dp[target]


def pair_sum(a, target):
    l, r = 0, len(a) - 1
    while l < r:
        total = a[l] + a[r]
        if total == target:
            return (l, r)
        if total < target:
            l += 1
        else:
            r -= 1
    return None


def max_subarray_sum_k(a, k):
    if k <= 0 or k > len(a):
        return None
    window = sum(a[:k])
    best = window
    for i in range(k, len(a)):
        window += a[i] - a[i - k]
        if window > best:
            best = window
    return best


if __name__ == "__main__":
    print("min:", find_min([4, 9, 2, 11, 5]))
    print("even:", count_even([1, 2, 3, 4, 6]))
    print("sorted:", is_sorted([1, 2, 2, 5]))
    print("reverse:", reverse_array([1, 2, 3, 4]))
    print("second_largest:", second_largest([4, 9, 2, 11, 9]))
    print("dedup:", remove_duplicates([1, 2, 2, 3, 1, 4]))
    print("palindrome:", is_palindrome("Level"))
    print("first_unique:", first_unique_char("abacabad"))

    head = Node(1, Node(2, Node(3)))
    print("ll_search:", linked_list_search(head, 2))
    head = reverse_linked_list(head)
    print("ll_reversed_head:", head.val)
    print("brackets:", valid_brackets("([{}])"), valid_brackets("([)]"))

    q = QueueTwoStacks()
    q.enqueue(10)
    q.enqueue(20)
    print("queue_2_stacks:", q.dequeue(), q.dequeue())

    print("bin_search 14:", binary_search([2, 4, 6, 8, 10, 12, 14, 16], 14))
    print("first_pos 3:", first_position([1, 3, 3, 3, 5], 3))
    print("most_freq:", most_frequent([1, 2, 2, 3, 2, 1]))
    print("bubble:", bubble_sort_count([5, 2, 4, 1, 3]))
    print("selection:", selection_sort([7, 3, 5, 3, 1]))

    root = None
    for v in [8, 3, 10, 1, 6, 14, 4]:
        root = bst_insert(root, v)
    print("bst_inorder:", bst_inorder(root))

    h = []
    for x in [4, 7, 2, 9, 1]:
        heapq.heappush(h, x)
    print("min_heap:", h)

    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "D", "E"],
        "D": ["B", "C", "E"],
        "E": ["C", "D"],
    }
    print("bfs:", bfs(graph, "A"))
    print("dfs:", dfs(graph, "A"))

    wgraph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    print("dijkstra:", dijkstra(wgraph, "A"))
    print("subset_sum:", subset_sum([3, 34, 4, 12, 5, 2], 9))
    print("pair_sum:", pair_sum([1, 3, 5, 7, 9], 12))
    print("max_subarray_k:", max_subarray_sum_k([2, 1, 5, 1, 3, 2], 3))

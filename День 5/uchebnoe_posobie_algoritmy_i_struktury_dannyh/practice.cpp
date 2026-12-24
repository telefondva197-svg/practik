#include <algorithm>
#include <cctype>
#include <iostream>
#include <limits>
#include <queue>
#include <stack>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;

int findMin(const vector<int>& a) {
    if (a.empty()) throw invalid_argument("empty");
    int best = a[0];
    for (int x : a) {
        if (x < best) best = x;
    }
    return best;
}

int countEven(const vector<int>& a) {
    int count = 0;
    for (int x : a) {
        if (x % 2 == 0) count++;
    }
    return count;
}

bool isSorted(const vector<int>& a) {
    for (size_t i = 0; i + 1 < a.size(); ++i) {
        if (a[i] > a[i + 1]) return false;
    }
    return true;
}

vector<int> reverseArray(vector<int> a) {
    int l = 0;
    int r = (int)a.size() - 1;
    while (l < r) {
        swap(a[l], a[r]);
        l++;
        r--;
    }
    return a;
}

int secondLargest(const vector<int>& a) {
    bool hasFirst = false;
    bool hasSecond = false;
    int first = 0;
    int second = 0;
    for (int x : a) {
        if (!hasFirst || x > first) {
            if (hasFirst && x != first) {
                second = first;
                hasSecond = true;
            }
            first = x;
            hasFirst = true;
        } else if (x != first && (!hasSecond || x > second)) {
            second = x;
            hasSecond = true;
        }
    }
    if (!hasSecond) throw invalid_argument("no second largest");
    return second;
}

vector<int> removeDuplicates(const vector<int>& a) {
    unordered_set<int> seen;
    vector<int> res;
    for (int x : a) {
        if (!seen.count(x)) {
            seen.insert(x);
            res.push_back(x);
        }
    }
    return res;
}

bool isPalindrome(const string& s) {
    int l = 0;
    int r = (int)s.size() - 1;
    while (l < r) {
        if (tolower((unsigned char)s[l]) != tolower((unsigned char)s[r])) {
            return false;
        }
        l++;
        r--;
    }
    return true;
}

char firstUniqueChar(const string& s) {
    unordered_map<char, int> freq;
    for (char c : s) freq[c]++;
    for (char c : s) {
        if (freq[c] == 1) return c;
    }
    return '\0';
}

struct Node {
    int val;
    Node* next;
    Node(int v, Node* n = nullptr) : val(v), next(n) {}
};

bool linkedListSearch(Node* head, int target) {
    Node* cur = head;
    while (cur != nullptr) {
        if (cur->val == target) return true;
        cur = cur->next;
    }
    return false;
}

Node* reverseLinkedList(Node* head) {
    Node* prev = nullptr;
    Node* current = head;
    while (current != nullptr) {
        Node* nxt = current->next;
        current->next = prev;
        prev = current;
        current = nxt;
    }
    return prev;
}

bool validBrackets(const string& s) {
    stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') {
            st.push(c);
        } else if (c == ')' || c == ']' || c == '}') {
            if (st.empty()) return false;
            char top = st.top();
            if ((c == ')' && top != '(') ||
                (c == ']' && top != '[') ||
                (c == '}' && top != '{')) {
                return false;
            }
            st.pop();
        }
    }
    return st.empty();
}

class QueueTwoStacks {
private:
    stack<int> inSt;
    stack<int> outSt;
public:
    void enqueue(int x) {
        inSt.push(x);
    }

    int dequeue() {
        if (outSt.empty()) {
            while (!inSt.empty()) {
                outSt.push(inSt.top());
                inSt.pop();
            }
        }
        if (outSt.empty()) throw runtime_error("empty");
        int v = outSt.top();
        outSt.pop();
        return v;
    }
};

int binarySearch(const vector<int>& a, int x) {
    int l = 0, r = (int)a.size() - 1;
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (a[m] == x) return m;
        if (a[m] < x) l = m + 1;
        else r = m - 1;
    }
    return -1;
}

int firstPosition(const vector<int>& a, int x) {
    int l = 0, r = (int)a.size() - 1, ans = -1;
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (a[m] == x) {
            ans = m;
            r = m - 1;
        } else if (a[m] < x) {
            l = m + 1;
        } else {
            r = m - 1;
        }
    }
    return ans;
}

int mostFrequent(const vector<int>& a) {
    if (a.empty()) throw invalid_argument("empty");
    unordered_map<int, int> freq;
    int bestItem = a[0];
    int bestCount = 0;
    for (int x : a) {
        freq[x]++;
        if (freq[x] > bestCount) {
            bestCount = freq[x];
            bestItem = x;
        }
    }
    return bestItem;
}

int bubbleSortCount(vector<int>& a) {
    int n = (int)a.size();
    int comps = 0;
    for (int i = 0; i < n; ++i) {
        bool swapped = false;
        for (int j = 0; j < n - 1 - i; ++j) {
            comps++;
            if (a[j] > a[j + 1]) {
                swap(a[j], a[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) break;
    }
    return comps;
}

void selectionSort(vector<int>& a) {
    int n = (int)a.size();
    for (int i = 0; i < n; ++i) {
        int minIdx = i;
        for (int j = i + 1; j < n; ++j) {
            if (a[j] < a[minIdx]) minIdx = j;
        }
        swap(a[i], a[minIdx]);
    }
}

struct BSTNode {
    int val;
    BSTNode* left;
    BSTNode* right;
    BSTNode(int v) : val(v), left(nullptr), right(nullptr) {}
};

BSTNode* bstInsert(BSTNode* root, int val) {
    if (!root) return new BSTNode(val);
    if (val < root->val) root->left = bstInsert(root->left, val);
    else root->right = bstInsert(root->right, val);
    return root;
}

void bstInorder(BSTNode* root, vector<int>& out) {
    if (!root) return;
    bstInorder(root->left, out);
    out.push_back(root->val);
    bstInorder(root->right, out);
}

void bstFree(BSTNode* root) {
    if (!root) return;
    bstFree(root->left);
    bstFree(root->right);
    delete root;
}

vector<int> bfs(const vector<vector<int>>& g, int start) {
    vector<bool> seen(g.size(), false);
    queue<int> q;
    vector<int> order;
    seen[start] = true;
    q.push(start);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        order.push_back(v);
        for (int u : g[v]) {
            if (!seen[u]) {
                seen[u] = true;
                q.push(u);
            }
        }
    }
    return order;
}

void dfsVisit(const vector<vector<int>>& g, int v, vector<bool>& seen, vector<int>& order) {
    seen[v] = true;
    order.push_back(v);
    for (int u : g[v]) {
        if (!seen[u]) dfsVisit(g, u, seen, order);
    }
}

vector<int> dfs(const vector<vector<int>>& g, int start) {
    vector<bool> seen(g.size(), false);
    vector<int> order;
    dfsVisit(g, start, seen, order);
    return order;
}

vector<int> dijkstra(const vector<vector<pair<int, int>>>& g, int start) {
    const int INF = numeric_limits<int>::max();
    vector<int> dist(g.size(), INF);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    dist[start] = 0;
    pq.push({0, start});
    while (!pq.empty()) {
        auto [d, v] = pq.top();
        pq.pop();
        if (d > dist[v]) continue;
        for (auto [u, w] : g[v]) {
            if (d + w < dist[u]) {
                dist[u] = d + w;
                pq.push({dist[u], u});
            }
        }
    }
    return dist;
}

bool subsetSum(const vector<int>& nums, int target) {
    vector<bool> dp(target + 1, false);
    dp[0] = true;
    for (int x : nums) {
        for (int s = target; s >= x; --s) {
            if (dp[s - x]) dp[s] = true;
        }
    }
    return dp[target];
}

pair<int, int> pairSum(const vector<int>& a, int target) {
    int l = 0, r = (int)a.size() - 1;
    while (l < r) {
        int total = a[l] + a[r];
        if (total == target) return {l, r};
        if (total < target) l++;
        else r--;
    }
    return {-1, -1};
}

int maxSubarraySumK(const vector<int>& a, int k) {
    if (k <= 0 || k > (int)a.size()) throw invalid_argument("bad k");
    int window = 0;
    for (int i = 0; i < k; ++i) window += a[i];
    int best = window;
    for (int i = k; i < (int)a.size(); ++i) {
        window += a[i] - a[i - k];
        if (window > best) best = window;
    }
    return best;
}

int main() {
    cout << "min: " << findMin({4, 9, 2, 11, 5}) << "\n";
    cout << "even: " << countEven({1, 2, 3, 4, 6}) << "\n";
    cout << "sorted: " << isSorted({1, 2, 2, 5}) << "\n";
    cout << "second: " << secondLargest({4, 9, 2, 11, 9}) << "\n";
    cout << "palindrome: " << isPalindrome("Level") << "\n";
    cout << "unique: " << firstUniqueChar("abacabad") << "\n";
    cout << "brackets: " << validBrackets("([{}])") << " " << validBrackets("([)]") << "\n";

    Node* head = new Node(1, new Node(2, new Node(3)));
    cout << "ll_search: " << linkedListSearch(head, 2) << "\n";
    head = reverseLinkedList(head);
    cout << "ll_head: " << head->val << "\n";
    while (head) {
        Node* tmp = head;
        head = head->next;
        delete tmp;
    }

    QueueTwoStacks q;
    q.enqueue(10);
    q.enqueue(20);
    cout << "queue: " << q.dequeue() << " " << q.dequeue() << "\n";

    cout << "bin_search 14: " << binarySearch({2, 4, 6, 8, 10, 12, 14, 16}, 14) << "\n";
    cout << "first_pos 3: " << firstPosition({1, 3, 3, 3, 5}, 3) << "\n";
    cout << "most_freq: " << mostFrequent({1, 2, 2, 3, 2, 1}) << "\n";

    vector<int> b = {5, 2, 4, 1, 3};
    int comps = bubbleSortCount(b);
    cout << "bubble comps: " << comps << "\n";

    vector<int> sel = {7, 3, 5, 3, 1};
    selectionSort(sel);
    cout << "selection first/last: " << sel.front() << " " << sel.back() << "\n";

    BSTNode* root = nullptr;
    for (int v : {8, 3, 10, 1, 6, 14, 4}) root = bstInsert(root, v);
    vector<int> ino;
    bstInorder(root, ino);
    cout << "bst size: " << ino.size() << " min: " << ino.front() << " max: " << ino.back() << "\n";
    bstFree(root);

    vector<vector<int>> g = {{1, 2}, {0, 3}, {0, 3, 4}, {1, 2, 4}, {2, 3}};
    auto bo = bfs(g, 0);
    auto df = dfs(g, 0);
    cout << "bfs len: " << bo.size() << " dfs len: " << df.size() << "\n";

    vector<vector<pair<int, int>>> wg = {
        {{1, 4}, {2, 1}},
        {{3, 1}},
        {{1, 2}, {3, 5}},
        {}
    };
    auto d = dijkstra(wg, 0);
    cout << "dijkstra A->D: " << d[3] << "\n";

    cout << "subset_sum: " << subsetSum({3, 34, 4, 12, 5, 2}, 9) << "\n";
    auto p = pairSum({1, 3, 5, 7, 9}, 12);
    cout << "pair_sum: " << p.first << " " << p.second << "\n";
    cout << "max_subarray_k: " << maxSubarraySumK({2, 1, 5, 1, 3, 2}, 3) << "\n";
    return 0;
}

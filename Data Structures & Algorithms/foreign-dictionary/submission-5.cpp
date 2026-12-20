class Solution {
public:
    pair<char, char> getEdge(string& s1, string& s2) {
        int n = s1.size();
        int m = s2.size();

        int idx = -1;
        for (int i = 0; i < min(n, m); i++)
            if (s1[i] != s2[i]) {
                idx = i;
                break;
            }
        
        if (idx == -1) return {-1, -1};

        return {s1[idx], s2[idx]};
    }

    string foreignDictionary(vector<string>& words) {
        unordered_map<char, unordered_set<char>> adj;
        unordered_map<char, int> inDegree;

        int n = words.size();

        for (string& word : words)
            for (char ch : word)
                adj[ch];
        
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                auto edge = getEdge(words[i], words[j]);
                if (edge.first == -1) {
                    if (words[i].size() > words[j].size()) return "";
                    continue;
                }
                if (adj[edge.first].count(edge.second)) continue;
                adj[edge.first].insert(edge.second);
                inDegree[edge.second]++;
            }
        }

        string ans = "";
        queue<char> q;

        for (auto& it : adj) {
            if (inDegree[it.first] == 0)
                q.push(it.first);
        }

        while (!q.empty()) {
            char cur = q.front(); q.pop();
            cout << cur << " ";
            ans.push_back(cur);
            for (char nbr : adj[cur]) {
                inDegree[nbr]--;
                if (inDegree[nbr] == 0)
                    q.push(nbr);
            }
        }

        if (ans.size() < adj.size()) return "";
        return ans;
    }
};

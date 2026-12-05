class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = {}
        emailToName = {}
        
        for account in accounts:
            name = account[0]
            first_email = account[1]
            if first_email not in graph:
                graph[first_email] = []
            emailToName[first_email] = name
            for email in account[2:]:
                if email not in graph:
                    graph[email] = []
                graph[first_email].append(email)
                graph[email].append(first_email)
                emailToName[email] = name
        
        visited = set()
        
        def dfs(email, component):
            visited.add(email)
            component.append(email)
            for neighbor in graph[email]:
                if neighbor not in visited:
                    dfs(neighbor, component)
        
        res = []
        for email in graph:
            if email not in visited:
                component = []
                dfs(email, component)
                res.append([emailToName[email]] + sorted(component))
        
        return res
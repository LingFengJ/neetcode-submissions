class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def dfs(curr, i, cum):
            if cum == target:
                res.append(curr.copy())
                return 
            
            s = set()
            for j in range(i, len(candidates)):
                if cum + candidates[j] > target:
                    return
                elif candidates[j] not in s:
                    curr.append(candidates[j])
                    dfs(curr, j + 1, cum + candidates[j])
                    curr.pop()
                    s.add(candidates[j])
                    #dfs(curr, j+1, cum)
        
        dfs([], 0, 0)
        return res
        # return list(set([tuple(el) for el in res]))
                

                
                
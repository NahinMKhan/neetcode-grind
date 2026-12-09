class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Map each sorted signature to a list of its original anagrams
        groups = {}
        
        for word in strs:
            # 1. Create the sorted signature key
            key = "".join(sorted(word))
            
            # 2. If we haven't seen this key yet, initialize an empty list
            if key not in groups:
                groups[key] = []
                
            # 3. Append the original word directly to its group
            groups[key].append(word)
            
        # 4. Return all grouped lists
        return list(groups.values())

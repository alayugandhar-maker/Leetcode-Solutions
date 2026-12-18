class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        max_ones=0
        idx=0
        for i in range(len(mat)):
            cnt_ones=0
            for j in range(len(mat[i])):
                cnt_ones+=mat[i][j]
            if cnt_ones>max_ones:
                max_ones=cnt_ones 
                idx=i 
        return [idx,max_ones]
        
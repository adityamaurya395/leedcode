class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m=len(matrix)
        n=len(matrix[0])
        low=0
        high=n*m-1
        while(low<=high):
            mid=(low+high)//2
            value=matrix[mid//n][mid%n]
            if (value==target):
                return True
                break 
            elif (value<target):
                low=mid+1
            else:
                high=mid-1
        
        return False                
        
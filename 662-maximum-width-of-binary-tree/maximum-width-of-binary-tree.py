# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def widthOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """

        if root is None:
            return 0

        que = deque()
        que.append((root,0))

        maxi = 0

        while que:
            lenthg = len(que)

            i = que[0][1]
            j = que[-1][1]

            maxi = max(maxi,j-i+1)

            for i in range(lenthg):

                curr ,idx= que.popleft()
                if curr.left:
                    que.append((curr.left,2*idx+1))

                if curr.right:
                    que.append(((curr.right,2*idx+2)))
        return maxi
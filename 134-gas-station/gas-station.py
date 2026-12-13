class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        if sum(gas)<sum(cost):
            return -1
        c_i=0
        c_s=0
        for i in range(len(gas)):
            c_s+=gas[i]-cost[i]
            if c_s<0:
                c_i=i+1
                c_s=0
        return c_i
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        op = []
        for o in operations:
            if o.isdigit() or o[0] == '-':
                op.append(int(o))
            
            if o == 'C':
                op.pop()

            if o == '+':
                sum_num = op[-1] + op[-2]
                op.append(sum_num)
            if o == 'D':
                op.append(op[-1]*2)
            
        
        return sum(op)
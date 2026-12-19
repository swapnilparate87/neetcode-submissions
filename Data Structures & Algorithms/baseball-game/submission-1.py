class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []

        for i in operations:
            if i == "+":
                add =  int(record[-1])+int(record[-2])
                # sum += add
                record.append(add)
                
            elif i == "C":
                # sum -= (record[-1])
                record.pop()
                
            elif i == "D":
                double = 2*int(record[-1])
                # sum += double
                record.append(double)

            else:
                # sum += int(i)
                record.append(int(i))
                

        return sum(record)



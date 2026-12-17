class Solution:
    def calculate(self, s: str) -> int:
        l = []
        nums = ""
        for i in s :
            if i.isdigit() :
                nums += i 
            elif i in "+-()" :
                if nums :
                    l.append(nums)
                    nums = ""
                l.append(i)
            else :
                if nums :
                    l.append(nums) 
                    nums = ""

        if nums :
            l.append(nums)  

        
        result = 0
        sign = 1
        paren_signs = [1]               

        for i in l:
            if i.isdigit():
                result += sign*int(i)
            elif i == '+':
                sign = paren_signs[-1]
            elif i == '-':
                sign = -paren_signs[-1]
            elif i == '(':
                paren_signs.append(sign)
            elif i == ')':
                paren_signs.pop()

        return result


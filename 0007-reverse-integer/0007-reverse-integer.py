class Solution(object):
    def reverse(self, x):
        s=-1 if x<0 else 1
        x=abs(x)
        r=0
        while x:
            d=x%10
            x//=10
            if r>214748364 or (r==214748364 and (d>7 if s==1 else d>8)):
                return 0
            r = r*10+d
        return s*r
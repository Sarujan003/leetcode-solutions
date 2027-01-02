class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # i = a
        # j = b
        # k = c

        # res = 0

        # for z in range(n):
        #     min_number = min(i,j,k)
        #     res = min_number

        #     if min_number == i:
        #         i = i + a

        #     if min_number == j:
        #         j = j + b

        #     if min_number == k:
        #         k = k + c

        # print(res)

        # return res

        # Find gcd
        # def GCD(a,b):
        #     gcd = 1

        #     if a > b:
        #         a, b = b, a

        #     small_number = a

        #     i = 2

        #     while i <= small_number:
        #         while a % i == 0 and b % i == 0:
        #             a //= i
        #             b //= i
        #             gcd *= i

        #         i += 1

        #     return gcd

        # Find lcm
        def LCM_2(a,b):
            # mul = a * b
            # return mul//GCD(a,b)
            return (a*b) // math.gcd(a,b)

        def LCM_3(a,b,c):
            # return (LCM_2(a,b)*c)//GCD(LCM_2(a,b),c)
            return LCM_2(LCM_2(a,b),c)

        def ugly_poition(num,a,b,c):
            res = num//a + num//b + num//c - num//LCM_2(a,b) - num//LCM_2(b,c) - num//LCM_2(a,c) + num//LCM_3(a,b,c)

            return res

        def binary_search(start,end,target,a,b,c):
            left = start
            right = end

            while left <= right:
                mid = (left + right) // 2
                up = ugly_poition(mid,a,b,c)

                is_divisible = (mid % a == 0 or mid % b == 0 or mid % c == 0)
                if up < target:
                    left = mid + 1

                elif up > target:
                    right = mid - 1

                else:
                    if is_divisible:
                        return mid

                    else:
                        right = mid - 1


        return binary_search(1,2*(10**9),n,a,b,c)

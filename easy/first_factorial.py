"""
    題目來源: Coderbyte
    請撰寫函式 FirstFactorial(num)，接收一個整數參數 num，並回傳該數字的階乘（Factorial）結果。
    例如：
        如果 num = 4，則應回傳 4 * 3 * 2 * 1 = 24
    額外資訊：
        測試資料中的 num 範圍介於 1 到 18 之間。
        輸入保證為整數。

    範例1
    Input: 4
    Output: 24

    範例2
    Input: 8
    Output: 40320
"""

def FirstFactorial(num):
    ans = 1
    for n in range(num, 1, -1):
        # print(f"cur N: {n}")
        ans *= n

    # code goes here
    return ans

if __name__ == '__main__':
    num = 8
    FirstFactorial(num)
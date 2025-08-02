import re

"""
    題目來源: Coderbyte
    請撰寫函式 CodelandUsernameValidation(str)，接收一個字串參數 str，並依照下列規則判斷該字串是否為有效的使用者名稱：
    使用者名稱長度必須介於 4 到 25 個字元之間。
    必須以英文字母開頭。
    僅能包含英文字母、數字以及底線（underscore）字元 _。
    不能以底線字元 _ 結尾。
    如果該使用者名稱符合上述所有規則，請回傳字串 "true"；否則回傳字串 "false"。
"""

def CodelandUsernameValidation(strParam):
    pattern = r"^(?=[A-Za-z])[A-Za-z0-9_]{4,25}(?<!_)$"
    # code goes here
    return True if re.fullmatch(pattern, strParam) else False

if __name__ == '__main__':
    strParam = "u__hello_world123"
    ans = CodelandUsernameValidation(strParam=strParam)
    print(ans)
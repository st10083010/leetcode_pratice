from collections import Counter

"""
    題目來源: Coderbyte
    請撰寫函式 MinWindowSubstring(strArr)，其中 strArr 是一個包含兩個字串的陣列：
    第一個字串是 N：主字串
    第二個字串是 K：你要找的目標字元集合

    從 N 中找出一段最短的子字串，使得其中包含 K 中的所有字元（不要求順序，但要全部出現）。
    如果有多個最短子字串都符合，請回傳最早出現的那一個。

    額外條件
    K 中的每個字元出現次數也要被考慮（例如 K 是 "aab"，那子字串中也必須至少有兩個 a 和一個 b）
    輸入保證：
    1. N 與 K 都只會包含 小寫英文字母
    2. 長度介於 1 到 50
    3. K 的所有字元保證都會出現在 N 中

    範例1
    Input: ["aaabaaddae", "aed"]
    Output: dae

    範例2
    Input: ["aabdccdbcacd", "aad"]
    Output: aabd

    範例3
    Input: ["ahffaksfajeeubsne", "jefaa"]
    Output: aksfaje

    範例4
    Input: ["aaffhkksemckelloe", "fhea"]
    Output: affhkkse
"""

def MinWindowSubstring(strArr):
    main_str = strArr[0]
    sub_str = strArr[1]
    left = 0
    right = len(sub_str)
    k_count = Counter(sub_str)
    # print(f"k_count: {k_count}")

    def check_letter_type(cur_string: str) -> bool:
        letter_type = k_count.keys()
        letter_type_count = len(letter_type)
        have_letter_type = 0

        for lt in letter_type:
            if lt in cur_string:
                have_letter_type += 1

        if have_letter_type < letter_type_count:
            return False
        return True

    def check_letter_count(cur_string: str) -> bool:
        letter_type = k_count.keys()
        have_letter_count = {x: 0 for x in k_count.keys()}

        required_letters = 0
        for cs in cur_string:
            for hlc in have_letter_count.keys():
                if hlc == cs:
                    have_letter_count[hlc] += 1
                    break

        for lt in letter_type:
            if have_letter_count[lt] < k_count[lt]:
                return False

            required_letters += 1

        if required_letters < len(letter_type):
            return False
        return True

    def check_by_string(cur_string: str) -> str | None:
        result_type = check_letter_type(cur_string)
        result_count = check_letter_count(cur_string)

        if result_type and result_count:
            return cur_string
        return None

    while True:
        is_extand_right = check_by_string(main_str[left:right])
        if is_extand_right is None:
            right += 1

        if is_extand_right:
            left += 1
            is_remove_left = check_by_string(main_str[left:right])
            if is_remove_left is None:
                return main_str[left - 1:right]

if __name__ == '__main__':
    strArr = ["aaffhkksemckelloe", "fhea"]
    MinWindowSubstring(strArr)
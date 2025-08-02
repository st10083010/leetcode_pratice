"""
    題目來源: Coderbyte
    請撰寫函式 TreeConstructor(strArr)，參數 strArr 是一個字串陣列，陣列中的每個元素是一組表示 樹節點之間關係 的數字對，格式如下：
    "(i1,i2)" 
    i1 表示子節點, i2 表示父節點

    請判斷這些節點是否能構成一棵有效的二元樹（Binary Tree）。若能，回傳字串 "true"；否則回傳字串 "false"。

    條件說明
    要符合有效的「二元樹」，必須滿足以下條件：
    1. 每個節點最多只能有一個父節點（不能有多個父節點）
    2. 每個節點最多只能有兩個子節點
    3. 所有節點的值都是唯一的整數。
    4. 整體要能構成一棵樹 → 最終只能有一個根節點（也就是唯一沒被當作子節點的節點）

    如果輸入為：
    ["(1,2)", "(2,4)", "(7,2)"]

    這是一棵有效的二元樹 → 應該回傳 "true"。
"""

def TreeConstructor(strArr):
    all_nodes = []
    child_to_parent = {}
    parent_to_child = {}

    def convert_to_int(str_arr):
        for nodeStr in str_arr:
            splited_str: str = nodeStr.split(",")
            child_node = splited_str[0].removeprefix("(")
            parent_node = splited_str[1].removesuffix(")")

            all_nodes.append((int(child_node), int(parent_node)))

    def check_child_to_parent(nodes) -> bool:
        for node in nodes:
            if child_to_parent.get(node[0]):
                child_to_parent[node[0]].append(node[1])
            else:
                child_to_parent[node[0]] = [node[1]]

        is_valid = list(filter(lambda x: len(x) >= 2, child_to_parent.values()))
        if len(is_valid) >= 1:
            return False
        return True

    def check_parent_to_child(nodes) -> bool:
        for node in nodes:
            if parent_to_child.get(node[1]):
                parent_to_child[node[1]] += 1
            else:
                parent_to_child[node[1]] = 1

        if max(parent_to_child.values()) > 2:
            return False
        return True

    def check_root_node():
        all_child_nodes = set(child_to_parent.keys())
        all_parent_nodes = set(parent_to_child.keys())
        diff = all_parent_nodes - all_child_nodes
        if len(diff) > 1:
          return False
        return True

    convert_to_int(strArr)
    valid_1 = check_child_to_parent(all_nodes)
    valid_2 = check_parent_to_child(all_nodes)


    valid_3 = check_root_node()

    if valid_1 and valid_2 and valid_3:
        return True
    return False


if __name__ == '__main__':
    input_arr = ["(1,2)", "(2,4)", "(7,2)"]
    ans = TreeConstructor(input_arr)
    print(ans)
import json

json_obj = {
    "name": "Zincoid",
    "age": 23,
    "gender": "男"
}
print(json.dumps(json_obj, ensure_ascii=False))

json_list = [
    {
        "name": "Zincoid",
        "age": 23,
        "gender": "男"
    },
    {
        "name": "Ray",
        "age": 18,
        "gender": "女"
    },
    {
        "name": "Mizuki",
        "age": 16,
        "gender": "男"
    },
]
print(json.dumps(json_list, ensure_ascii=False))

json_obj_str = '{"name": "Zincoid", "age": 23, "gender": "男"}'
res_dict = json.loads(json_obj_str)
print(res_dict, type(res_dict))

json_list_str = '[{"name": "Zincoid", "age": 23, "gender": "男"}, {"name": "Ray", "age": 18, "gender": "女"}, {"name": "Mizuki", "age": 16, "gender": "男"}]'
res_list = json.loads(json_list_str)
print(res_list, type(res_list))

# dumps/dump 输出字符串/到文件
# loads/load 输入字符串/从文件

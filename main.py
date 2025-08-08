import random

# 港口数据（港口名: (英文名, 国家)）
ports = {
    "安特卫普": ("Antwerp", "比利时"),
    "不来梅哈芬": ("Bremerhaven", "德国"),
    "费利克斯托": ("Felixstowe", "英国"),
    "汉堡": ("Hamburg", "德国"),
    "勒阿弗尔": ("Le Havre", "法国"),
    "亚历山大": ("Alexandria", "埃及"),
    "塞得港": ("Port Said", "埃及"),
    "泽布吕赫": ("Zeebrugge", "比利时"),
    "圣彼得堡": ("Saint Petersburg", "俄罗斯"),
    "海参崴": ("Vladivostok", "俄罗斯"),
    "福斯": ("Fos", "法国"),
    "鹿特丹": ("Rotterdam", "荷兰"),
    "里耶卡": ("Rijeka", "克罗地亚"),
    "贝鲁特": ("Beirut", "黎巴嫩"),
    "马耳他": ("Valletta", "马耳他"),
    "科佩尔": ("Koper", "斯洛文尼亚"),
    "伊兹密尔": ("Izmir", "土耳其"),
    "梅尔辛": ("Mersin", "土耳其"),
    "伊斯坦布尔": ("Istanbul", "土耳其"),
    "敖德萨": ("Odessa", "乌克兰"),
    "瓦伦西亚": ("Valencia", "西班牙"),
    "巴塞罗那": ("Barcelona", "西班牙"),
    "比雷埃夫斯": ("Piraeus", "希腊"),
    "塞萨洛尼基": ("Thessaloniki", "希腊"),
    "拉塔基亚": ("Latakia", "叙利亚"),
    "阿什杜德": ("Ashdod", "以色列"),
    "海法": ("Haifa", "以色列"),
    "热那亚": ("Genoa", "意大利"),
    "拉斯佩齐亚": ("La Spezia", "意大利"),
    "南安普顿": ("Southampton", "英国")
}


def quiz_port_country():
    # 创建可修改的港口列表副本
    remaining_ports = list(ports.items())
    random.shuffle(remaining_ports)

    print("港口与国家记忆训练开始！输入'q'退出。\n")

    while remaining_ports:
        port_name, (en_name, correct_country) = remaining_ports.pop()

        # 获取用户输入
        user_input = input(f"港口: {port_name} ({en_name})\n请输入对应的国家: ").strip()

        # 检查是否退出
        if user_input.lower() == 'q':
            print("\n训练结束！")
            break

        # 检查答案（忽略大小写和多余空格）
        if user_input.lower() == correct_country.lower():
            print("✅ 正确！")
            print(f"剩余港口数量: {len(remaining_ports)}\n")
        else:
            print(f"❌ 错误！正确答案是: {correct_country}")
            # 将当前港口重新加入列表（确保下次还会出现）
            remaining_ports.insert(0, (port_name, (en_name, correct_country)))
            print(f"剩余港口数量: {len(remaining_ports)}\n")

    if not remaining_ports:
        print("🎉 恭喜！你已经掌握了所有港口与国家对应关系！")


if __name__ == "__main__":
    quiz_port_country()

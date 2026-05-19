def jugyo(week, time):
    mon_list = [0] * 4
    tue_list = [0] * 4
    wed_list = [0] * 4
    thu_list = [0] * 4
    fri_list = [0] * 4
    sat_list = [0] * 4

    mon_list = ["情報の基礎", "統計学", "", ""]
    tue_list = ["コンピュータ基礎", "ワークショップ", "デジタル回路", "プログラミング"]
    wed_list = ["英語演習", "", "ネットワークと通信", "基礎通信工学"]
    thu_list = ["", "基礎化学実験", "", "離散数学"]
    fri_list = ["データベース", "", "", "ワークショップ"]
    sat_list = ["", "", "", ""]

    time -= 1
    if week == 1:
        return mon_list[time]
    elif week == 2:
        return tue_list[time]
    elif week == 3:
        return wed_list[time]
    elif week == 4:
        return thu_list[time]
    elif week == 5:
        return fri_list[time]
    elif week == 6:
        return sat_list[time]

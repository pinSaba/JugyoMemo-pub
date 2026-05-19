import os
from jugyo import jugyo

def memoapp(x, y):
    week = int(x / 10)
    time =  x % 10
    name = jugyo(week, time)

    memo_path = f"C:\\Users\\<適切なパスを設定>\\MyMemo\\{y}"
    if not os.path.exists(memo_path):
        os.mkdir(memo_path)

    path = f"C:\\Users\\<適切なパスを設定>\\MyMemo\\{y}\\{y}{name}.txt"
    if not os.path.exists(path):
        f = open(path, 'w')
        f.write('')
        f.close()

    os.startfile(f"C:\\Users\\<適切なパスを設定>\\MyMemo\\{y}\\{y}{name}.txt")

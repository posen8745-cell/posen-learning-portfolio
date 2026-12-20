# 魔術方塊模擬（AI 協作練習）
# 功能：轉動 U D L R F B（含 ' 與 2）、打亂、顯示展開圖、判斷是否還原、復原一步
# 用法：python3 rubiks_cube.py，然後輸入指令，例如 R U R' U'
# 指令：scramble 打亂 / undo 復原一步 / reset 重置 / quit 結束
import random

# 每個貼紙：位置 (x, y, z) 與朝向 normal，座標各為 -1, 0, 1
# 顏色以面代號表示：U 白、D 黃、F 綠、B 藍、L 橘、R 紅（文字版用字母）
FACES = {
    'U': ((0, 1, 0), 'U'),
    'D': ((0, -1, 0), 'D'),
    'F': ((0, 0, 1), 'F'),
    'B': ((0, 0, -1), 'B'),
    'L': ((-1, 0, 0), 'L'),
    'R': ((1, 0, 0), 'R'),
}

def solved_cube():
    cube = {}
    for normal, color in FACES.values():
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                pos = list(normal)
                axes = [i for i in range(3) if normal[i] == 0]
                pos[axes[0]], pos[axes[1]] = a, b
                cube[(tuple(pos), normal)] = color
    return cube

def rotate(vec, axis, turns):
    # 繞 axis 軸轉 turns 次 90 度（右手定則方向）
    x, y, z = vec
    for _ in range(turns % 4):
        if axis == 0:
            x, y, z = x, -z, y
        elif axis == 1:
            x, y, z = z, y, -x
        else:
            x, y, z = -y, x, z
    return (x, y, z)

# 每個轉動：(軸, 層座標, 順時針所需的右手定則轉次)
MOVES = {
    'U': (1, 1, 3), 'D': (1, -1, 1),
    'R': (0, 1, 3), 'L': (0, -1, 1),
    'F': (2, 1, 3), 'B': (2, -1, 1),
}

def apply_move(cube, move):
    face = move[0]
    axis, layer, turns = MOVES[face]
    if move.endswith("'"):
        turns = (4 - turns) % 4
    elif move.endswith('2'):
        turns = 2
    new = {}
    for (pos, normal), color in cube.items():
        if pos[axis] == layer:
            pos = rotate(pos, axis, turns)
            normal = rotate(normal, axis, turns)
        new[(pos, normal)] = color
    return new

def face_grid(cube, face):
    normal, _ = FACES[face]
    # 決定每面顯示時的行列方向
    up = {'U': (0, 0, -1), 'D': (0, 0, 1), 'F': (0, 1, 0),
          'B': (0, 1, 0), 'L': (0, 1, 0), 'R': (0, 1, 0)}[face]
    right_axis = [i for i in range(3) if normal[i] == 0 and up[i] == 0][0]
    up_axis = [i for i in range(3) if up[i] != 0][0]
    rows = []
    for r in (1, 0, -1):
        row = []
        for c in (-1, 0, 1):
            pos = list(normal)
            pos[up_axis] = r * up[up_axis]
            # B、L 面左右相反
            sign = -1 if face in 'BL' else 1
            pos[right_axis] = c * sign
            row.append(cube[(tuple(pos), normal)])
        rows.append(' '.join(row))
    return rows

def show(cube):
    u = face_grid(cube, 'U')
    d = face_grid(cube, 'D')
    sides = [face_grid(cube, f) for f in 'LFRB']
    for row in u:
        print('      ' + row)
    for i in range(3):
        print('  '.join(s[i] for s in sides))
    for row in d:
        print('      ' + row)

def is_solved(cube):
    return all(color == FACES[[f for f, (n, _) in FACES.items() if n == normal][0]][1]
               for (pos, normal), color in cube.items())

def scramble(cube, steps=20):
    moves = []
    last = ''
    for _ in range(steps):
        face = random.choice([f for f in 'UDLRFB' if f != last])
        suffix = random.choice(['', "'", '2'])
        moves.append(face + suffix)
        last = face
    for m in moves:
        cube = apply_move(cube, m)
    return cube, moves

def inverse(move):
    if move.endswith('2'):
        return move
    if move.endswith("'"):
        return move[0]
    return move + "'"

def main():
    cube = solved_cube()
    history = []
    print('魔術方塊模擬：輸入轉動如 R U R\' U\'，或 scramble / undo / reset / quit')
    show(cube)
    while True:
        try:
            cmd = input('> ').strip()
        except EOFError:
            break
        if cmd == 'quit':
            break
        elif cmd == 'reset':
            cube, history = solved_cube(), []
        elif cmd == 'scramble':
            cube, moves = scramble(cube)
            history += moves
            print('打亂：', ' '.join(moves))
        elif cmd == 'undo':
            if history:
                cube = apply_move(cube, inverse(history.pop()))
        else:
            ok = True
            for move in cmd.upper().split():
                if move[0] in MOVES and move[1:] in ('', "'", '2'):
                    cube = apply_move(cube, move)
                    history.append(move)
                else:
                    print('看不懂的轉動：', move)
                    ok = False
            if not ok:
                continue
        show(cube)
        if is_solved(cube):
            print('還原完成！')

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
五子棋游戏
一个简单的控制台五子棋游戏，支持双人对战
"""

class Gomoku:
    def __init__(self, size=15):
        """初始化五子棋游戏"""
        self.size = size
        self.board = [[' ' for _ in range(size)] for _ in range(size)]
        self.current_player = '●'  # 黑棋
        self.game_over = False
        self.winner = None

    def print_board(self):
        """打印棋盘"""
        print("\n  ", end="")
        # 打印列号
        for i in range(self.size):
            print(f"{i:2d}", end=" ")
        print()

        for i in range(self.size):
            print(f"{i:2d}", end=" ")  # 打印行号
            for j in range(self.size):
                print(self.board[i][j], end="  ")
            print()
        print()

    def make_move(self, row, col):
        """下棋"""
        if self.game_over:
            return False, "游戏已结束"

        if not (0 <= row < self.size and 0 <= col < self.size):
            return False, "位置超出范围"

        if self.board[row][col] != ' ':
            return False, "该位置已有棋子"

        self.board[row][col] = self.current_player

        # 检查是否获胜
        if self.check_winner(row, col):
            self.game_over = True
            self.winner = self.current_player
            return True, f"玩家 {self.current_player} 获胜！"

        # 检查是否平局
        if self.is_board_full():
            self.game_over = True
            return True, "平局！"

        # 切换玩家
        self.current_player = '○' if self.current_player == '●' else '●'
        return True, ""

    def check_winner(self, row, col):
        """检查是否获胜"""
        directions = [
            (0, 1),   # 水平
            (1, 0),   # 垂直
            (1, 1),   # 主对角线
            (1, -1)   # 副对角线
        ]

        player = self.board[row][col]

        for dr, dc in directions:
            count = 1  # 当前位置已经有棋子

            # 向一个方向检查
            r, c = row + dr, col + dc
            while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
                count += 1
                r += dr
                c += dc

            # 向相反方向检查
            r, c = row - dr, col - dc
            while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
                count += 1
                r -= dr
                c -= dc

            if count >= 5:
                return True

        return False

    def is_board_full(self):
        """检查棋盘是否已满"""
        for row in self.board:
            if ' ' in row:
                return False
        return True

    def reset_game(self):
        """重置游戏"""
        self.__init__(self.size)


def main():
    """主函数"""
    print("🎮 五子棋游戏")
    print("=" * 30)
    print("游戏规则：")
    print("- 黑棋(●)先手，白棋(○)后手")
    print("- 率先连成5个棋子的一方获胜")
    print("- 输入格式：行号 列号 (例如：7 7)")
    print("=" * 30)

    game = Gomoku()

    while not game.game_over:
        game.print_board()

        print(f"当前玩家: {game.current_player}")

        try:
            user_input = input("请输入位置 (行 列): ").strip()

            if user_input.lower() == 'quit':
                print("游戏结束！")
                break

            if user_input.lower() == 'reset':
                game.reset_game()
                print("游戏已重置！")
                continue

            parts = user_input.split()
            if len(parts) != 2:
                print("❌ 输入格式错误！请输入：行号 列号")
                continue

            row, col = int(parts[0]), int(parts[1])

            success, message = game.make_move(row, col)

            if success:
                if game.game_over:
                    game.print_board()
                    print(f"🎉 {message}")
                elif message:
                    print(f"ℹ️  {message}")
            else:
                print(f"❌ {message}")

        except ValueError:
            print("❌ 请输入有效的数字！")
        except KeyboardInterrupt:
            print("\n\n游戏结束！")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

    print("感谢游玩五子棋！")


if __name__ == "__main__":
    main()

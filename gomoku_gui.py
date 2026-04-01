#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
五子棋游戏 - 图形界面版本
使用 tkinter 创建的现代化五子棋游戏界面
"""

import tkinter as tk
from tkinter import messagebox, font
import math


class GomokuGUI:
    def __init__(self, root):
        """初始化五子棋图形界面"""
        self.root = root
        self.root.title("五子棋游戏")
        self.root.resizable(False, False)

        # 游戏设置
        self.board_size = 15
        self.cell_size = 40
        self.piece_radius = 15
        self.margin = 40

        # 颜色设置
        self.board_color = "#DEB887"  # 棋盘颜色（木色）
        self.line_color = "#8B4513"   # 线条颜色
        self.black_piece_color = "#000000"  # 黑棋
        self.white_piece_color = "#FFFFFF"  # 白棋
        self.highlight_color = "#FF6B6B"    # 高亮颜色

        # 游戏状态
        self.board = [[None for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.current_player = 'black'  # 'black' 或 'white'
        self.game_over = False
        self.move_history = []  # 记录移动历史，用于悔棋

        self.setup_ui()

    def setup_ui(self):
        """设置用户界面"""
        # 主框架
        main_frame = tk.Frame(self.root)
        main_frame.pack(padx=10, pady=10)

        # 左侧控制面板
        control_frame = tk.Frame(main_frame)
        control_frame.pack(side=tk.LEFT, padx=10)

        # 游戏标题
        title_label = tk.Label(control_frame, text="五子棋游戏", font=font.Font(size=16, weight="bold"))
        title_label.pack(pady=10)

        # 当前玩家显示
        self.player_label = tk.Label(
            control_frame,
            text="当前玩家: 黑棋",
            font=font.Font(size=12),
            fg="black"
        )
        self.player_label.pack(pady=5)

        # 游戏信息
        self.info_label = tk.Label(control_frame, text="", font=font.Font(size=10), wraplength=150)
        self.info_label.pack(pady=5)

        # 按钮框架
        button_frame = tk.Frame(control_frame)
        button_frame.pack(pady=20)

        # 新游戏按钮
        new_game_btn = tk.Button(
            button_frame,
            text="新游戏",
            command=self.new_game,
            width=12,
            bg="#4CAF50",
            fg="white"
        )
        new_game_btn.pack(pady=5)

        # 悔棋按钮
        undo_btn = tk.Button(
            button_frame,
            text="悔棋",
            command=self.undo_move,
            width=12,
            bg="#FF9800",
            fg="white"
        )
        undo_btn.pack(pady=5)

        # 认输按钮
        resign_btn = tk.Button(
            button_frame,
            text="认输",
            command=self.resign,
            width=12,
            bg="#F44336",
            fg="white"
        )
        resign_btn.pack(pady=5)

        # 游戏说明
        info_text = """游戏规则：
• 黑棋先手，白棋后手
• 率先连成5个棋子者获胜
• 支持水平、垂直、对角线"""

        info_label = tk.Label(
            control_frame,
            text=info_text,
            font=font.Font(size=9),
            justify=tk.LEFT
        )
        info_label.pack(pady=20)

        # 右侧棋盘
        canvas_width = self.board_size * self.cell_size + 2 * self.margin
        canvas_height = self.board_size * self.cell_size + 2 * self.margin

        self.canvas = tk.Canvas(
            main_frame,
            width=canvas_width,
            height=canvas_height,
            bg=self.board_color,
            highlightthickness=0
        )
        self.canvas.pack(side=tk.RIGHT)

        self.draw_board()
        self.canvas.bind("<Button-1>", self.on_click)

    def draw_board(self):
        """绘制棋盘"""
        self.canvas.delete("all")

        # 绘制背景
        self.canvas.create_rectangle(
            0, 0,
            self.board_size * self.cell_size + 2 * self.margin,
            self.board_size * self.cell_size + 2 * self.margin,
            fill=self.board_color,
            outline=""
        )

        # 绘制线条
        for i in range(self.board_size):
            # 垂直线
            x = self.margin + i * self.cell_size
            self.canvas.create_line(
                x, self.margin,
                x, self.margin + (self.board_size - 1) * self.cell_size,
                fill=self.line_color,
                width=2
            )

            # 水平线
            y = self.margin + i * self.cell_size
            self.canvas.create_line(
                self.margin, y,
                self.margin + (self.board_size - 1) * self.cell_size, y,
                fill=self.line_color,
                width=2
            )

        # 绘制天元和星位
        star_points = [3, 7, 11]
        for i in star_points:
            for j in star_points:
                x = self.margin + i * self.cell_size
                y = self.margin + j * self.cell_size
                self.canvas.create_oval(
                    x - 3, y - 3, x + 3, y + 3,
                    fill=self.line_color
                )

        # 绘制坐标
        for i in range(self.board_size):
            # 行号
            x = self.margin + i * self.cell_size
            self.canvas.create_text(
                x, self.margin // 2,
                text=str(i), font=font.Font(size=10),
                fill=self.line_color
            )
            self.canvas.create_text(
                x, canvas_height - self.margin // 2,
                text=str(i), font=font.Font(size=10),
                fill=self.line_color
            )

            # 列号
            y = self.margin + i * self.cell_size
            self.canvas.create_text(
                self.margin // 2, y,
                text=str(i), font=font.Font(size=10),
                fill=self.line_color
            )
            self.canvas.create_text(
                canvas_width - self.margin // 2, y,
                text=str(i), font=font.Font(size=10),
                fill=self.line_color
            )

        # 重新绘制棋子
        for row in range(self.board_size):
            for col in range(self.board_size):
                if self.board[row][col] is not None:
                    self.draw_piece(row, col, self.board[row][col])

    def draw_piece(self, row, col, player):
        """绘制棋子"""
        x = self.margin + col * self.cell_size
        y = self.margin + row * self.cell_size

        color = self.black_piece_color if player == 'black' else self.white_piece_color
        outline_color = "#333333" if player == 'black' else "#666666"

        self.canvas.create_oval(
            x - self.piece_radius, y - self.piece_radius,
            x + self.piece_radius, y + self.piece_radius,
            fill=color,
            outline=outline_color,
            width=2
        )

        # 为白棋添加中心点，便于区分
        if player == 'white':
            self.canvas.create_oval(
                x - 2, y - 2, x + 2, y + 2,
                fill="#333333"
            )

    def on_click(self, event):
        """处理鼠标点击事件"""
        if self.game_over:
            return

        # 计算点击位置对应的棋盘坐标
        col = round((event.x - self.margin) / self.cell_size)
        row = round((event.y - self.margin) / self.cell_size)

        # 检查是否在棋盘范围内
        if 0 <= row < self.board_size and 0 <= col < self.board_size:
            if self.board[row][col] is None:
                self.make_move(row, col)

    def make_move(self, row, col):
        """下棋"""
        self.board[row][col] = self.current_player
        self.move_history.append((row, col))

        # 绘制棋子
        self.draw_piece(row, col, self.current_player)

        # 检查是否获胜
        if self.check_winner(row, col):
            self.game_over = True
            winner = "黑棋" if self.current_player == 'black' else "白棋"
            messagebox.showinfo("游戏结束", f"🎉 {winner} 获胜！")
            self.info_label.config(text=f"{winner} 获胜！", fg="green")
            return

        # 检查是否平局
        if self.is_board_full():
            self.game_over = True
            messagebox.showinfo("游戏结束", "🤝 平局！")
            self.info_label.config(text="平局！", fg="blue")
            return

        # 切换玩家
        self.current_player = 'white' if self.current_player == 'black' else 'black'
        player_text = "黑棋" if self.current_player == 'black' else "白棋"
        self.player_label.config(
            text=f"当前玩家: {player_text}",
            fg="black" if self.current_player == 'black' else "#666666"
        )

        # 清除信息标签
        self.info_label.config(text="")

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
            while (0 <= r < self.board_size and
                   0 <= c < self.board_size and
                   self.board[r][c] == player):
                count += 1
                r += dr
                c += dc

            # 向相反方向检查
            r, c = row - dr, col - dc
            while (0 <= r < self.board_size and
                   0 <= c < self.board_size and
                   self.board[r][c] == player):
                count += 1
                r -= dr
                c -= dc

            if count >= 5:
                return True

        return False

    def is_board_full(self):
        """检查棋盘是否已满"""
        for row in self.board:
            if None in row:
                return False
        return True

    def new_game(self):
        """开始新游戏"""
        if messagebox.askyesno("新游戏", "确定要开始新游戏吗？"):
            self.board = [[None for _ in range(self.board_size)] for _ in range(self.board_size)]
            self.current_player = 'black'
            self.game_over = False
            self.move_history = []

            self.draw_board()
            self.player_label.config(text="当前玩家: 黑棋", fg="black")
            self.info_label.config(text="")

    def undo_move(self):
        """悔棋"""
        if self.game_over:
            messagebox.showwarning("提示", "游戏已结束，无法悔棋！")
            return

        if len(self.move_history) < 2:
            messagebox.showwarning("提示", "无法悔棋！")
            return

        # 撤销最后两步（双方各一步）
        for _ in range(2):
            if self.move_history:
                row, col = self.move_history.pop()
                self.board[row][col] = None

        self.current_player = 'black'  # 黑棋重新下
        self.draw_board()
        self.player_label.config(text="当前玩家: 黑棋", fg="black")
        self.info_label.config(text="已悔棋")

    def resign(self):
        """认输"""
        if self.game_over:
            return

        if messagebox.askyesno("认输", "确定要认输吗？"):
            self.game_over = True
            loser = "黑棋" if self.current_player == 'black' else "白棋"
            winner = "白棋" if self.current_player == 'black' else "黑棋"
            messagebox.showinfo("游戏结束", f"{loser} 认输，{winner} 获胜！")
            self.info_label.config(text=f"{loser} 认输", fg="red")


def main():
    """主函数"""
    root = tk.Tk()
    app = GomokuGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

package com.gomoku.model;

import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.ArrayList;
import java.util.List;

/**
 * 五子棋游戏核心逻辑
 */
@Data
@NoArgsConstructor
public class GomokuGame {
    private static final int BOARD_SIZE = 15;
    private static final int EMPTY = 0;
    private static final int BLACK = 1;
    private static final int WHITE = 2;

    private int[][] board;
    private int currentPlayer; // 1=黑棋, 2=白棋
    private boolean gameOver;
    private Integer winner; // null=未结束, 1=黑棋胜, 2=白棋胜, 0=平局
    private List<Move> moveHistory;
    private String gameId;

    public GomokuGame(String gameId) {
        this.gameId = gameId;
        this.board = new int[BOARD_SIZE][BOARD_SIZE];
        this.currentPlayer = BLACK;
        this.gameOver = false;
        this.winner = null;
        this.moveHistory = new ArrayList<>();
    }

    /**
     * 下棋
     */
    public MoveResult makeMove(int row, int col) {
        if (gameOver) {
            return new MoveResult(false, "游戏已结束");
        }

        if (!isValidPosition(row, col)) {
            return new MoveResult(false, "位置超出范围");
        }

        if (board[row][col] != EMPTY) {
            return new MoveResult(false, "该位置已有棋子");
        }

        // 下棋
        board[row][col] = currentPlayer;
        Move move = new Move(row, col, currentPlayer);
        moveHistory.add(move);

        // 检查是否获胜
        if (checkWin(row, col)) {
            gameOver = true;
            winner = currentPlayer;
            return new MoveResult(true, currentPlayer == BLACK ? "黑棋获胜！" : "白棋获胜！", move);
        }

        // 检查是否平局
        if (isBoardFull()) {
            gameOver = true;
            winner = 0;
            return new MoveResult(true, "平局！", move);
        }

        // 切换玩家
        currentPlayer = (currentPlayer == BLACK) ? WHITE : BLACK;
        return new MoveResult(true, "", move);
    }

    /**
     * 检查位置是否有效
     */
    private boolean isValidPosition(int row, int col) {
        return row >= 0 && row < BOARD_SIZE && col >= 0 && col < BOARD_SIZE;
    }

    /**
     * 检查是否获胜
     */
    private boolean checkWin(int row, int col) {
        int player = board[row][col];
        int[][] directions = {{0, 1}, {1, 0}, {1, 1}, {1, -1}};

        for (int[] dir : directions) {
            int count = 1;

            // 正方向检查
            count += countDirection(row, col, dir[0], dir[1], player);
            // 反方向检查
            count += countDirection(row, col, -dir[0], -dir[1], player);

            if (count >= 5) {
                return true;
            }
        }

        return false;
    }

    /**
     * 在指定方向上计数
     */
    private int countDirection(int row, int col, int deltaRow, int deltaCol, int player) {
        int count = 0;
        int r = row + deltaRow;
        int c = col + deltaCol;

        while (isValidPosition(r, c) && board[r][c] == player) {
            count++;
            r += deltaRow;
            c += deltaCol;
        }

        return count;
    }

    /**
     * 检查棋盘是否已满
     */
    private boolean isBoardFull() {
        for (int i = 0; i < BOARD_SIZE; i++) {
            for (int j = 0; j < BOARD_SIZE; j++) {
                if (board[i][j] == EMPTY) {
                    return false;
                }
            }
        }
        return true;
    }

    /**
     * 重置游戏
     */
    public void reset() {
        this.board = new int[BOARD_SIZE][BOARD_SIZE];
        this.currentPlayer = BLACK;
        this.gameOver = false;
        this.winner = null;
        this.moveHistory.clear();
    }

    /**
     * 悔棋
     */
    public boolean undoMove() {
        if (moveHistory.isEmpty()) {
            return false;
        }

        int size = moveHistory.size();
        Move lastMove = moveHistory.remove(size - 1);
        board[lastMove.getRow()][lastMove.getCol()] = EMPTY;
        currentPlayer = lastMove.getPlayer();
        gameOver = false;
        winner = null;
        return true;
    }

    // 内部类：移动记录
    @Data
    @NoArgsConstructor
    public static class Move {
        private int row;
        private int col;
        private int player;
        private long timestamp;

        public Move(int row, int col, int player) {
            this.row = row;
            this.col = col;
            this.player = player;
            this.timestamp = System.currentTimeMillis();
        }
    }

    // 内部类：移动结果
    @Data
    @NoArgsConstructor
    public static class MoveResult {
        private boolean success;
        private String message;
        private Move move;

        public MoveResult(boolean success, String message) {
            this.success = success;
            this.message = message;
        }

        public MoveResult(boolean success, String message, Move move) {
            this.success = success;
            this.message = message;
            this.move = move;
        }
    }
}

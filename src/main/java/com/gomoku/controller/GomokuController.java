package com.gomoku.controller;

import com.gomoku.model.GomokuGame;
import com.gomoku.service.GameService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

/**
 * 五子棋游戏控制器
 */
@Controller
@RequiredArgsConstructor
public class GomokuController {

    private final GameService gameService;

    /**
     * 主页
     */
    @GetMapping("/")
    public String index(Model model) {
        String gameId = gameService.createNewGame();
        model.addAttribute("gameId", gameId);
        return "index";
    }

    /**
     * 创建新游戏
     */
    @PostMapping("/api/game/new")
    @ResponseBody
    public Map<String, Object> createNewGame() {
        String gameId = gameService.createNewGame();
        return Map.of(
            "success", true,
            "gameId", gameId,
            "message", "新游戏创建成功"
        );
    }

    /**
     * 下棋
     */
    @PostMapping("/api/game/{gameId}/move")
    @ResponseBody
    public Map<String, Object> makeMove(
            @PathVariable String gameId,
            @RequestParam int row,
            @RequestParam int col) {

        GomokuGame game = gameService.getGame(gameId);
        if (game == null) {
            return Map.of(
                "success", false,
                "message", "游戏不存在"
            );
        }

        GomokuGame.MoveResult result = game.makeMove(row, col);

        return Map.of(
            "success", result.isSuccess(),
            "message", result.getMessage(),
            "move", result.getMove(),
            "currentPlayer", game.getCurrentPlayer(),
            "gameOver", game.isGameOver(),
            "winner", game.getWinner()
        );
    }

    /**
     * 获取游戏状态
     */
    @GetMapping("/api/game/{gameId}")
    @ResponseBody
    public Map<String, Object> getGameStatus(@PathVariable String gameId) {
        GomokuGame game = gameService.getGame(gameId);
        if (game == null) {
            return Map.of(
                "success", false,
                "message", "游戏不存在"
            );
        }

        return Map.of(
            "success", true,
            "board", game.getBoard(),
            "currentPlayer", game.getCurrentPlayer(),
            "gameOver", game.isGameOver(),
            "winner", game.getWinner(),
            "moveHistory", game.getMoveHistory()
        );
    }

    /**
     * 重置游戏
     */
    @PostMapping("/api/game/{gameId}/reset")
    @ResponseBody
    public Map<String, Object> resetGame(@PathVariable String gameId) {
        GomokuGame game = gameService.getGame(gameId);
        if (game == null) {
            return Map.of(
                "success", false,
                "message", "游戏不存在"
            );
        }

        game.reset();
        return Map.of(
            "success", true,
            "message", "游戏已重置"
        );
    }

    /**
     * 悔棋
     */
    @PostMapping("/api/game/{gameId}/undo")
    @ResponseBody
    public Map<String, Object> undoMove(@PathVariable String gameId) {
        GomokuGame game = gameService.getGame(gameId);
        if (game == null) {
            return Map.of(
                "success", false,
                "message", "游戏不存在"
            );
        }

        boolean success = game.undoMove();
        return Map.of(
            "success", success,
            "message", success ? "悔棋成功" : "无法悔棋"
        );
    }
}

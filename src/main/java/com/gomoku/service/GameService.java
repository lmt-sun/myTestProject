package com.gomoku.service;

import com.gomoku.model.GomokuGame;
import org.springframework.stereotype.Service;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * 游戏服务类
 */
@Service
public class GameService {

    private final Map<String, GomokuGame> games = new ConcurrentHashMap<>();

    /**
     * 创建新游戏
     */
    public String createNewGame() {
        String gameId = generateGameId();
        GomokuGame game = new GomokuGame(gameId);
        games.put(gameId, game);
        return gameId;
    }

    /**
     * 获取游戏
     */
    public GomokuGame getGame(String gameId) {
        return games.get(gameId);
    }

    /**
     * 删除游戏
     */
    public void removeGame(String gameId) {
        games.remove(gameId);
    }

    /**
     * 生成游戏ID
     */
    private String generateGameId() {
        return "game_" + System.currentTimeMillis() + "_" + (int)(Math.random() * 1000);
    }
}

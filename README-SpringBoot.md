# 五子棋游戏 - Spring Boot 版本

一个基于 Spring Boot 的现代化网页五子棋游戏，支持实时对战、悔棋等功能。

## 🎮 功能特性

### 核心功能
- ✅ **双人轮流对战** - 支持两名玩家在同一设备上进行对战
- ✅ **智能胜负判断** - 自动检测五子连珠（水平、垂直、对角线）
- ✅ **悔棋功能** - 支持撤销上一步操作
- ✅ **游戏重置** - 随时开始新游戏
- ✅ **实时状态更新** - AJAX 异步更新游戏状态

### 技术特性
- 🌐 **响应式网页** - 适配桌面和移动设备
- 🎨 **现代化UI** - 渐变色彩和流畅动画效果
- ⚡ **高性能** - Spring Boot + Thymeleaf 快速响应
- 🔧 **易于扩展** - 模块化设计，方便添加新功能

## 🛠️ 技术栈

- **后端**: Spring Boot 3.2.0, Java 17
- **前端**: HTML5, CSS3, JavaScript, Thymeleaf
- **构建工具**: Maven
- **开发工具**: Spring Boot DevTools

## 📦 项目结构

```
gomoku-game/
├── src/main/java/
│   └── com.gomoku/
│       ├── GomokuApplication.java          # Spring Boot 主程序
│       ├── controller/
│       │   └── GomokuController.java      # HTTP 控制器
│       ├── model/
│       │   └── GomokuGame.java            # 游戏核心逻辑
│       └── service/
│           └── GameService.java           # 游戏服务
├── src/main/resources/
│   ├── templates/
│   │   └── index.html                    # 游戏界面
│   └── application.yml                   # 应用配置
└── pom.xml                               # Maven 配置
```

## 🚀 快速开始

### 前提条件
- JDK 17 或更高版本
- Maven 3.6 或更高版本

### 运行项目

1. **克隆项目**
```bash
git clone <repository-url>
cd gomoku-game
```

2. **使用 Maven 运行**
```bash
mvn spring-boot:run
```

3. **或者编译后运行**
```bash
mvn clean package
java -jar target/gomoku-game-1.0.0.jar
```

4. **访问游戏**
打开浏览器访问 [http://localhost:8080](http://localhost:8080)

### 使用 IDE 运行

1. 导入项目到 IntelliJ IDEA 或 Eclipse
2. 运行 `GomokuApplication.java` 中的 `main` 方法
3. 访问 [http://localhost:8080](http://localhost:8080)

## 🎯 游戏玩法

### 基本规则
- 黑棋先手，白棋后手
- 率先连成5个棋子的一方获胜
- 支持水平、垂直、对角线连成五子

### 操作指南
1. **下棋**: 点击棋盘交叉点下棋
2. **新游戏**: 点击"新游戏"按钮开始新的对战
3. **悔棋**: 点击"悔棋"按钮撤销上一步（双方各一步）
4. **重置**: 点击"重置"按钮清空棋盘重新开始

## 🔧 API 接口

### 创建新游戏
```
POST /api/game/new
Response: {"success": true, "gameId": "game_123", "message": "新游戏创建成功"}
```

### 下棋
```
POST /api/game/{gameId}/move?row=7&col=7
Response: {"success": true, "message": "", "currentPlayer": 2, "gameOver": false, "winner": null}
```

### 获取游戏状态
```
GET /api/game/{gameId}
Response: {"success": true, "board": [...], "currentPlayer": 1, "gameOver": false, "winner": null}
```

### 悔棋
```
POST /api/game/{gameId}/undo
Response: {"success": true, "message": "悔棋成功"}
```

### 重置游戏
```
POST /api/game/{gameId}/reset
Response: {"success": true, "message": "游戏已重置"}
```

## 🎨 界面截图

游戏界面包含：
- 🎯 **15x15 棋盘** - 经典五子棋棋盘
- 🎮 **游戏控制面板** - 显示当前玩家和游戏状态
- 🔘 **功能按钮** - 新游戏、悔棋、重置
- 📖 **游戏规则** - 实时显示游戏说明

## 🔄 后续开发计划

- [ ] **WebSocket 实时对战** - 支持两名玩家在不同设备上对战
- [ ] **AI 对手** - 实现简单的五子棋 AI
- [ ] **游戏历史** - 记录和回放对局
- [ ] **用户系统** - 用户登录和战绩统计
- [ ] **排行榜** - 显示最佳战绩
- [ ] **移动端优化** - 专门的移动应用

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这个项目！

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🔗 相关链接

- [Spring Boot 官方文档](https://spring.io/projects/spring-boot)
- [Thymeleaf 官方文档](https://www.thymeleaf.org/)
- [五子棋规则](https://zh.wikipedia.org/wiki/%E4%BA%94%E5%AD%90%E6%A3%8B)

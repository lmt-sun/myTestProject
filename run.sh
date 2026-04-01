#!/bin/bash
# 五子棋游戏启动脚本 - Linux/macOS版本

echo "====================================="
echo "   五子棋游戏 - Spring Boot版本"
echo "====================================="
echo ""
echo "正在启动游戏服务器..."
echo ""

# 检查Java版本
if ! command -v java &> /dev/null; then
    echo "[错误] 未找到Java，请安装JDK 17或更高版本"
    exit 1
fi

echo "[信息] 检测到Java环境"

# 检查Maven
if ! command -v mvn &> /dev/null; then
    echo "[错误] 未找到Maven，请安装Maven 3.6或更高版本"
    exit 1
fi

echo "[信息] 检测到Maven环境"

echo "[信息] 正在编译和启动项目..."
echo ""

# 使用Maven启动项目
mvn spring-boot:run

if [ $? -ne 0 ]; then
    echo ""
    echo "[错误] 启动失败，请检查错误信息"
    exit 1
fi

echo ""
echo "====================================="
echo "游戏启动成功！"
echo "请在浏览器中访问: http://localhost:8080"
echo "按Ctrl+C停止服务器"
echo "====================================="
echo ""

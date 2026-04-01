@echo off
REM 五子棋游戏启动脚本 - Windows版本

echo =====================================
echo    五子棋游戏 - Spring Boot版本
echo =====================================
echo.
echo 正在启动游戏服务器...
echo.

REM 检查Java版本
java -version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Java，请安装JDK 17或更高版本
    pause
    exit /b 1
)

echo [信息] 检测到Java环境

REM 检查Maven
mvn -v >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Maven，请安装Maven 3.6或更高版本
    pause
    exit /b 1
)

echo [信息] 检测到Maven环境

echo [信息] 正在编译和启动项目...
echo.

REM 使用Maven启动项目
mvn spring-boot:run

if errorlevel 1 (
    echo.
    echo [错误] 启动失败，请检查错误信息
    pause
    exit /b 1
)

echo.
echo =====================================
echo 游戏启动成功！
echo 请在浏览器中访问: http://localhost:8080
echo 按Ctrl+C停止服务器
echo =====================================
echo.

pause

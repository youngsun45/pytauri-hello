@echo off
echo 正在打包 PyTauri 应用程序...

uv run pyinstaller --onefile --windowed --name "hello-pytauri" --icon="icons/icon.ico" --add-data "tauri.conf.json;." --add-data "dist/*;dist" --add-data "icons/*;icons" --add-data "capabilities/*;capabilities" --collect-all pytauri --collect-all pytauri_wheel main.py

echo.
echo 打包完成！生成的 exe 文件位于 dist 目录中。
echo.
pause

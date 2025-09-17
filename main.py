import sys
from pathlib import Path


from anyio.from_thread import start_blocking_portal
from pytauri import (
    Commands,
)

from pytauri_wheel.lib import builder_factory, context_factory

SRC_TAURI_DIR = Path(__file__).parent.absolute()

commands = Commands()


@commands.command()
async def say_hello() -> str:
    """显示问候消息"""
    # 简单返回问候消息，不在前端显示对话框
    from datetime import datetime
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"hello,来自python! 当前时间: {current_time}"


def main() -> int:
    """运行 tauri 应用程序"""
    # 使用空配置
    tauri_config = {}
    
    with start_blocking_portal("asyncio") as portal:
        app = builder_factory().build(
            context=context_factory(SRC_TAURI_DIR, tauri_config=tauri_config),
            invoke_handler=commands.generate_handler(portal),
            plugins=(),
        )
        exit_code = app.run_return()
        return exit_code



if __name__ == "__main__":
    sys.exit(main())

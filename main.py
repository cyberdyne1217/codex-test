"""Codex 实操项目 - 主入口"""

def greet(name: str) -> str:
    return f"你好，{name}！欢迎来到 Codex 实操项目。"


def main():
    print(greet("开发者"))
    print("=" * 40)
    print("今天要学习的技能：")
    print("  1. Git 基本操作")
    print("  2. 分支管理与合并")
    print("  3. Pull Request 审查")


if __name__ == "__main__":
    main()

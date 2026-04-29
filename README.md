# simple_snake

一个使用 Python 和 `pygame` 编写的简单贪吃蛇小游戏，适合初学者阅读和修改。

## 项目结构

```text
simple_snake/
├── main.py
├── requirements.txt
└── README.md
```

## 功能

- 使用方向键控制蛇移动
- 吃到食物后蛇会变长
- 每吃到一个食物，分数加 1
- 撞墙或撞到自己时游戏结束
- 游戏结束后可按 `R` 重新开始
- 游戏结束后可按 `ESC` 退出

## 安装

请先确保你已经安装 Python 3。

```bash
pip install -r requirements.txt
```

## 运行

进入项目目录后运行：

```bash
python main.py
```

## 操作说明

- `↑` `↓` `←` `→`：控制蛇移动
- `R`：游戏结束后重新开始
- `ESC`：游戏结束后退出

## 说明

- 游戏窗口大小为 `600x400`
- 代码结构尽量保持简单，方便学习 `pygame` 的基础用法

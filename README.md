# simple_snake

一个使用 Python 3 和 `pygame` 编写的简易贪吃蛇小游戏。

这个项目的目标不是做复杂玩法，而是用尽量直白的代码，帮助初学者快速看懂一个完整的小游戏是怎么组织起来的：窗口怎么创建、键盘怎么控制、碰撞怎么判断、分数怎么更新、游戏结束后怎么重开。

## Features

- 基于 `pygame` 的图形界面版本
- 游戏窗口大小为 `600x400`
- 使用方向键控制蛇移动
- 吃到食物后蛇会变长，分数加 `1`
- 撞到墙壁或撞到自己时游戏结束
- 游戏结束后支持按 `R` 重新开始，按 `ESC` 退出
- 代码结构简单，适合作为 `pygame` 入门练习

## Demo Rules

- 蛇每次按固定网格移动
- 食物会随机出现在空白位置
- 蛇不能直接反向移动，避免一按键就撞到自己

## Project Structure

```text
simple_snake/
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3
- `pygame`

## Quick Start

先进入项目目录：

```bash
cd simple_snake
```

安装依赖：

```bash
pip install -r requirements.txt
```

运行游戏：

```bash
python main.py
```

## Controls

- `↑` `↓` `←` `→`：控制蛇移动
- `R`：游戏结束后重新开始
- `ESC`：游戏结束后退出

## Learning Notes

如果你刚开始学习 Python 或 `pygame`，这个项目比较适合用来练习下面这些内容：

- 事件循环和键盘输入处理
- 游戏主循环与刷新帧率
- 坐标与网格移动
- 碰撞检测
- 简单的状态管理，比如“进行中”和“游戏结束”

## Possible Improvements

如果你想继续完善这个小游戏，可以尝试：

- 增加开始界面
- 增加暂停功能
- 保存最高分
- 随分数提升游戏速度
- 增加音效和更丰富的配色

## Contributing

欢迎你基于这个项目继续修改、练习和扩展功能。如果你把它作为自己的学习项目，也可以直接 fork 后继续开发。

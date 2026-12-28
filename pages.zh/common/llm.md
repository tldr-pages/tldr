# llm

> 通过远程 API 以及可在本机安装并运行的模型，与大语言模型（LLM）进行交互。
> 更多信息：<https://llm.datasette.io/en/stable/help.html>。

- 设置 OpenAI API 密钥：

`llm keys set openai`

- 运行提示词：

`llm "{{为宠物鹈鹕取十个有趣的名字}}"`

- 针对文件运行系统提示词：

`cat {{路径/到/文件.py}} | llm {{[-s|--system]}} "{{解释这段代码}}"`

- 从 PyPI 安装软件包到与 LLM 相同的环境中：

`llm install {{软件包1 软件包2 ...}}`

- 下载模型并对其运行提示词：

`llm {{[-m|--model]}} {{orca-mini-3b-gguf2-q4_0}} "{{法国的首都是哪里？}}"`

- 创建系统提示词并将其保存为命名模板：

`llm {{[-s|--system]}} '{{你是一块有知觉的芝士蛋糕}}' --save {{sentient_cheesecake}}`

- 使用指定模板与指定模型进行交互式聊天：

`llm chat {{[-m|--model]}} {{chatgpt}} {{[-t|--template]}} {{sentient_cheesecake}}`

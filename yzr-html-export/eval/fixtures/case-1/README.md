# 示例项目

一个用于演示 HTML 导出的示例项目，提供文档同步和离线查看能力。

## 安装

```bash
python3 -m pip install --user demo-tool
demo-tool init
```

## 上传

运行 `demo-tool push README.md` 后，会打印一个公开地址。默认覆盖同名文件，传入 `--no-clobber` 可改为冲突时报错。

## 配置

| 配置项 | 含义 | 默认值 |
| --- | --- | --- |
| `DEMO_URL` | 服务地址 | 空 |
| `DEMO_PASSWORD` | 访问密码 | 空 |
| `DEMO_TIMEOUT` | 请求超时 | 30 秒 |

## 注意事项

- 密码只从环境变量读取，不写入配置文件。
- 上传大文件前先确认网络稳定。
- 管理页默认只读，登录后才能删除文件。

如果需要把生成结果交给同事，建议同时保留源文件和 HTML，方便后续重新生成。

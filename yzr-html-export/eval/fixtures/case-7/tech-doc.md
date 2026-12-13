# 数据导出接口技术说明

## 接口概览

导出接口接收查询条件，异步生成文件，并通过任务状态接口返回进度。请求方需要轮询状态，不能依赖单次请求返回完整文件。

## 参数

| 参数名 | 类型 | 是否必填 | 默认值 | 取值范围 | 说明 |
| --- | --- | --- | --- | --- | --- |
| `tenant_id` | string | 是 | 无 | 1-64 字符的租户标识 | 用于隔离不同租户的数据，必须与登录凭证中的租户一致，否则直接返回 403 |
| `start_time` | string | 是 | 无 | ISO 8601 时间 | 导出窗口起点，包含该时刻，时区必须显式写出，不能依赖服务器本地时区 |
| `end_time` | string | 是 | 无 | ISO 8601 时间 | 导出窗口终点，不包含该时刻，结束时间必须晚于开始时间且跨度不能超过 31 天 |
| `format` | string | 否 | `csv` | `csv` 或 `jsonl` | 输出格式；`jsonl` 每行一个对象，适合超大结果集；`csv` 使用 UTF-8 并带表头 |
| `include_deleted` | boolean | 否 | `false` | `true` 或 `false` | 是否包含软删除记录；开启后结果集可能显著变大，需要单独提示调用方 |
| `callback_url` | string | 否 | 空 | HTTPS 地址，最多 512 字符 | 任务结束后回调；失败会重试三次，回调签名放在请求头，不能把凭证拼进 URL |

## 调用示例

```bash
curl -X POST 'https://api.example.com/v1/exports' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  -d '{"tenant_id":"tenant-001","start_time":"2026-01-01T00:00:00+08:00","end_time":"2026-01-31T23:59:59+08:00","format":"jsonl","include_deleted":false,"callback_url":"https://internal.example.com/hooks/export-finished"}'
```

## 任务模型

任务状态为 `queued`、`running`、`succeeded` 或 `failed`。状态从 `queued` 进入 `running` 需要排队，
排队时间取决于当前租户的并发额度；成功或失败都是终态。任务在 7 天后过期，过期后文件下载地址返回 410。

## 容量估算

假设每个租户每天导出一次，每次平均生成 20 万行、每行 2 KB，单次文件约为 400 MB。峰值时 50 个租户同时导出，总吞吐约为：

$T = \frac{N \times S}{t}$

其中 `T` 为吞吐，`N` 为并发任务数，`S` 为单任务大小，`t` 为目标完成时间。按 10 分钟完成计算，存储带宽需要约 33 MB/s。

## 风险提示

- 大租户导出可能占满并发额度，需要限制单租户同时运行的任务数。
- 回调地址必须限制为 HTTPS，避免凭证或数据在明文链路中泄露。
- 下载地址是有时效的签名链接，不能长期保存或转发。
- 超过 31 天的窗口必须拆分，不能通过扩大超时时间绕过。

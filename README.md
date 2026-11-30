# JT-CloudWarehouse-Europe 欧洲区云仓接入配置

欧洲区云仓（EU-WEST / EU-CENTRAL）的接入参数、消息队列与结算服务连接配置。

## 目录

- `config/eu-prod.yaml` — 生产环境接入配置
- `src/config_loader.py` — 配置装载与集群选择

## 服务标识

服务标识：`JT-CloudWarehouse-Europe`
该标识出现在以下文件：

- `README.md`（本文件标题与本节）
- `src/config_loader.py`（`CLUSTER` 字典键名）
- `config/eu-prod.yaml`（`service.cluster` 与 `service.name`）

## 使用

```bash
python -m src.config_loader --cluster eu-west-1
```

`--cluster` 支持 `eu-west-1` / `eu-central-1`，未知集群直接退出。

## 字段说明

| 键 | 说明 |
| --- | --- |
| `service.name` | 服务标识 |
| `service.cluster` | 集群代号 |
| `warehouse.code` | 云仓编码 |
| `mq.brokers` | 消息队列地址（内网） |
| `mq.topic` | 出入库指令 topic |
| `settle.endpoint` | 结算服务地址 |
| `settle.app_key` / `settle.app_secret` | 结算服务调用凭据 |
| `network.cidr` | 集群网段 |

## 已知问题

- `eu-central-1` 的结算服务仍指向旧域名，切换后需同步 DNS。
- 网段规划与网络组台账存在一处差异（`10.x` 段已回收但配置未删）。

## 维护

云仓平台组

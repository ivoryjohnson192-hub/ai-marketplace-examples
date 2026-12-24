# AI Marketplace — API examples

One OpenAI-compatible API for DeepSeek, GLM, Kimi and Qwen models.

- Base URL: `https://app.aimarketplace.cloud/v1`
- Pricing: https://app.aimarketplace.cloud/pricing
- Access is currently by request: **support@aimarketplace.cloud**
- Telegram: [@AIMarketplaceCloud](https://t.me/AIMarketplaceCloud) · bot [@AIMarketplaceCloudBot](https://t.me/AIMarketplaceCloudBot)

## Models

| Model ID |
| --- |
| `deepseek-v4.1-flash` |
| `deepseek-v4.1-flash-abliterated` |
| `glm-5.3-flash` |
| `glm-5.3-abliterated` |
| `kimi-k3.1-pro-abliterated` |
| `qwen4-35b-abliterated` |

All models are subject to the same [acceptable use rules](https://app.aimarketplace.cloud/user-agreement).

## Quick start

Set your key as an environment variable. Never commit it or put it in browser code.

```bash
export AIM_API_KEY="your-key"
```

| Language | Run |
| --- | --- |
| curl | `bash curl/chat.sh` |
| Python 3 (no dependencies) | `python3 python/chat.py` |
| Node.js 18+ | `node javascript/chat.mjs` |

If you already use an OpenAI SDK, change only the base URL, key and model name.

## Errors

| Code | Meaning |
| --- | --- |
| 401 | Missing, wrong or revoked key |
| 403 | Not enough balance or no access to the model |
| 429 | Too many requests, slow down |
| 5xx | Temporary server or provider problem |

Do not retry automatically if you cannot tell whether a request was charged.

---

## По-русски

Один API, совместимый с OpenAI, для моделей DeepSeek, GLM, Kimi и Qwen. Доступ пока по запросу: support@aimarketplace.cloud. Ключ храните в переменной `AIM_API_KEY`, не публикуйте его. Примеры лежат в папках `curl`, `python`, `javascript`.

---

Operated by SAVA RESIDENCE DOO BEOGRAD (Serbia).

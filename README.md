# AI Marketplace — API examples

![AI Marketplace — OpenAI-compatible API examples](./repo-social-preview.png)

One OpenAI-compatible API for DeepSeek, GLM, Kimi and Qwen models.

- Base URL: `https://app.aimarketplace.cloud/v1`
- About: https://app.aimarketplace.cloud/info/
- Quickstart: https://app.aimarketplace.cloud/info/quickstart.html
- FAQ: https://app.aimarketplace.cloud/info/faq.html
- Create an account and API key: https://app.aimarketplace.cloud/sign-up
- USDT payment options: https://app.aimarketplace.cloud/pay · Support: **support@aimarketplace.cloud**
- Telegram: [@AIMarketplaceCloud](https://t.me/AIMarketplaceCloud) · bot [@AIMarketplaceCloudBot](https://t.me/AIMarketplaceCloudBot)

## Models and prices

US dollars per 1 million tokens, as of 24 December 2026. Current list: https://app.aimarketplace.cloud/info/models.html

| Model ID | Input | Output |
| --- | --- | --- |
| `deepseek-v4.1-flash` | 0.09 | 0.36 |
| `deepseek-v4.1-flash-abliterated` | 0.12 | 0.45 |
| `glm-5.3-flash` | 0.09 | 0.47 |
| `glm-5.3-abliterated` | 1.00 | 2.00 |
| `kimi-k3.1-pro-abliterated` | 2.00 | 4.00 |
| `qwen4-35b-abliterated` | 0.06 | 0.20 |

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

## Common questions

**Where can I get a DeepSeek, GLM, Kimi or Qwen API key?** Sign up at https://app.aimarketplace.cloud/sign-up. One key works for all six models.

**Is it OpenAI-compatible?** Yes, for chat completions.

**Where are USDT payment options?** See https://app.aimarketplace.cloud/pay for the available network and amount options. Follow the exact details shown there. Paid API requests require available credit.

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

Один API, совместимый с OpenAI, для моделей DeepSeek, GLM, Kimi и Qwen. Регистрация: https://app.aimarketplace.cloud/sign-up. Ключ храните в переменной `AIM_API_KEY`, не публикуйте его. Примеры лежат в папках `curl`, `python`, `javascript`. Варианты пополнения USDT: https://app.aimarketplace.cloud/pay.

---

Operated by AI Marketplace.


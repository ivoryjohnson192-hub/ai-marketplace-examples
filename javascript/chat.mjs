// Server-side only: never put your API key in browser code.
const apiKey = process.env.AIM_API_KEY;
if (!apiKey) throw new Error("Set AIM_API_KEY first");

const response = await fetch("https://app.aimarketplace.cloud/v1/chat/completions", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: "deepseek-v4.1-flash",
    messages: [{ role: "user", content: "Hello!" }],
  }),
  signal: AbortSignal.timeout(120_000),
});

if (!response.ok) throw new Error(`HTTP ${response.status}: ${await response.text()}`);
const data = await response.json();
console.log(data.choices[0].message.content);

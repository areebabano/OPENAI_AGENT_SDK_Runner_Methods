# 🚀 OpenAI Agents SDK – Runner Methods Explained

The **Runner** class in the OpenAI Agents SDK provides multiple ways to execute agents.  
Here’s the difference between the three main methods:

---

## 1️⃣ Runner.run_sync

**Definition:**  
`Runner.run_sync` is a **blocking synchronous method**. It waits until the model finishes processing the request and then returns the result.

**Key Points:**
- Runs in a blocking manner (execution halts until response is ready).
- Simpler to use (no need for async/await).
- Best for quick scripts or CLI tools.

**Use Cases:**
- Command-line utilities.  
- Small scripts where async execution is not required.  
- One-off queries where waiting for a full response is fine.  

---

## 2️⃣ Runner.run

**Definition:**  
`Runner.run` is an **asynchronous method**. It allows non-blocking execution, meaning other tasks can run while waiting for the agent’s response.

**Key Points:**
- Uses `async/await`.  
- Non-blocking (can handle multiple requests concurrently).  
- Useful in applications that already run in an event loop (e.g., FastAPI, aiohttp).

**Use Cases:**
- Web servers handling multiple requests.  
- Async applications or services.  
- Background jobs where concurrency is important.  

---

## 3️⃣ Runner.run_streamed

**Definition:**  
`Runner.run_streamed` provides **real-time streaming** of the model’s output, token by token (like ChatGPT typing effect).

**Key Points:**
- Returns events progressively instead of waiting for the full response.  
- Lets you stream partial results immediately.  
- Requires async code to handle events.  

**Use Cases:**
- Chatbots and interactive assistants.  
- Real-time UIs where you want text to appear gradually.  
- Applications where responsiveness matters more than waiting for a full response.  

---

## 📊 Comparison Table

| Method               | Execution Style | Streaming Support | Best For |
|-----------------------|-----------------|------------------|----------|
| `Runner.run_sync`     | ✅ Blocking      | ❌ No             | Scripts, CLI tools |
| `Runner.run`          | ⚡ Async         | ❌ No             | Web servers, async apps |
| `Runner.run_streamed` | ⚡ Async         | ✅ Yes            | Chatbots, real-time apps |

---

🔥 **Summary:**  
- Use **`run_sync`** when you want simplicity.  
- Use **`run`** when you’re building async apps.  
- Use **`run_streamed`** when you want real-time, interactive experiences.  

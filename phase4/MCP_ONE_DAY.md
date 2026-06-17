# فاز ۴ — MCP در یک روز

راهنمای تمرین فشرده (~۷–۸ ساعت). پروژه `config/` را باز کنید و بلوک‌ها را **به ترتیب** انجام دهید.

**قبل از شروع:** Cursor را یک بار restart کنید (MCP بعد از تغییر `mcp.json` hot-reload نمی‌شود).

---

## نقشه روز

| بلوک | موضوع | زمان |
|------|--------|------|
| ۱ | مفاهیم MCP (Ask mode) | ۳۰ دقیقه |
| ۲ | filesystem + sandbox | ۶۰ دقیقه |
| ۳ | sqlite + todos.db | ۴۵ دقیقه |
| ۴ | امنیت secrets | ۲۵ دقیقه |
| ۵ | GitHub MCP | ۴۵ دقیقه |
| ۶ | MCP سفارشی Python | ۷۵ دقیقه |
| ۷ | سناریوی end-to-end | ۶۰ دقیقه |
| ۸ | Hook beforeMCPExecution | ۳۰ دقیقه |

---

## بلوک ۱ — مفاهیم (Ask mode)

**Prompt (Ctrl+L · Ask):**

```
MCP در Cursor چطور کار می‌کند؟
تفاوت ~/.cursor/mcp.json و .cursor/mcp.json را توضیح بده.
```

**چک:** می‌توانید بگویید Agent چه زمانی MCP tool صدا می‌زند vs Read tool vs ترمینال.

---

## بلوک ۲ — Filesystem MCP

### آماده‌سازی

فایل‌های نمونه در `sandbox/` و پیکربندی در `.cursor/mcp.json` (scope فقط `sandbox/`).

**Restart Cursor.**

### تمرین

| # | Prompt | انتظار |
|---|--------|--------|
| 1 | «از MCP filesystem محتوای sandbox/notes/ideas.txt را بخوان» | tool invoke |
| 2 | «یادداشت سوم به ideas.txt اضافه کن» | write via MCP |
| 3 | «تفاوت MCP filesystem و Read tool را توضیح بده» | MCP = sandbox محدود |

---

## بلوک ۳ — SQLite MCP

جدول `tasks` در `data/todos.db`:

```
با MCP sqlite (نه sqlite3 CLI):
1. جدول tasks: id, title, done, priority
2. سه ردیف نمونه insert
3. SELECT همه ردیف‌ها
```

Bootstrap: `scripts/init-todos-db.sh`

---

## بلوک ۴ — امنیت

1. PAT از GitHub → Fine-grained token (read-only)
2. `cp .env.example .env` و `GITHUB_TOKEN=...` را set کنید
3. Rule: `.cursor/rules/mcp-security.mdc`

**چک:** `mcp.json` بدون secret قابل commit است.

---

## بلوک ۵ — GitHub MCP

پیکربندی فعلی: `scripts/github-mcp.sh` (token از `.env`).

**Restart Cursor** — Settings → MCP: `github` سبز.

| # | Prompt |
|---|--------|
| 1 | «از MCP GitHub آخرین ۵ commit در `<owner>/<repo>` را لیست کن» |
| 2 | «با MCP GitHub محتوای README.md همان repo را خلاصه کن» |
| 3 | «issueهای open آن repo را لیست کن» |
| 4 | «تفاوت `gh` CLI و GitHub MCP را توضیح بده» |

---

## بلوک ۶ — MCP سفارشی Python

سرور: `todo_cli/mcp_server.py` — اجرا با `scripts/todo-mcp.sh`.

Toolهای اصلی: `todo_list`, `todo_add`, `todo_stats` (+ عملیات دیگر).

| # | Prompt |
|---|--------|
| 1 | «از MCP todo تسک خرید اضافه کن و لیست بده» |
| 2 | «todo_stats را صدا بزن» |
| 3 | «همین add را با python -m todo_cli.cli add خرید مقایسه کن» |

---

## بلوک ۷ — End-to-end

```
@todo_cli/tasks.py
1. subagent todo-reviewer — review کوتاه (readonly)
2. با MCP GitHub: آخرین commit message روی develop را بگو
3. با MCP sqlite: تعداد تسک‌های done در todos.db
4. با MCP todo: یک تسک جدید اضافه کن
5. با MCP filesystem: خلاصه را در sandbox/notes/mcp-session.txt ذخیره کن
6. .venv/bin/pytest todo_cli/ -v — همه سبز
commit نکن
```

---

## بلوک ۸ — Hook

`.cursor/hooks.json` + `.cursor/hooks/log-mcp-call.sh` — event `beforeMCPExecution`.

لاگ: `.cursor/logs/mcp-tools.log`

**تمرین:** یک MCP tool صدا بزنید → خط لاگ را ببینید.

---

## چک‌لیست پایان روز

- [ ] filesystem — خواندن/نوشتن در `sandbox/`
- [ ] sqlite — `data/todos.db`
- [ ] GitHub token امن (`.env` یا `${env:...}`)
- [ ] github MCP — commit / README / issue
- [ ] todo MCP — Python tools
- [ ] `mcp-security.mdc`
- [ ] end-to-end + pytest سبز
- [ ] Hook لاگ گرفت

---

## عیب‌یابی

| مشکل | راه‌حل |
|------|--------|
| سرور قرمز | Output → MCP channel؛ مسیر کامل node/npx |
| Tool صدا زده نمی‌شود | «از MCP X استفاده کن» را صریح بگویید |
| تغییر mcp.json بی‌اثر | Cursor restart |
| Python MCP crash | `pip install -r requirements.txt` در `.venv` |

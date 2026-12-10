# Building MCP Servers

Companion tool design and compatibility checklists from *Building MCP Servers* ([Amazon](https://www.amazon.com/dp/B0HR35BN8W)).

## Recoverable Tool Errors: What, Why, Next (Chapter 9)

Every anticipated error returns three parts:
1. **What happened** (in user-task terms, never internal stack traces or shard names).
2. **Why** (when the reason changes recovery).
3. **Next:** exact next tool to call, retry guidance, or when to stop and tell the user.

## Tool Description 4-Job Checklist (Chapter 8)

1. **When to use:** situations and user phrasings it handles.
2. **When NOT to use:** neighboring tool to call instead, by name.
3. **What it returns:** shape, ordering, and bounds.
4. **Side effects:** read-only vs immediate/async/conditional mutation.

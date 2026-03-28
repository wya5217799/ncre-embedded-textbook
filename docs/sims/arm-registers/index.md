---
hide:
  - toc
---

# ARM寄存器与指令模拟器

> 🔴 高频考点 — 点击右侧指令，观察左侧寄存器变化（黄色高亮=刚被修改）

<div id="sim-arm" style="width:100%;overflow:hidden;margin:0 0 16px 0;">
<iframe src="main.html" style="width:100%;border:none;display:block;height:580px;"></iframe>
</div>

## 重点指令速查

| 指令 | 作用 | 考试要点 |
|------|------|---------|
| `MOV R0, #10` | R0 = 10 | 立即数传送 |
| `AND R5, R1, #0xFF` | 按位与，清零高位 | 清零操作 |
| `ORR R6, R0, #0x80` | 按位或，置位bit7 | 置位操作 |
| `BL SubFunc` | 跳转并保存LR | LR存返回地址 |
| `MOV PC, LR` | PC=LR，子程序返回 | 固定返回写法 |

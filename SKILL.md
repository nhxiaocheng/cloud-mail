---
name: mail-digest
display_name: Mail Digest
version: 1.0.0
description: Daily Gmail + Outlook email digest with AI summarization. Fetches, categorizes, and summarizes emails from both mailboxes, outputs Chinese digest.
author: nhxiaocheng
invocation: $mailDigest
tags: [email, gmail, outlook, digest, summary, daily, chinese]
---

# Mail Digest Skill

Combined Gmail and Outlook Email digest workflow. Produces a daily Chinese-language summary of all incoming mail.

## Setup

1. Gmail OAuth already configured via Codex connector
2. Outlook Email connector already installed and connected
3. Automation `每日邮件总结` (id: `gmail`) runs daily at 09:00 Asia/Shanghai

## Trigger Modes

- Manual: "给我总结今天的邮件" or "$mailDigest"
- Scheduled: daily 09:00 Asia/Shanghai via Codex automation

## Supported Actions

| Action | Description |
|---|---|
| `day_summary` | Combined Gmail + Outlook 24-hour digest |
| `week_summary` | 7-day combined summary |
| `month_summary` | 30-day combined summary |
| `search_gmail` | Search Gmail by query |
| `search_outlook` | Search Outlook by query |
| `read_email` | Read specific email by ID and source |
| `summarize_email` | AI summary of single email + attachments |
| `mark_read` | Mark email as read |
| `auto_respond` | Auto-respond based on sentiment (with dry-run) |

## Digest Format (Chinese)

Each digest includes:
- Gmail and Outlook message counts
- Unread counts where available
- Important messages requiring action
- Security alerts and deadlines
- Reply-worthy items
- Low-priority promotional/newsletter mail

## Guardrails

- Never store OAuth tokens, credentials, verification codes, or private keys in this repo
- Use live connector APIs for reads instead of storing message bodies
- Treat security notifications as action items only when not user-initiated
- Scrub sensitive content from stored summaries

## Environment

```
OPENAI_API_KEY=sk-...       # For AI summaries
GMAIL_CREDENTIALS_PATH=...  # Path to OAuth credentials
OPENAI_MODEL=gpt-4o         # Model for summaries
MAX_EMAILS_PER_SOURCE=20    # Max emails per mailbox per digest
```

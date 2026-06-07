# Mail Digest Automation

This repository tracks the local mail-summary workflow configured in Codex.

## Current setup

- Gmail connector is connected and readable.
- Outlook Email connector is connected and readable for the user's personal Outlook mailbox.
- The daily automation is active and runs at 09:00 Asia/Shanghai.
- Automation name: `每日邮件总结`.
- Automation id: `gmail`.

## Daily digest behavior

The automation checks both Gmail and Outlook Email for messages received in the last 24 hours. It summarizes:

- Gmail and Outlook message counts.
- Unread counts where available.
- Important messages, security alerts, deadlines, and reply-worthy items.
- Low-priority promotional or newsletter mail.

The digest is posted back to the current Codex thread in Chinese.

## Manual checks completed

- Gmail recent 24-hour summary.
- Gmail weekly summary.
- Gmail plus Outlook 30-day summary.
- RedPocket-related Gmail message review.

## Notes

Do not store credentials, temporary passwords, one-time verification codes, private keys, or full personal mailbox contents in this repository. Keep project notes at the workflow level only.

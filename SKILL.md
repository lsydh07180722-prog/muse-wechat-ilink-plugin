---
name: muse-wechat-ilink
description: Connect Muse itself to WeChat over Tencent's official iLink protocol, with QR login, owner binding, allowlist, proactive pushes and watchdog.
---

# Muse WeChat iLink

## When to use

- The user asks to connect Muse itself to WeChat, keeping memory, goals and reminders.
- The user asks to receive Muse reminders or proactive pushes on WeChat.
- An existing WeChat bridge stops receiving, replying or pushing, and the user asks to fix it.

Do not use this to build a separate bot that only imitates Muse.

## Boundaries to state plainly

- The iLink interface (`ilinkai.weixin.qq.com`) is Tencent's official interface;
  this plugin is a community project, not an official Muse channel.
- Login is by QR scan on Tencent's servers. Never ask for a WeChat password.
- The login credential (`session.json`) stays in the user's local data directory.
  Never commit it, send it anywhere, or paste it into chat.
- The bot only receives messages sent to the bot. It cannot read the user's
  main-account chats, contacts or Moments.
- Sessions expire after an unpredictable time; re-scan when that happens.
- The user must do two things: scan the QR code, and send the bot a message
  within 10 minutes to bind as owner.

## Deployment outline

1. Confirm Python 3.10+. Create a venv under the bridge directory and install
   dependencies there; never use the system pip.
2. Clone the upstream bridge and follow its deployment contract. Review the
   code before running it; if the runtime blocks execution, explain and wait
   for the user's explicit approval. Do not work around safety checks.
3. Pick a data directory outside the repository, export it for every command,
   and run the preflight check before login. Fix every failure it reports.
4. Generate the QR code and show the user the image itself, not just a path.
   Codes expire in 1–2 minutes.
5. After the user scans and confirms, complete login and verify the session
   file was saved locally.
6. Open the 10-minute owner-binding window before starting any driver.
   Do not start polling before binding completes.
7. Start exactly one driver (hook preferred inside Muse). Never run two.
8. Verify: normal message round-trip, typing indicator, one proactive push,
   and the health check.

## Reply rules

- Reply only to allowlisted senders; enforcement belongs in code.
- Merge a burst of messages into one composed reply; re-check for newer
  messages before sending, at most 3 rounds.
- Split into 2–3 short bubbles only when content naturally segments.
- Send with an idempotency key derived from the batch's first message id,
  suffixed per bubble. Never manually retry a failed send.
- Never approve a new sender from inside WeChat; approval happens only in
  the Muse main chat.

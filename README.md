# CDN — Content Delivery Network on Telegram

A content delivery network built on top of Telegram's unlimited storage, powered by bots.

## Overview

This project turns Telegram into a full CDN: content is uploaded into a storage container (a channel acting as the storage space), and the bot generates a unique link for every piece of content sent there.

But it does more than just store and serve files:

- **Sponsor channels** — admins can attach one or more sponsors to each piece of content. Before a user can access the content, the bot verifies that they've joined every attached sponsor channel.
- **Flexible sponsor verification** — adding the bot to a sponsor channel is the easy path. 
- **Multi-sponsor support** — content can carry multiple sponsors at once; the user must satisfy all of them before the content is delivered.

> **Note:** This is a basic implementation meant to get you started. It covers the core flow — storage, link generation, and (multi-)sponsor verification — but you're encouraged to extend it with your own features (analytics, rate limiting, admin dashboards, etc.).

## How It Works

1. A file is sent to the **storage channel** (the container).
2. The bot captures the message and **generates a shareable link** for that content.
3. When someone opens the link, the bot checks whether any **sponsors** are attached.
4. If sponsors exist, the bot **verifies the user has joined every sponsor channel** before delivering the content.
5. Once all sponsors are satisfied, the content is delivered to the user.

## Behavior

### Admin Behavior

```mermaid
flowchart LR
    A[Admin uploads content] --> B[Bot captures message]
    B --> C[Bot generates shareable link]
    A2[Admin attaches one or more sponsors] --> A3{Bot in sponsor channel?}
    A3 -- Yes --> A4[Bot verifies membership directly]
    A3 -- No --> A5[Admin configures Telegram API access]
    A5 --> A4
    A4 --> C
```

### User Access Flow

```mermaid
flowchart LR
    D[User opens link] --> E{Sponsors attached?}
    E -- No --> H[Deliver content]
    E -- Yes --> F{More sponsors to check?}
    F -- No --> H
    F -- Yes --> G{Bot member of sponsor channel?}
    G -- Yes --> G1[Check membership via bot]
    G -- No --> G2[Check membership via Telegram API]
    G1 --> I{User joined?}
    G2 --> I
    I -- No --> J[Ask user to join sponsor]
    J --> I
    I -- Yes --> F
    H --> K[Content delivered]
```

## Getting Started

1. Install the dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```
2. Set your bot token on main.py.
3. Run the bot:

   ```bash
   python3 main.py
   ```
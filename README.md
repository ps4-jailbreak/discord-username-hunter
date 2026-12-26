# Discord Username Hunter

A Discord bot for generating memorable username ideas and maintaining a candidate watchlist.

## Commands
- `/ideas count:5` generates username ideas.
- `/track username` adds a candidate.
- `/watchlist` lists candidates.
- `/untrack username` removes a candidate.

## Important limitations
This project does not automatically check Discord username availability. Discord does not provide a general public bulk-availability lookup endpoint. Check candidate names through Discord's official interface. The watchlist is stored in memory and resets when the service restarts.

Render's free web services may spin down after inactivity, so this configuration does not guarantee 24/7 uptime. A continuously running background worker may require a paid plan.

## Setup
1. Create a Discord application and bot in the Discord Developer Portal.
2. Invite it to your server with the `bot` and `applications.commands` scopes.
3. Add the bot token to Render as the secret environment variable `DISCORD_TOKEN`.
4. Never commit the token to GitHub or send it in chat.

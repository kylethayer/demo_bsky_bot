# Demo Bluesky Bot

This shows how to make a bluesky bot that runs once every day at 9:00am.

You will need to modify the `bluesky_keys.py` with your own account info.

To change the bot actions, you will need to update `bot.py` to make it do what you want.

To change the bot timing or use additional python libraries, you will need to modify .github/workflows/run-bot-action.yml. 
- To change timing, change the cron line (`- cron: '0 0 31 2 *'`) to make it whatever schedule you want.
  - Our default is to never run (set to as only running on the non-existant Feb 31st), but you can make your own schedule using the [w3schools Cron Expression Builder](https://www.w3schools.com/tools/tool_cron_builder.php) 
- To use additional libraries add more pip install lines like the one we already have `- run: pip install atproto` but with whatever other libraries you need

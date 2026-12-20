import logging

import yaml
from pytz import timezone
from sanitize import remove_emoji, sanitize

local_timezone = timezone("Europe/Warsaw")

# Events listed here will be skipped from being added to the website
# Useful for skipping events in series
SKIPPED_EVENTS = [
    ("TRUG", "2026-10-24"),
    ("Dzień otwarty cotygodniowe", "2026-12-24"),
    ("Zobaczyć więcej - kino i psychoedukacja", "2026-10-05"),
    ("Testowanie na produkcji", "2026-09-20"),
    ("Dzień otwarty cotygodniowe", "2026-08-28"),
    ("Dzień otwarty cotygodniowe", "2026-09-11"),
    ("event_name", "event_date"),
]
class MyDumper(yaml.Dumper):
    def increase_indent(self, flow=False, indentless=False):
        return super(MyDumper, self).increase_indent(flow, False)


def _process_event(event, event_dir):
    logging.info(f"Processing event: {event.name}...")
    
    logging.info(
        f"Creator: {event.creator} [{event.creator_id}], description: {event.description}, time: {event.start_time}, status: {event.status}"
    )
    start_time = event.start_time.astimezone(local_timezone)
    if event.channel:
        formatted_time = start_time.strftime('%Y-%m-%d %H:%M')
    else:
        end_time = event.end_time.astimezone(local_timezone)
        formatted_time = f"{start_time.strftime('%Y-%m-%d %H:%M')}-{end_time.strftime('%H:%M')}"

    front_matter = {
        "title": remove_emoji(event.name),
        "tags": ["hs3"],
        "outputs": ["html", "calendar"],
        "discord_event": {
            "id": event.id,
            "link": "https://hs3.pl/join",
            "interested": event.user_count,
            "organizer": event.creator.name,
            "location": event.location,
        },
        "eventInfo": {
            "dates": {
                "extra": {
                    formatted_time : None
                }
            }
        },
    }

    if event.cover_image:
        front_matter["featureImage"] = event.cover_image.url

    file_content = f"""\
---
{yaml.dump(front_matter, Dumper=MyDumper, sort_keys=False, allow_unicode=True)}
---

{event.description or ""}
"""
    logging.info(f"Event file data:\n{file_content}")

    date_path = event_dir.joinpath(start_time.strftime("%Y/%m/%d"))
    filename = f"{start_time.strftime('%Y-%m-%d')}-{sanitize(event.name)}.md"
    file_path = date_path / filename

    try:
        date_path.mkdir(parents=True, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(file_content)
        logging.info(f"Created event file '{file_path}'")
    except Exception as e:
        logging.exception(f"Failed to write '{file_path}': {str(e)}")
        raise


async def add_discord_events(client, event_dir):
    for guild in client.guilds:
        logging.info(f"Scraping guild: {guild.name}")

        for event in guild.scheduled_events:
            event = await guild.fetch_scheduled_event(event.id)
            if event.channel and not event.channel.permissions_for(guild.default_role).connect:
                logging.info(f"Skipping private channel event: {event.name}")
                continue
            event_date = event.start_time.astimezone(local_timezone).strftime("%Y-%m-%d")
            event.name = event.name.replace('"', '')
            if (event.name, event_date) in SKIPPED_EVENTS:
                logging.info(f"Appending ODWOŁANY! for {event.name} ({event_date})")
                event.name = f"ODWOŁANO! {event.name}"
            _process_event(event, event_dir)

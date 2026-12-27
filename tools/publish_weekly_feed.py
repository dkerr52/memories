"""Publish a weekly RSS edition from the Memories website's prompt data."""
from datetime import date, datetime, time, timedelta
from email.utils import format_datetime
from html import escape
import argparse
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://memories.dskerr.com/"
FEED = "https://raw.githubusercontent.com/dkerr52/memories/main/email-feed.xml"
EASTERN = ZoneInfo("America/New_York")


def parse_prompts(html):
    def array(name):
        marker = re.search(r"\bconst\s+" + re.escape(name) + r"\s*=\s*", html)
        if marker is None:
            raise ValueError("Could not find " + name)
        return json.JSONDecoder().raw_decode(html[marker.end():])[0]

    titles, questions, writing, interviews = map(
        array, ("titles", "questions", "writingQuestions", "interviews")
    )
    if not len(titles) == len(questions) == len(writing) == len(interviews):
        raise ValueError("The weekly prompt arrays must have the same length")
    start = re.search(r"\bconst\s+start\s*=\s*Date\.UTC\((\d+),\s*(\d+),\s*(\d+)\)", html)
    if start is None:
        raise ValueError("Could not find prompt start date")
    y, m, d = map(int, start.groups())
    first = date(y, m + 1, d)
    if first.weekday() != 0:
        raise ValueError("The prompt start date must be a Monday")
    return first, list(zip(titles, questions, writing, interviews))


def edition_day(now):
    local = now.astimezone(EASTERN)
    day = local.date() + timedelta(days=1) if local.hour == 23 else local.date()
    return day - timedelta(days=day.weekday())


def make_feed(day, first, prompts):
    rss = ET.Element("rss", {"version": "2.0"})
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = "Did I Ever Tell You About …?"
    ET.SubElement(channel, "link").text = SITE
    ET.SubElement(channel, "description").text = "Free weekly prompts to help you preserve your family memories."
    ET.SubElement(channel, "language").text = "en-us"
    ET.SubElement(channel, "{http://www.w3.org/2005/Atom}link", {
        "href": FEED, "rel": "self", "type": "application/rss+xml",
    })
    index = (day - first).days // 7
    if day == first - timedelta(weeks=1):
        stamp = day.isoformat()
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = "Welcome to Did I Ever Tell You About …?"
        ET.SubElement(item, "link").text = SITE
        ET.SubElement(item, "guid", {"isPermaLink": "false"}).text = SITE + "welcome/" + stamp
        ET.SubElement(item, "pubDate").text = format_datetime(
            datetime.combine(day, time.min, EASTERN)
        )
        ET.SubElement(item, "description").text = (
            "<p>Your stories deserve to be remembered. Beginning Monday, January 4, "
            "you'll receive a free weekly prompt to help you capture and preserve your "
            "family memories, one story at a time.</p>"
            '<p><a href="' + SITE + '">Explore Did I Ever Tell You About …?</a></p>'
        )
    elif 0 <= index < len(prompts):
        title, question, writing, interviews = prompts[index]
        stamp = (first + timedelta(weeks=index)).isoformat()
        link = SITE + "?prompt=" + stamp
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = title
        ET.SubElement(item, "link").text = link
        ET.SubElement(item, "guid", {"isPermaLink": "true"}).text = link
        ET.SubElement(item, "pubDate").text = format_datetime(
            datetime.combine(date.fromisoformat(stamp), time.min, EASTERN)
        )
        def group(heading, items):
            return "<p><strong>" + escape(heading) + "</strong></p><ul>" + "".join(
                "<li>" + escape(q) + "</li>" for q in items
            ) + "</ul>"
        ET.SubElement(item, "description").text = (
            "<p>" + escape(question) + "</p>"
            + group("Write about your own memories", writing)
            + group("Interview someone about their memories", interviews)
            + '<p><a href="' + escape(link, quote=True) + '">Download the free fillable PDF worksheet</a></p>'
            + '<p>Need help remembering? <a href="' + SITE + 'joggers.html">Explore Memory Joggers</a>.</p>'
        )
    ET.indent(rss)
    return ET.tostring(rss, encoding="utf-8", xml_declaration=True) + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", type=date.fromisoformat)
    parser.add_argument("--output", type=Path, default=ROOT / "email-feed.xml")
    args = parser.parse_args()
    first, prompts = parse_prompts((ROOT / "index.html").read_text(encoding="utf-8"))
    day = args.date or edition_day(datetime.now(EASTERN))
    args.output.write_bytes(make_feed(day, first, prompts))


if __name__ == "__main__":
    main()

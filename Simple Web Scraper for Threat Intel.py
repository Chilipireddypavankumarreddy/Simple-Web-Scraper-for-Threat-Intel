import urllib.request
import xml.etree.ElementTree as ET

RSS_FEED = "https://feeds.feedburner.com/TheHackersNews"

def fetch_threat_intelligence():
    try:
        response = urllib.request.urlopen(RSS_FEED)
        xml_data = response.read()

        root = ET.fromstring(xml_data)

        print("=" * 70)
        print("LATEST CYBERSECURITY THREAT INTELLIGENCE NEWS")
        print("=" * 70)

        count = 0

        for item in root.findall(".//item"):
            title = item.find("title")
            link = item.find("link")

            if title is not None:
                count += 1
                print(f"\n{count}. {title.text}")

            if link is not None:
                print(f"   Link: {link.text}")

            if count == 10:
                break

    except Exception as e:
        print("Error:", e)

fetch_threat_intelligence()
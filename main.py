import urllib.robotparser as robotparser

robots_url = "https://dorar.net/robots.txt"
target_url = "https://dorar.net/"

rp = robotparser.RobotFileParser()
rp.set_url(robots_url)
rp.read()

if rp.can_fetch("*", target_url):
    print("✅ Scraping is allowed")
else:
    print("❌ Scraping is NOT allowed")

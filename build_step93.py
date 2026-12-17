import os
import re
import shutil

remove = ["graphic-5.jpg", "graphic-6.jpg", "graphic-10.jpg", "graphic-11.jpg"]

shutil.copyfile("portfolio.html", "portfolio.html.bak")

with open("portfolio.html", "r", encoding="utf-8") as f:
    content = f.read()

for name in remove:
    pattern = r'[ \t]*<div class="portfolio-item"[^>]*>\s*<div class="portfolio-image"><img src="assets/images/portfolio/' + re.escape(name) + r'"[^>]*></div></div>[ \t]*\n?'
    content, count = re.subn(pattern, "", content)
    print(name + ": removed " + str(count) + " from portfolio.html")

with open("portfolio.html", "w", encoding="utf-8") as f:
    f.write(content)

backup_folder = "../removed-graphics-backup"
os.makedirs(backup_folder, exist_ok=True)

for name in remove:
    src = "assets/images/portfolio/" + name
    if os.path.exists(src):
        shutil.move(src, backup_folder + "/" + name)
        print(name + ": file moved to " + backup_folder)
    else:
        print(name + ": file not found (skipped)")

remaining = len(re.findall(r'data-category="graphics"', content))
print("Graphics left in the portfolio: " + str(remaining))

import os
import re
import shutil

backup = "../backup-hero-copy"
if not os.path.exists(backup):
    os.makedirs(backup)
    shutil.copyfile("index.html", backup + "/index.html")
    print("Backup saved in " + backup)
else:
    print("Backup folder already exists, keeping the original backup.")

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

headline = """<h1 class="hero-headline">A great product means nothing if nobody sees it. We build it, then put it in front of <span class="highlight">the people ready to buy</span>.</h1>"""

subtext = """<p class="hero-subtext">
      Building and marketing are usually split between two people who never talk. We do both under one roof, so nothing gets lost between your product and your customers. We took a TikTok account from zero to 31,400+ views and 694 followers, all organic. Book a free 20-minute strategy call and we will show you 2 to 3 quick wins for your brand, no strings attached.
    </p>"""

buttons = """<div class="hero-cta">
      <a href="contact.html" class="btn btn-primary">Book Your Free Strategy Call</a>
      <a href="case-studies.html" class="btn btn-secondary">See Our Results</a>
    </div>"""

content, h = re.subn(r'<h1 class="hero-headline">.*?</h1>', lambda m: headline, content, count=1, flags=re.S)
content, s = re.subn(r'<p class="hero-subtext">.*?</p>', lambda m: subtext, content, count=1, flags=re.S)
content, b = re.subn(r'<div class="hero-cta">.*?</div>', lambda m: buttons, content, count=1, flags=re.S)

print("Headline replaced: " + str(h))
print("Intro paragraph replaced: " + str(s))
print("Buttons replaced: " + str(b))

if h == 1 and s == 1 and b == 1:
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(content)
    print("index.html updated successfully")
else:
    print("WARNING: one part was not found, so nothing was saved.")

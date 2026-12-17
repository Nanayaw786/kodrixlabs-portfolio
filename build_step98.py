import os
import shutil

backup = "../backup-about-copy"
if not os.path.exists(backup):
    os.makedirs(backup)
    shutil.copyfile("about.html", backup + "/about.html")
    print("Backup saved in " + backup)
else:
    print("Backup folder already exists, keeping the original backup.")

with open("about.html", "r", encoding="utf-8") as f:
    content = f.read()

start = content.find('<div class="container about-inner">')
end = content.find("</section>", start)

if start == -1 or end == -1:
    print("WARNING: About section not found. No changes made.")
else:
    new_inner = """<div class="container about-inner">
    <div class="section-tag">About Us</div>
    <h2>Most agencies make you choose between a builder and a marketer. We are both.</h2>
    <p>
      A. Mensah Tech is a Ghana-based team led by Samuel Annane Mensah. We design and build websites and mobile apps, then put them in front of the right people through social media, content and digital marketing. One team means one plan, one point of contact, and nothing lost between the people who build and the people who sell.
    </p>
    <p>
      We don't ask you to take our word for it. We grew a TikTok account from zero to 31,400+ views and 694 followers, all organic, with strong hooks, audience research and every post optimized against real analytics. We bring that same discipline to every project, and everything we make is designed to look as sharp as it performs.
    </p>
    <div class="about-highlights">
      <div class="highlight-card">
        <h3>One Team, Full Ownership</h3>
        <p>We build it and we grow it. No handoffs, no finger-pointing, one team accountable for your results.</p>
      </div>
      <div class="highlight-card">
        <h3>Proof, Not Promises</h3>
        <p>Real numbers from real accounts. See the full breakdown in our case study.</p>
      </div>
      <div class="highlight-card">
        <h3>Built for Remote</h3>
        <p>Based in Accra, working with clients worldwide. Clear updates, reliable delivery and simple communication.</p>
      </div>
    </div>
    <div class="about-cta" style="grid-column: 1 / -1; margin-top: 48px;">
      <a href="contact.html" class="btn btn-primary">Book a Free Strategy Call</a>
    </div>
  </div>
"""
    content = content[:start] + new_inner + content[end:]
    with open("about.html", "w", encoding="utf-8") as f:
        f.write(content)
    print("about.html updated successfully")

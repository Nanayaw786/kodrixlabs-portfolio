import os
import re
import shutil

backup = "../backup-services-contact-copy"
if not os.path.exists(backup):
    os.makedirs(backup)
    shutil.copyfile("services.html", backup + "/services.html")
    shutil.copyfile("contact.html", backup + "/contact.html")
    print("Backup saved in " + backup)
else:
    print("Backup folder already exists, keeping the original backup.")

# ---------- SERVICES ----------
with open("services.html", "r", encoding="utf-8") as f:
    services = f.read()

descriptions = [
    ("Software Development",
     "Custom software and web applications built around your business problem, so you spend less time on manual work and more time growing."),
    ("Mobile App Development",
     "iOS and cross-platform apps built for real users, from first idea to launch day, so your customers can reach you from their pocket."),
    ("Website Development",
     "Fast, modern, mobile-friendly websites designed to turn visitors into enquiries and customers, not just to look good."),
    ("Digital Marketing",
     "Cross-platform marketing that puts your brand in front of people who are already looking for what you sell."),
    ("Social Media Management",
     "We run your accounts end to end, with the content calendar, posting and community, so your audience grows while you run your business."),
    ("Content Strategy & Short-Form Video",
     "Scroll-stopping Reels and TikToks built on strong hooks and audience research. It is the method behind our 31,400+ views from zero."),
    ("Graphic Design",
     "On-brand graphics, carousels and flyers that make your business look established and trustworthy at first glance."),
    ("Analytics & Reporting",
     "Clear reports that show what is working, what is not and what we will do next, so every decision is backed by data."),
]

done = 0
for title, text in descriptions:
    title_pattern = re.escape(title).replace("\\ ", " ").replace("&", "&(?:amp;)?")
    pattern = r"(<h3>\s*" + title_pattern + r"\s*</h3>\s*<p>).*?(</p>)"
    services, n = re.subn(pattern, lambda m, t=text: m.group(1) + t + m.group(2), services, count=1, flags=re.S)
    done += n
    if n == 0:
        print("NOT FOUND: " + title)

print("Service descriptions rewritten: " + str(done) + " of 8")

start = services.find('<section class="services"')
h2_pattern = re.compile(r"<h2>.*?</h2>", re.S)
head = services[:start]
tail = services[start:]
tail, h = h2_pattern.subn("<h2>Everything it takes to get your brand built and noticed, from one team.</h2>", tail, count=1)
services = head + tail
print("Services heading replaced: " + str(h))

if "services-cta" not in services:
    idx = services.find("</section>", start)
    before = services[:idx].rstrip()
    if before.endswith("</div>"):
        cta = """
    <div class="services-cta" style="margin-top: 56px; text-align: center;">
      <p style="margin-bottom: 20px; font-size: 1.1rem;">Not sure which service fits? Tell us your goal and we will show you 2 to 3 quick wins, free.</p>
      <a href="contact.html" class="btn btn-primary">Book a Free Strategy Call</a>
    </div>
  """
        before = before[:-len("</div>")] + cta + "</div>"
        services = before + "\n" + services[idx:]
        print("Services call-to-action added")
    else:
        print("WARNING: could not place the services button")

with open("services.html", "w", encoding="utf-8") as f:
    f.write(services)

# ---------- CONTACT ----------
with open("contact.html", "r", encoding="utf-8") as f:
    contact = f.read()

contact, c1 = re.subn(r"<h2>.*?</h2>", "<h2>Tell us what you want to build. We will show you how to get it seen.</h2>", contact, count=1, flags=re.S)
contact, c2 = re.subn(r'<p class="section-subtext">.*?</p>',
    '<p class="section-subtext">Send a message and we will reply with 2 to 3 quick wins for your brand, free. No pressure and no obligation. We work with clients worldwide, remote or in Accra.</p>',
    contact, count=1, flags=re.S)

print("Contact heading replaced: " + str(c1))
print("Contact intro replaced: " + str(c2))

with open("contact.html", "w", encoding="utf-8") as f:
    f.write(contact)

print("Done.")

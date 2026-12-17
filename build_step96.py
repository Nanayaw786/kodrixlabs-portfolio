import os
import re
import shutil

pages = [
    "index.html",
    "about.html",
    "services.html",
    "pricing.html",
    "skills.html",
    "case-studies.html",
    "portfolio.html",
    "contact.html",
]

backup = "../backup-before-ai-removal"
if os.path.exists(backup):
    print("Backup folder already exists, keeping the original backup.")
else:
    os.makedirs(backup + "/css")
    for p in pages:
        shutil.copyfile(p, backup + "/" + p)
    shutil.copyfile("css/style.css", backup + "/css/style.css")
    print("Backup saved in " + backup)

whatsapp_button = """<a href="https://wa.me/233505216213?text=Hi%20A.%20Mensah%20Tech%2C%20I%20found%20your%20website%20and%20I%27d%20like%20to%20talk%20about%20a%20project." class="whatsapp-fab" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="30" height="30" fill="#ffffff">
    <path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21h.01c5.46 0 9.9-4.45 9.9-9.91 0-2.65-1.03-5.14-2.9-7.01A9.876 9.876 0 0 0 12.04 2zm0 1.67c2.2 0 4.27.86 5.82 2.42a8.183 8.183 0 0 1 2.41 5.82c0 4.54-3.7 8.23-8.24 8.23-1.48 0-2.93-.4-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.188 8.188 0 0 1-1.26-4.38c.01-4.55 3.71-8.23 8.26-8.23zm-4.52 4.7c-.16 0-.42.06-.64.31-.22.25-.85.83-.85 2.02 0 1.19.87 2.34.99 2.5.12.16 1.7 2.72 4.19 3.71 2.07.82 2.49.66 2.94.62.45-.04 1.45-.59 1.65-1.16.2-.57.2-1.06.14-1.16-.06-.1-.22-.16-.46-.28-.24-.12-1.45-.71-1.67-.79-.22-.08-.39-.12-.55.12-.16.24-.63.79-.77.95-.14.16-.28.18-.52.06-.24-.12-1.02-.38-1.94-1.2-.72-.64-1.2-1.43-1.34-1.67-.14-.24-.01-.37.11-.49.11-.11.24-.28.36-.42.12-.14.16-.24.24-.4.08-.16.04-.3-.02-.42-.06-.12-.55-1.34-.76-1.83-.2-.48-.4-.42-.55-.42h-.47z"/>
  </svg>
</a>
"""

fab_pattern = re.compile(r'<div class="contact-fab-wrapper" id="contactFabWrapper">.*?</svg>\s*</button>\s*</div>\s*', re.S)
widget_pattern = re.compile(r'<elevenlabs-convai.*?</elevenlabs-convai>\s*', re.S)
script_pattern = re.compile(r'<script[^>]*convai-widget-embed[^>]*></script>\s*', re.S)

for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        content = f.read()

    content, w = widget_pattern.subn("", content)
    content, s = script_pattern.subn("", content)
    content, fab = fab_pattern.subn(lambda m: whatsapp_button, content)

    added = ""
    if "whatsapp-fab" not in content:
        content = content.replace("</body>", whatsapp_button + "</body>", 1)
        added = ", WhatsApp button added"

    with open(page, "w", encoding="utf-8") as f:
        f.write(content)

    print(page + ": AI widget " + str(w) + ", AI script " + str(s) + ", old button replaced " + str(fab) + added)

css_block = r"""

/* ===================================
   44. WHATSAPP BUTTON
=================================== */
.whatsapp-fab {
  position: fixed;
  right: 24px;
  bottom: 24px;
  width: 62px;
  height: 62px;
  border-radius: 50%;
  background: #25D366;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8px 26px rgba(37, 211, 102, 0.45);
  z-index: 1600;
  animation: waPulse 2.6s infinite;
  transition: transform 0.2s ease;
}

.whatsapp-fab:hover {
  transform: scale(1.08);
}

@keyframes waPulse {
  0% { box-shadow: 0 8px 26px rgba(37, 211, 102, 0.45), 0 0 0 0 rgba(37, 211, 102, 0.5); }
  70% { box-shadow: 0 8px 26px rgba(37, 211, 102, 0.45), 0 0 0 18px rgba(37, 211, 102, 0); }
  100% { box-shadow: 0 8px 26px rgba(37, 211, 102, 0.45), 0 0 0 0 rgba(37, 211, 102, 0); }
}

@media (max-width: 700px) {
  .whatsapp-fab {
    right: 16px;
    bottom: 16px;
    width: 56px;
    height: 56px;
  }
}
"""

with open("css/style.css", "r", encoding="utf-8") as f:
    css_existing = f.read()

if "44. WHATSAPP BUTTON" in css_existing:
    print("WhatsApp button CSS already added (skipped)")
else:
    with open("css/style.css", "a", encoding="utf-8") as f:
        f.write(css_block)
    print("WhatsApp button CSS added")

leftover = False
for page in pages:
    with open(page, "r", encoding="utf-8") as f:
        text = f.read()
    for word in ["elevenlabs", "convai", "Chat with AI", "contact-fab"]:
        if word in text:
            leftover = True
            print("LEFT OVER in " + page + ": " + word)

if not leftover:
    print("No AI chat code left on any page.")

#!/usr/bin/env python3
"""Generates the six static service/city pages into public/<slug>/index.html.

Run from the repo root:  python3 tools/gen_pages.py
Edit the PAGES data below, re-run, commit the regenerated HTML.
Shared styling lives in public/service.css.
"""
import html, json, os, urllib.parse

SITE = "https://neonestx.com"
PHONE_TEL = "+919422481711"
PHONE_TXT = "+91 94224 81711"
EMAIL = "info@neonestx.com"
GA = "G-DD8XCK7ZRR"
FONT = "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap"

LOGO = ('<svg class="nn-logo" width="26" height="26" viewBox="0 0 48 48" aria-hidden="true">'
        '<circle class="nn-r1" cx="24" cy="24" r="20" fill="none" stroke="#00E6C8" stroke-width="3" stroke-linecap="round" stroke-dasharray="90 180"/>'
        '<circle class="nn-r2" cx="24" cy="24" r="13" fill="none" stroke="#00A8E8" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="60 180"/></svg>')
WA_ICON = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35zM12.04 21.5a9.4 9.4 0 0 1-4.79-1.31l-.34-.2-3.56.93.95-3.47-.22-.36a9.4 9.4 0 1 1 7.97 4.41zm8-17.42A11.3 11.3 0 0 0 12.04.75C5.8.75.72 5.83.72 12.07c0 2 .52 3.95 1.52 5.66L.62 23.25l5.65-1.48a11.3 11.3 0 0 0 5.77 1.47c6.24 0 11.32-5.08 11.32-11.32 0-3.02-1.18-5.87-3.32-8z"/></svg>')

NAV = [  # label used in the "More from Neonest" block
    ("smart-home-design", "AI designer: upload drawings"),
    ("plan-your-smart-home", "Plan your smart home"),
    ("smart-home-automation-mumbai", "Mumbai"),
    ("home-automation-navi-mumbai", "Navi Mumbai"),
    ("home-automation-thane", "Thane"),
    ("smart-door-locks-mumbai", "Smart Locks"),
    ("smart-switches-touch-panels", "Switches &amp; Panels"),
    ("retrofit-home-automation", "Retrofit"),
]

def e(s):  # escape for attributes / JSON-in-HTML text
    return html.escape(s, quote=True)

def card(title, text, img=None, alt=None, w=320, h=320):
    pic = f'<img class="pimg" src="{img}" alt="{e(alt or title)}" width="{w}" height="{h}" loading="lazy" decoding="async">' if img else ''
    return f'<div class="card">{pic}<h3>{title}</h3><p>{text}</p></div>'

def grid(cards):
    return '<div class="grid">\n' + '\n'.join(cards) + '\n</div>'

AUTOMATE = grid([
    card("Lighting &amp; scenes", "Dimming, colour temperature and one-tap scenes like Good Morning, Movie Night and Good Night. Lights follow your routine instead of you walking room to room."),
    card("Smart door locks", '3D face recognition, fingerprint, RFID card, passcode and one-time passwords for guests and staff — with a log of who entered and when. <a href="/smart-door-locks-mumbai/">See the lock range</a>.'),
    card("Touch panels &amp; switches", 'Glass touch switches and 3.5", 4" and 6" wall panels that control lights, fans, ACs, curtains and music from one place. <a href="/smart-switches-touch-panels/">See switches and panels</a>.'),
    card("Curtains &amp; blinds", "Silent curtain motors with precise positioning, scheduled to open at sunrise or close automatically for privacy."),
    card("AC, TV &amp; appliances", "An IR blaster lets you control existing ACs, TVs and music systems from your phone or by voice — no new appliances needed."),
    card("Security &amp; monitoring", "Smart video door phones, motion sensors and CCTV integration with real-time alerts, so you can see who is at the door from anywhere."),
]) + '\n<p>Everything works with <strong>Alexa, Google Home, Apple Home, Siri and SmartThings</strong>, and runs on Zigbee, Wi-Fi, Matter, Thread and Bluetooth for fast, reliable control.</p>'

WHY = '''<ul class="ticks">
<li><strong>International brand, local team.</strong> Neonest has a presence in China and the UAE and is brought to India by <a href="https://www.technometics.com/" target="_blank" rel="noopener">Technometics</a>, an IT services company with decades of experience.</li>
<li><strong>Wired or wireless.</strong> We automate new construction during fit-out, and <a href="/retrofit-home-automation/">retrofit finished homes</a> without breaking walls.</li>
<li><strong>Start small, upgrade later.</strong> Begin with a Basic package and move to Elite or Premium as your needs grow. The system is modular.</li>
<li><strong>Projects in premium developments</strong> including Hiranandani, Lodha, Runwal and Dosti properties.</li>
<li><strong>One point of contact</strong> for design, supply, installation, app setup and after-sales support.</li>
</ul>'''

HOW = '''<ol class="steps">
<li><strong>Free consultation.</strong> Tell us about your home on a call or WhatsApp.</li>
<li><strong>Site visit &amp; design.</strong> We survey the wiring, plan each room and suggest a package.</li>
<li><strong>Transparent quote.</strong> Device-by-device pricing, so you know exactly what you are paying for.</li>
<li><strong>Installation.</strong> Our technicians install, configure scenes and connect voice assistants.</li>
<li><strong>Handover &amp; support.</strong> We train your family on the app and stay available for support.</li>
</ol>'''

HOW_LINK = '<a href="/smart-home-automation-mumbai/#how-it-works">how a Neonest project runs, step by step</a>'

PAGES = [
 dict(
  slug="smart-home-automation-mumbai",
  title="Smart Home Automation Company in Mumbai | Neonest",
  desc="Smart lighting, door locks, touch panels, curtain motors and security for Mumbai apartments and villas. Free consultation: +91 94224 81711.",
  h1="Smart Home Automation in Mumbai", crumb="Smart Home Automation in Mumbai",
  lead="Neonest designs and installs smart home automation for apartments, penthouses and villas across Mumbai — from a single smart lock to a fully automated home controlled by app and voice.",
  wa="smart home automation in mumbai",
  img=("/hero-living-room.webp", "/hero-living-room-768.webp", 1344, 768, "Living room with Neonest smart lighting and touch panel control"),
  cities=["Mumbai"],
  body=f'''<h2>Home automation built for Mumbai apartments</h2>
<p>Most Mumbai homes are apartments with finished interiors, concealed wiring and limited space for new equipment. Neonest is designed for exactly that: compact Zigbee gateways, touch switches that fit standard modular boxes, and retrofit controllers that sit behind your existing switches. For homes under construction or interior renovation, we plan wired automation with your architect or electrician from the start.</p>
<p>Whether you want to switch off every light from bed, let the maid in with a one-time password while you are at work, or have the AC cool the bedroom before you reach home, we build the system around how your family lives.</p>
<h2>What we automate</h2>
{AUTOMATE}
<h2>Why homeowners choose Neonest</h2>
{WHY}
<h2 id="how-it-works">How it works</h2>
{HOW}''',
  areas_h="Areas we serve in Mumbai",
  areas=["Bandra","Juhu","Andheri","Powai","Worli","Lower Parel","Goregaon","Malad","Chembur","Ghatkopar","Mulund","Colaba"],
  zones=[
   ("South &amp; Central Mumbai", "Colaba, Worli and Lower Parel are mostly finished high-rise apartments and older buildings with concealed wiring. Retrofit controllers and wireless devices suit these homes, because nothing has to be broken or repainted."),
   ("Western suburbs", "From Bandra and Juhu to Andheri, Goregaon and Malad, many buildings are being redeveloped and many flats renovated. If interior work is on, that is the moment to plan touch switch plates, curtain motors and a wall panel."),
   ("Central &amp; eastern suburbs", "Powai, Chembur, Ghatkopar and Mulund have larger apartments and township projects. These suit whole-home scenes, with a scene controller in each bedroom and a touch panel in the living room."),
  ],
  faqs=[
   ("How much does home automation cost in Mumbai?", "It depends on the number of rooms and devices. A single-room or smart-lock setup costs far less than a full-home system. Neonest offers Basic, Elite and Premium packages, and we give a device-by-device quote after a free site visit."),
   ("Can you automate my flat without breaking walls?", "Yes. Our retrofit controllers and wireless devices work with your existing wiring, so most finished Mumbai apartments can be automated without chasing walls or repainting."),
   ("Will it work with Alexa and Google Home?", "Yes. Neonest works with Amazon Alexa, Google Home, Apple Home, Siri and SmartThings, and supports Matter, Zigbee, Thread, Wi-Fi and Bluetooth."),
   ("Will my switches still work if the internet goes down?", "Yes. Touch control works locally at the switch, and Zigbee scenes run through the local gateway. Controlling the home from outside needs an internet connection."),
   ("Which areas of Mumbai do you serve?", "We serve Mumbai city and suburbs, as well as Navi Mumbai and Thane. Call or WhatsApp us with your location to book a visit."),
  ],
 ),
 dict(
  slug="home-automation-navi-mumbai",
  title="Home Automation in Navi Mumbai | Neonest Smart Homes",
  desc="Smart lighting, locks, touch panels and security for Vashi, Nerul, Kharghar, Panvel and Seawoods homes. Free site visit: +91 94224 81711.",
  h1="Home Automation in Navi Mumbai", crumb="Home Automation in Navi Mumbai",
  lead="Upgrade your Navi Mumbai home with smart lighting, digital door locks, touch panels, curtain motors and security — installed and supported by Neonest.",
  wa="home automation in navi mumbai",
  img=("/lifestyle-living-room.webp", None, 1184, 864, "Living room with automated lighting scenes and motorised curtains"),
  cities=["Navi Mumbai"],
  body=f'''<h2>Smart homes for new and existing Navi Mumbai flats</h2>
<p>Navi Mumbai has a large number of new residential towers in Kharghar, Ulwe, Panvel and Seawoods, where possession is the ideal moment to automate — before furniture and false ceilings go in. We work alongside your interior designer so that wired touch panels, curtain tracks and sensors are planned into the fit-out.</p>
<p>For established homes in Vashi, Nerul and Belapur, our wireless and retrofit devices add automation without rewiring. Start with the rooms you use most, then expand room by room.</p>
<h2>What to decide before interiors start</h2>
<p>If you have just taken possession, a few early decisions save cost and rework later. These are the points we go through with you and your interior designer:</p>
<ul class="ticks">
<li><strong>Switchboards.</strong> Which boards become glass touch plates, so the right modular boxes go into the wall. See the <a href="/smart-switches-touch-panels/">plate and panel options</a>.</li>
<li><strong>Curtains.</strong> Which windows get motorised tracks, and a power point near each of them.</li>
<li><strong>Main door.</strong> A <a href="/smart-door-locks-mumbai/">smart lock</a> matched to the door the builder has fitted, with a video doorbell or door phone if you want one.</li>
<li><strong>ACs and TVs.</strong> An IR blaster in each room that should have app and voice control of existing appliances.</li>
<li><strong>Central control.</strong> Whether you want a wall touch panel, and where it should sit.</li>
</ul>
<p>Have the builder's electrical layout? <a href="/smart-home-design/">Upload it to the AI designer</a> for a first room-by-room design, or <a href="/plan-your-smart-home/">plan it yourself room by room</a>.</p>
<h2>Already moved in?</h2>
<p>You do not need to redo the interiors. <a href="/retrofit-home-automation/">Retrofit controllers</a> fit behind the switchboards you already have, and wireless scene controllers stick to any wall. Most rooms are done within a day.</p>
<h2>Working with Neonest</h2>
<p>You deal with one team for design, supply, installation, app setup and support. The system is modular, so a Basic package can grow into Elite or Premium later. Read {HOW_LINK}.</p>''',
  areas_h="Areas we serve in Navi Mumbai",
  areas=["Vashi","Sanpada","Nerul","Seawoods","Belapur","Kharghar","Kamothe","Panvel","Ulwe","Airoli","Ghansoli","Koparkhairane"],
  zones=[
   ("Kharghar, Ulwe, Panvel &amp; Kamothe", "Newer towers where many owners are at possession or doing interiors. We plan wired panels, curtain tracks and sensors into the fit-out."),
   ("Vashi, Sanpada, Nerul, Seawoods &amp; Belapur", "Established homes with finished interiors. Retrofit and wireless devices add automation without rewiring, one room at a time."),
   ("Airoli, Ghansoli &amp; Koparkhairane", "A mix of new and lived-in flats. A smart lock, a video doorbell and one or two rooms on voice control make a practical first step."),
  ],
  faqs=[
   ("Is it better to automate at possession or after moving in?", "At possession or during interiors is ideal because wired panels and curtain motors can be planned in. But we also retrofit homes that are already furnished, using wireless devices."),
   ("Do you install smart locks in Navi Mumbai?", "Yes. We supply and install smart door locks with face recognition, fingerprint, RFID card, passcode and OTP access across Navi Mumbai."),
   ("How long does installation take?", "A smart lock or single room usually takes a day. A full-home system depends on size and whether it is wired or wireless; we share a timeline with the quote."),
   ("Can I control my home when I am away?", "Yes. The Neonest app lets you control devices, check the video door phone and receive security alerts from anywhere with internet."),
  ],
 ),
 dict(
  slug="home-automation-thane",
  title="Home Automation in Thane | Smart Homes by Neonest",
  desc="Smart lighting, locks, touch panels and curtains for Thane homes on Ghodbunder Road, Hiranandani Estate and Majiwada. Call +91 94224 81711.",
  h1="Home Automation in Thane", crumb="Home Automation in Thane",
  lead="Neonest brings smart lighting, digital locks, touch panels, curtain automation and security to homes across Thane, from Ghodbunder Road to Majiwada.",
  wa="home automation in thane",
  img=("/closing-future-living.webp", "/closing-future-living-768.webp", 1344, 768, "Large living room at dusk with automated lighting"),
  cities=["Thane"],
  body=f'''<h2>Automation for Thane's premium residences</h2>
<p>Thane's larger apartment formats and township projects are well suited to whole-home automation: multi-room scenes, motorised curtains for big windows, multi-zone audio and centralised control from a wall-mounted touch panel. Neonest has delivered projects in premium developments, and we understand the wiring layouts builders use.</p>
<p>If you just want a few upgrades — a smart lock, a video door phone and voice-controlled lights — we can start there and expand whenever you are ready.</p>
<h2>Ideas for larger Thane homes</h2>
<div class="grid">
<div class="card"><h3>One-tap scenes for the whole flat</h3><p>A Good Night scene that switches off every room, or a Movie Night scene that dims the living room and closes the curtains.</p></div>
<div class="card"><h3>Curtains on a schedule</h3><p>Motorised tracks for wide living-room windows that open at sunrise and close in the evening for privacy.</p></div>
<div class="card"><h3>A wall panel as the control point</h3><p>A <a href="/smart-switches-touch-panels/">touch panel</a> near the living room for lights, fans, ACs, curtains and music, so guests and elders do not need the app.</p></div>
<div class="card"><h3>A smarter main door</h3><p>A <a href="/smart-door-locks-mumbai/">face or fingerprint lock</a> with a video door phone, so you can see and let in visitors from anywhere.</p></div>
</div>
<p>Already living in the flat? <a href="/retrofit-home-automation/">Retrofit automation</a> adds all of this without rewiring. Have your drawings? <a href="/smart-home-design/">Upload them to the AI designer</a>.</p>
<h2>How we work in Thane</h2>
<p>It starts with a free consultation and a site visit to check the wiring. You then get a device-by-device quote, and our technicians install, set up scenes and connect your voice assistant. Read {HOW_LINK}.</p>''',
  areas_h="Areas we serve in Thane",
  areas=["Ghodbunder Road","Hiranandani Estate","Kolshet","Majiwada","Manpada","Kasarvadavali","Balkum","Pokhran Road","Vartak Nagar","Kapurbawdi"],
  zones=[
   ("Ghodbunder Road &amp; Kasarvadavali", "High-rise township apartments with wide living rooms and large windows: a natural fit for curtain motors, scenes and a wall panel."),
   ("Hiranandani Estate, Kolshet, Balkum &amp; Manpada", "Larger flats where multi-room control matters. A scene controller in each bedroom and a touch panel in the living room keep it simple to use."),
   ("Majiwada, Kapurbawdi, Pokhran Road &amp; Vartak Nagar", "New towers alongside established societies. We plan wired automation at possession and retrofit homes that are already lived in."),
  ],
  faqs=[
   ("Do you work in township projects like Hiranandani Estate?", "Yes. We have delivered projects in premium developments and regularly work with township wiring layouts in Thane."),
   ("Can I automate my existing AC and TV?", "Yes. An IR blaster controls existing ACs, TVs and music systems from the app or by voice, with no need to replace appliances."),
   ("What is the difference between Basic, Elite and Premium packages?", "They differ in how many rooms and device types are covered. Basic covers essentials; Elite and Premium add more rooms, panels, curtains, security and audio. We recommend a package after the site visit."),
   ("Is the system secure?", "Neonest uses encrypted communication and local Zigbee control, and door locks keep an access log. Your data and your home stay protected."),
  ],
 ),
 dict(
  slug="smart-door-locks-mumbai",
  title="Smart Door Locks in Mumbai: Face & Fingerprint | Neonest",
  desc="Face, fingerprint, RFID, passcode and OTP smart locks supplied and installed in Mumbai, Navi Mumbai and Thane. Book a free site visit.",
  h1="Smart Door Locks in Mumbai", crumb="Smart Door Locks in Mumbai",
  lead="Keyless digital door locks with 3D face recognition, fingerprint, RFID card, passcode, one-time passwords and app access — supplied and installed by Neonest.",
  wa="smart door locks in mumbai",
  img=("/locks-hero-product.webp", None, 1344, 768, "Neonest smart door lock with fingerprint reader and keypad on a main door"),
  cities=["Mumbai","Navi Mumbai","Thane"],
  body=f'''<h2>No keys. No worries.</h2>
<p>A smart lock is the easiest first step into home automation. Family members unlock with face or fingerprint, domestic staff get their own card or passcode, and guests receive a one-time password that expires after use. Every entry is logged in the app, and you get an alert when the door opens.</p>
<h2>Our lock range</h2>
{grid([
 card("K300", "3D face recognition, fingerprint and RFID, plus passcode, OTP, app and manual keys. Camera, indoor screen and two-way talk.", "/products/locks/k300.webp", "K300 face recognition smart door lock", 640, 640),
 card("K703", "Ultra-thin design with 3D face recognition, fingerprint, RFID, passcode and OTP.", "/products/locks/k703.webp", "K703 ultra-thin smart door lock", 640, 640),
 card("K390 &amp; K608", "Fingerprint, RFID card, passcode and OTP access for main doors. The K390 has a slim body.", "/products/locks/k390.webp", "K390 slim fingerprint smart door lock", 640, 640),
 card("S200", "Fingerprint, RFID, passcode and OTP in a compact knob-lever body.", "/products/locks/s200.webp", "S200 compact smart door lock", 640, 640),
 card("L40", "Fingerprint with manual and USB emergency keys.", "/products/locks/L40.webp", "L40 fingerprint door lock", 640, 640),
 card("S3 Pro &amp; S5 AI video locks", "3D face, palm and fingerprint unlocking with a camera and an indoor screen. The S3 Pro doubles as a video doorbell; the S5 AI comes in five finishes.", "/plan-your-smart-home/img/lock-s3-pro.webp", "S3 Pro video smart door lock", 134, 320),
 card("S7 Villa", "For villa doors: a 3 ft handle with a 9-latch mortise, 3D face, palm, camera and video doorbell.", "/plan-your-smart-home/img/lock-s7-villa.webp", "S7 Villa smart lock with long handle", 114, 320),
 card("G1 for glass doors", "Fingerprint, PIN, app and a wireless remote, made for glass doors.", "/plan-your-smart-home/img/lock-g1.webp", "G1 smart lock for glass doors", 320, 298),
 card("H1 for bedroom doors", "An internal door lock for bedrooms and studies with fingerprint, PIN, card and app access.", "/plan-your-smart-home/img/lock-h1.webp", "H1 internal door smart lock", 320, 254),
])}
<p>Locks connect with the Neonest app and the rest of your smart home, so unlocking the door can switch on the entrance lights automatically.</p>
<h2>Will it fit your door?</h2>
<p>Most wooden and many metal main doors are compatible. The right model depends on a few things we check at the free site visit:</p>
<ul class="ticks">
<li><strong>Door type.</strong> Wooden or metal main door, a glass door (that needs the G1), a bedroom door (H1) or a villa door (S7 Villa).</li>
<li><strong>Thickness and cut-out.</strong> The door's thickness and the cut-out left by the lock you have now.</li>
<li><strong>How you want to unlock.</strong> Face, fingerprint, card, passcode, or a video lock with a screen inside the house.</li>
<li><strong>Who needs access.</strong> Family, staff with their own cards or codes, and guests on one-time passwords.</li>
</ul>
<p>To get a head start, WhatsApp us a photo of the door edge and the lock you have now, and we will suggest suitable models before the visit.</p>
<h2>Video doorbell and door phone</h2>
<p>Pair the lock with a video doorbell (1080p camera with night vision, two-way talk and alerts on your phone) or a 7" video door phone with an indoor screen and door camera.</p>
<h2>Supply and installation</h2>
<p>We supply the lock, install it, set up users in the app and show your family how to use it. A lock usually takes a day. Read {HOW_LINK}, or add the lock to a wider plan with the <a href="/plan-your-smart-home/">room-by-room planner</a>.</p>''',
  areas_h="Areas we serve",
  areas=[("Mumbai","/smart-home-automation-mumbai/"),("Navi Mumbai","/home-automation-navi-mumbai/"),("Thane","/home-automation-thane/")],
  zones=[],
  faqs=[
   ("Will a smart lock fit my existing door?", "Most wooden and many metal main doors are compatible. We check the door thickness and cut-out during the site visit and recommend the right model."),
   ("What happens if the battery runs out?", "You get low-battery warnings well in advance, and every model has an emergency option such as manual keys or USB power."),
   ("Can I give temporary access to guests or staff?", "Yes. Create one-time passwords for guests and individual cards or codes for staff, and see every entry in the app."),
   ("Do you install locks outside Mumbai city?", "Yes, we install across Mumbai, Navi Mumbai and Thane."),
  ],
 ),
 dict(
  slug="smart-switches-touch-panels",
  title="Smart Touch Switches & Touch Panels Mumbai | Neonest",
  desc='Glass touch switches and 3.5", 4" and 6" smart panels for lights, fans, AC, curtains and scenes. Alexa options. Neonest, Mumbai.',
  h1="Smart Touch Switches &amp; Touch Panels", crumb="Smart Touch Switches &amp; Touch Panels", name="Smart Touch Switches & Touch Panels",
  lead="Replace ordinary switchboards with glass touch switches and wall-mounted smart panels that control lights, fans, ACs, curtains and scenes from one place.",
  wa="smart touch switches & touch panels",
  img=("/switches-product.webp", None, 1344, 768, "Neonest glass smart touch switches on a living room wall"),
  cities=["Mumbai","Navi Mumbai","Thane"],
  body=f'''<h2>Touch switches</h2>
<p>Neonest glass touch switches have a 2.5D curved bezel and fit standard modular boxes. Options include the <strong>10S Stellar Smart Switch</strong>, a <strong>4-switch + socket + USB (4M)</strong> plate and an <strong>8-switch + socket + USB (6M/8M)</strong> plate. Each switch works by touch, app, schedule and voice.</p>
<h2>A plate for every switchboard</h2>
<p>Plates are made up to match what each board controls: light switches, fan regulators, curtain controls and sockets, in sizes for 4M, 6M and 8M boxes. For every room you can choose how far to go:</p>
<ul class="ticks">
<li><strong>Smart.</strong> Glass touch plates with app, schedule and voice control, on Zigbee or Wi-Fi.</li>
<li><strong>Touch look.</strong> The same glass touch plates without app control, for rooms where you only want the finish.</li>
<li><strong>Normal.</strong> Keep regular switches in rooms you do not want to change.</li>
</ul>
<p>Have your electrical layout? <a href="/smart-home-design/">Upload it to the AI designer</a> and it suggests a plate for every board. In a finished home you can also keep your existing switches and use a <a href="/retrofit-home-automation/">retrofit controller</a> behind the board.</p>
<h2>Smart touch panels</h2>
{grid([
 card('6" Touch Panel', "Control every device in the home with built-in Alexa and a Zigbee + BLE gateway.", "/products/devices/touch-panel-6.webp", "6 inch smart home touch panel", 500, 500),
 card('4" Touch Panel', "Knob and Bluetooth control, connects to external speakers, with Zigbee + BLE gateway.", "/products/devices/touch-panel-4.webp", "4 inch smart home touch panel with knob", 560, 407),
 card('3.5" Touch Panel', "Three physical buttons for relays, scenes and shortcuts, with built-in IR and BLE gateway.", "/products/devices/touch-panel-3-5.webp", "3.5 inch smart home touch panel with three buttons", 640, 640),
 card("Touch Screen Remote", 'A handheld 2.5" screen to control the room from the sofa or bed.', "/products/devices/touch-screen-remote.webp", "Handheld touch screen remote", 640, 640),
 card("Wireless Scene Controller", "4 buttons, 12 scenes, with LED indicator — stick it anywhere, no wiring.", "/products/devices/wireless-scene-controller.webp", "Wireless four-button scene controller", 500, 500),
 card("Smart Gateway", "Zigbee, Matter, Thread, IFTTT and Bluetooth in one plug-in hub.", "/products/devices/smart-gateway.webp", "Smart home gateway hub", 640, 640),
])}
<p>Larger 7" and 10" wall touch screens with Alexa and video door phone support are also available. You can add any of these to a plan in the <a href="/plan-your-smart-home/">room-by-room planner</a>.</p>
<h2>Supply and installation</h2>
<p>We check the wiring and box sizes at a free site visit, quote plate by plate, then install and set up the app, scenes and voice control. Read {HOW_LINK}.</p>''',
  areas_h="Areas we serve",
  areas=[("Mumbai","/smart-home-automation-mumbai/"),("Navi Mumbai","/home-automation-navi-mumbai/"),("Thane","/home-automation-thane/")],
  zones=[],
  faqs=[
   ("Do smart switches need a neutral wire?", "Requirements vary by model. We check your wiring during the site visit and recommend switches that suit it."),
   ("Will the switches still work if the internet is down?", "Yes. Touch control works locally at the switch, and Zigbee scenes run through the local gateway."),
   ("Can I control ceiling fans and ACs?", "Yes. Fans are controlled through the switches, and ACs through an IR blaster or panel with built-in IR."),
   ("Do the switches fit my existing boards?", "Our plates are made for standard Indian modular boxes (4M, 6M and 8M), so most boards can be replaced directly."),
  ],
 ),
 dict(
  slug="retrofit-home-automation",
  title="Retrofit Home Automation, No Rewiring | Neonest",
  desc="Make existing switches, lights, ACs and curtains smart without breaking walls. Retrofit controllers for Mumbai, Navi Mumbai and Thane homes.",
  h1="Retrofit Home Automation — No Rewiring, No Broken Walls", crumb="Retrofit Home Automation",
  lead="Already living in a finished home? Neonest retrofit controllers and wireless devices make your existing switches, lights, ACs and curtains smart without civil work.",
  wa="retrofit home automation",
  img=("/protocols-phone-app.webp", None, 1184, 864, "Phone running the Neonest app to control lights in a finished home"),
  cities=["Mumbai","Navi Mumbai","Thane"],
  body=f'''<h2>How retrofit automation works</h2>
<p>A compact multi-channel <strong>retro-fit controller</strong> is installed behind your existing switchboard. Your current switches keep working exactly as before, and the same lights and fans can now be controlled by app, schedule and voice. Add a <strong>smart gateway</strong>, an <strong>IR blaster</strong> for ACs and TVs, <strong>curtain motors</strong> on existing tracks, and wireless <strong>scene controllers</strong> that stick to any wall.</p>
<p>There is no chasing of walls, no repainting and minimal disturbance. Most rooms are done within a day.</p>
<h2>Retrofit or new wiring: which suits your home?</h2>
<div class="grid">
<div class="card"><h3>Finished home you live in</h3><p>Choose retrofit. The controller hides behind the board, your switches and wall finish stay as they are, and you can do one room at a time.</p></div>
<div class="card"><h3>Renovation or new possession</h3><p>If boards are being opened anyway, this is the time for <a href="/smart-switches-touch-panels/">glass touch plates and wall panels</a>, planned with your electrician or interior designer.</p></div>
<div class="card"><h3>Not sure which applies?</h3><p>Tell us the stage your home is at on a call or WhatsApp. We confirm the right approach after checking the wiring at a free site visit.</p></div>
</div>
<h2>Good first upgrades</h2>
<ul class="ticks">
<li><a href="/smart-door-locks-mumbai/">Smart lock</a> and video door phone at the main door</li>
<li>Bedroom lights, fan and AC on voice and schedules</li>
<li>Living room scenes for movies and guests</li>
<li>Motorised curtains for large windows</li>
</ul>
<p>Want to see what your home would need? In the <a href="/smart-home-design/">AI designer</a>, choose "Finished home: keep my switches" and it plans retro-fit modules for each room. Or build a list in the <a href="/plan-your-smart-home/">room-by-room planner</a>.</p>
<h2>What happens next</h2>
<p>We visit, check the wiring and the space behind your boards, and give you a device-by-device quote. Installation can be done one room at a time. Read {HOW_LINK}.</p>''',
  areas_h="Areas we serve",
  areas=[("Mumbai","/smart-home-automation-mumbai/"),("Navi Mumbai","/home-automation-navi-mumbai/"),("Thane","/home-automation-thane/")],
  zones=[],
  faqs=[
   ("Do I need to change my switchboards?", "No. Retrofit controllers work behind your existing switches. You can upgrade to glass touch switches later if you like."),
   ("Is retrofit automation as reliable as wired?", "Yes, for most homes. It uses the Zigbee mesh network, which gets stronger as more devices are added."),
   ("Can I start with one room?", "Yes. Many clients start with one bedroom or the main door and add rooms over time."),
   ("Is it suitable for rented homes?", "Often yes, because nothing is built into the walls; devices can be removed when you move."),
  ],
 ),
]

def render(p):
    url = f"{SITE}/{p['slug']}/"
    name = p.get('name') or html.unescape(p['h1'])
    wa = f"https://wa.me/{PHONE_TEL[1:]}?text=" + urllib.parse.quote(f"Hi Neonest, I'm interested in {p['wa']}.", safe=",").replace("'", "&#x27;")
    img, img_sm, iw, ih, ialt = p['img']
    srcset = f' srcset="{img_sm} 768w, {img} {iw}w" sizes="(max-width: 1040px) 100vw, 1000px"' if img_sm else ''
    preload = (f'<link rel="preload" as="image" href="{img}" imagesrcset="{img_sm} 768w, {img} {iw}w" imagesizes="(max-width: 1040px) 100vw, 1000px" fetchpriority="high">'
               if img_sm else f'<link rel="preload" as="image" href="{img}" fetchpriority="high">')
    service = {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "name": name,
               "serviceType": "Home automation", "url": url, "description": p['desc'],
               "provider": {"@id": SITE + "/#business"},
               "areaServed": [{"@type": "City", "name": c} for c in p['cities']]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faqs']]}
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": html.unescape(p['crumb']), "item": url}]}
    ld = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'
    areas = ''.join(f'<li><a href="{a[1]}">{a[0]}</a></li>' if isinstance(a, tuple) else f'<li>{a}</li>' for a in p['areas'])
    zones = ('\n' + grid([card(t, d) for t, d in p['zones']])) if p['zones'] else ''
    faqs = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p['faqs'])
    related = ''.join(f'<li><a href="/{s}/">{l}</a></li>' for s, l in NAV if s != p['slug']) + '<li><a href="/">Neonest home</a></li>'
    t, d = e(p['title']), e(p['desc'])
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0D0D0F">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website"><meta property="og:site_name" content="Neonest"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/og-image.jpg">
{preload}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preload" as="style" href="{FONT}"><link rel="stylesheet" href="{FONT}" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="{FONT}"></noscript>
<link rel="stylesheet" href="/service.css">
{ld(service)}
{ld(faq)}
{ld(crumb)}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}');
document.addEventListener('click',function(e){{var a=e.target.closest('a');if(!a)return;if(a.href.indexOf('wa.me')>-1)gtag('event','whatsapp_click');else if(a.href.indexOf('tel:')===0)gtag('event','phone_click');}});</script>
</head>
<body>
<header><div class="wrap"><a class="brand" href="/">{LOGO}NEONEST</a><a class="btn" href="tel:{PHONE_TEL}">Call<span class="hide-sm"> {PHONE_TXT}</span></a></div></header>
<main class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> › {p['crumb']}</nav>
<section class="hero">
<div class="eyebrow">Neonest Smart Homes</div>
<h1>{p['h1']}</h1>
<p class="lead">{p['lead']}</p>
<div class="ctas"><a class="btn" href="/plan-your-smart-home/">Plan your smart home</a><a class="btn ghost" href="{wa}" target="_blank" rel="noopener">WhatsApp us</a><a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE_TXT}</a></div>
<img src="{img}"{srcset} alt="{e(ialt)}" width="{iw}" height="{ih}" fetchpriority="high">
</section>
{p['body']}
<h2>{p['areas_h']}</h2>
<ul class="areas">{areas}</ul>{zones}
<h2>Frequently asked questions</h2>
{faqs}
<section class="cta">
<h2 style="margin-top:0">Book a free smart home consultation</h2>
<p>Tell us about your home and we will suggest the right package — no obligation. Or <a href="/plan-your-smart-home/">plan it yourself room by room</a>.</p>
<div class="ctas" style="justify-content:center"><a class="btn" href="{wa}" target="_blank" rel="noopener">WhatsApp us</a><a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE_TXT}</a><!--email_off--><a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a><!--/email_off--></div>
</section>
<h2>More from Neonest</h2>
<ul class="related">{related}</ul>
</main>
<footer><div class="wrap">
<p><strong style="color:#fff">Neonest</strong> — smart home automation in Mumbai, Navi Mumbai &amp; Thane. Powered by <a href="https://www.technometics.com/" target="_blank" rel="noopener">Technometics</a>.</p>
<p>Phone: <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a> · Email: <!--email_off--><a href="mailto:{EMAIL}">{EMAIL}</a><!--/email_off--> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="https://share.google/8v79E6M1SfSW3bdJq" target="_blank" rel="noopener">Neonest on Google</a></p>
</div></footer>
<div class="float"><a href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp Neonest" style="background:#25D366">{WA_ICON}</a></div>
</body></html>
'''

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
    for p in PAGES:
        assert len(html.unescape(p['title'])) <= 60, (p['slug'], len(p['title']))
        assert len(p['desc']) <= 155, (p['slug'], len(p['desc']))
        out = os.path.join(root, p['slug'], "index.html")
        with open(out, "w", encoding="utf8", newline="") as f:
            f.write(render(p))
        print(f"{p['slug']}: title {len(html.unescape(p['title']))}, description {len(p['desc'])}")

// Plain, crawlable homepage content: service areas, where to start, and common questions.
// Facts here mirror the service pages; keep them in step when those change.

const areas = [
  {
    title: 'Smart home automation in Mumbai',
    href: '/smart-home-automation-mumbai/',
    text: 'Compact gateways, touch switches that fit standard modular boxes and retrofit controllers suited to finished Mumbai apartments, from the island city to the suburbs.',
  },
  {
    title: 'Home automation in Navi Mumbai',
    href: '/home-automation-navi-mumbai/',
    text: 'Automation planned into the fit-out at possession in newer towers, and wireless retrofits for established homes in Vashi, Nerul and Belapur.',
  },
  {
    title: 'Home automation in Thane',
    href: '/home-automation-thane/',
    text: 'Multi-room scenes, motorised curtains and wall-panel control for larger apartments and township homes along Ghodbunder Road and beyond.',
  },
];

const starts = [
  {
    title: 'Smart door locks',
    href: '/smart-door-locks-mumbai/',
    text: 'Face, fingerprint, RFID card, passcode and one-time passwords for guests and staff, with every entry logged in the app.',
  },
  {
    title: 'Touch switches & panels',
    href: '/smart-switches-touch-panels/',
    text: 'Glass touch switches and 3.5", 4" and 6" wall panels that control lights, fans, ACs, curtains and scenes from one place.',
  },
  {
    title: 'Retrofit, no rewiring',
    href: '/retrofit-home-automation/',
    text: 'Controllers that sit behind your existing switchboards, so a finished home becomes smart without breaking walls.',
  },
  {
    title: 'Plan it room by room',
    href: '/plan-your-smart-home/',
    text: 'Pick your home size, tap each room and choose products. Send the plan and we book a free site visit.',
  },
  {
    title: 'AI designer for your drawings',
    href: '/smart-home-design/',
    text: 'Upload a floor plan or electrical layout and get a first room-by-room design with the switch plates for every board.',
  },
];

const guides = [
  {
    title: 'What decides the cost',
    href: '/smart-home-automation-cost-mumbai/',
    text: 'Why there is no per-flat price, the six things that move a quote up or down, and how to get an exact figure.',
  },
  {
    title: 'Wired vs wireless automation',
    href: '/wired-vs-wireless-home-automation/',
    text: 'How the two differ, how reliable wireless is, and which one fits a new, renovated or finished home.',
  },
  {
    title: 'Smart door lock buying guide',
    href: '/smart-door-lock-buying-guide/',
    text: 'Door type, ways to unlock, video locks and battery backup, with the model that fits each door.',
  },
  {
    title: 'Alexa, Google Home & Apple Home',
    href: '/smart-home-voice-control-guide/',
    text: 'What you can control by voice, which assistant to pick and what keeps working without the internet.',
  },
  {
    title: 'For interior designers & builders',
    href: '/for-interior-designers-builders/',
    text: 'When to bring us in, which drawings we need and what we plan with you for a client home.',
  },
];

export const faqs = [
  {
    q: 'What does Neonest do?',
    a: 'Neonest designs, supplies and installs smart home automation for apartments and villas in Mumbai, Navi Mumbai and Thane: lighting and scenes, digital door locks, touch switches and wall panels, curtain motors, AC and TV control, video door phones and security, all controlled by app or voice.',
  },
  {
    q: 'Can I automate my home without rewiring?',
    a: 'Yes, in most finished homes. Retrofit controllers are installed behind your existing switchboards and work with the current wiring, so there is no chasing of walls or repainting. Most rooms are done within a day.',
  },
  {
    q: 'Does it work with Alexa, Google Home and Apple Home?',
    a: 'Yes. Neonest works with Amazon Alexa, Google Home, Apple Home, Siri and SmartThings, and supports Matter, Zigbee, Thread, Wi-Fi and Bluetooth.',
  },
  {
    q: 'How much does smart home automation cost?',
    a: 'It depends on the number of rooms and devices. A single room or a smart lock costs far less than a full-home system. We offer Basic, Elite and Premium packages and give a device-by-device quote after a free site visit.',
  },
  {
    q: 'How long does installation take?',
    a: 'A smart lock or a single room usually takes a day. A full home depends on its size and on whether the system is wired or wireless; we share a timeline along with the quote.',
  },
  {
    q: 'Which areas do you cover?',
    a: 'Mumbai city and suburbs, Navi Mumbai and Thane. Call or WhatsApp +91 94224 81711 with your location to book a visit.',
  },
];

export default function HomeGuide() {
  return (
    <section id="areas" className="section-padding bg-[#0D0D0F] overflow-hidden">
      <div className="container-main">
        <span className="label-style text-[#00E6C8] mb-4 block">WHERE WE WORK</span>
        <h2 className="text-[clamp(30px,3.5vw,48px)] font-semibold leading-[1.08] tracking-[-0.02em] text-white mb-6 max-w-[820px]">
          Smart home automation across Mumbai, Navi Mumbai &amp; Thane
        </h2>
        <p className="text-lg text-white/75 leading-relaxed max-w-[820px] mb-10">
          Neonest handles the whole job: design, supply, installation, app setup and after-sales support. Every project
          starts with a free consultation and a site visit, followed by a device-by-device quote, so you know exactly
          what you are paying for. Start with one room or a smart lock and expand whenever you are ready.
        </p>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-5 mb-20">
          {areas.map((a) => (
            <a
              key={a.href}
              href={a.href}
              className="block rounded-2xl border border-white/10 bg-[#141417] p-6 hover:border-[#00E6C8]/40 transition-colors duration-300"
            >
              <h3 className="text-xl font-semibold text-white mb-3">{a.title}</h3>
              <p className="text-base text-white/70 leading-relaxed mb-4">{a.text}</p>
              <span className="text-base font-semibold text-[#00E6C8]">See the details →</span>
            </a>
          ))}
        </div>

        <h2 className="text-[clamp(28px,3vw,42px)] font-semibold leading-[1.1] tracking-[-0.02em] text-white mb-8">
          Choose where to start
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5 mb-20">
          {starts.map((s) => (
            <a
              key={s.href}
              href={s.href}
              className="block rounded-2xl border border-white/10 bg-[#141417] p-6 hover:border-[#00E6C8]/40 transition-colors duration-300"
            >
              <h3 className="text-lg font-semibold text-white mb-2">{s.title}</h3>
              <p className="text-base text-white/70 leading-relaxed">{s.text}</p>
            </a>
          ))}
        </div>

        <h2 className="text-[clamp(28px,3vw,42px)] font-semibold leading-[1.1] tracking-[-0.02em] text-white mb-8">
          Guides before you decide
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5 mb-20">
          {guides.map((g) => (
            <a
              key={g.href}
              href={g.href}
              className="block rounded-2xl border border-white/10 bg-[#141417] p-6 hover:border-[#00E6C8]/40 transition-colors duration-300"
            >
              <h3 className="text-lg font-semibold text-white mb-2">{g.title}</h3>
              <p className="text-base text-white/70 leading-relaxed">{g.text}</p>
            </a>
          ))}
        </div>

        <h2 className="text-[clamp(28px,3vw,42px)] font-semibold leading-[1.1] tracking-[-0.02em] text-white mb-8">
          Frequently asked questions
        </h2>
        <div className="max-w-[900px] space-y-3">
          {faqs.map((f) => (
            <details key={f.q} className="rounded-2xl border border-white/10 bg-[#141417] px-6 py-5">
              <summary className="cursor-pointer text-lg font-semibold text-white">{f.q}</summary>
              <p className="text-base text-white/75 leading-relaxed mt-3">{f.a}</p>
            </details>
          ))}
        </div>
      </div>
    </section>
  );
}

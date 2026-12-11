import { useEffect, useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

const devices = [
  {
    name: 'Touch Screen Remote',
    image: '/products/devices/touch-screen-remote.webp',
    desc: '2.5" Touch Screen + Physical Button portable remote to control all smart home devices. Comes with charging dock.',
  },
  {
    name: '4" Touch Panel',
    image: '/products/devices/touch-panel-4.webp',
    desc: 'Control all smart home devices with built-in Alexa and Zigbee+BLE gateway. Compact and powerful.',
  },
  {
    name: '6" Touch Panel',
    image: '/products/devices/touch-panel-6.webp',
    desc: 'Control with knob and Bluetooth, connect to external speakers, Zigbee+BLE gateway integration.',
  },
  {
    name: '3.5" Touch Panel',
    image: '/products/devices/touch-panel-3-5.webp',
    desc: '3 physical buttons (Relay/Scene/Shortcuts), built-in IR and BLE gateway for versatile control.',
  },
  {
    name: 'IR Blaster',
    image: '/products/devices/ir-blaster.webp',
    desc: 'Control all IR appliances in a room — TV, AC, Music System — with one compact device.',
  },
  {
    name: 'Wireless Scene Controller',
    image: '/products/devices/wireless-scene-controller.webp',
    desc: '4 button / 12 scene wireless Zigbee controller with LED indicator for instant scene switching.',
  },
  {
    name: 'Curtain Motor',
    image: '/products/devices/curtain-motor.webp',
    desc: 'Silent, powerful motor that controls all types of curtains with precise positioning.',
  },
  {
    name: 'Smart Gateway',
    image: '/products/devices/smart-gateway.webp',
    desc: 'Zigbee, IFTTT, Matter, Thread & Bluetooth BLE Direct Plug Gateway. The brain of your smart home.',
  },
  {
    name: 'Retro-Fit Controller',
    image: '/products/devices/retrofit-controller.webp',
    desc: 'Multi-channel retro-fit devices to upgrade existing switches without rewiring.',
  },
  {
    name: 'Smart Video Door Phone',
    image: '/products/devices/smart-video-door-phone.webp',
    desc: 'Smart Video Door Bell, Runs on Battery and Direct Power.',
  },
];

export default function TouchPanels() {
  const sectionRef = useRef<HTMLElement>(null);
  const headerRef = useRef<HTMLDivElement>(null);
  const heroImgRef = useRef<HTMLDivElement>(null);
  const gridRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const ctx = gsap.context(() => {
      if (headerRef.current) {
        gsap.from(headerRef.current.children, {
          y: 30,
          opacity: 0,
          stagger: 0.1,
          duration: 0.6,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: headerRef.current,
            start: 'top 85%',
            toggleActions: 'play none none none',
          },
        });
      }

      if (heroImgRef.current) {
        gsap.from(heroImgRef.current, {
          scale: 0.95,
          opacity: 0,
          duration: 1,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: heroImgRef.current,
            start: 'top 80%',
            toggleActions: 'play none none none',
          },
        });
      }

      if (gridRef.current) {
        const cards = gridRef.current.querySelectorAll('.device-card');
        cards.forEach((card, i) => {
          gsap.from(card, {
            x: i % 2 === 0 ? -30 : 30,
            opacity: 0,
            duration: 0.7,
            ease: 'power3.out',
            scrollTrigger: {
              trigger: card,
              start: 'top 90%',
              toggleActions: 'play none none none',
            },
          });
        });
      }
    }, sectionRef);

    return () => ctx.revert();
  }, []);

  return (
    <section ref={sectionRef} className="section-padding bg-[#16161A]">
      <div className="container-main">
        <div ref={headerRef} className="text-center mb-12">
          <span className="label-style text-[#00E6C8] mb-4 block">TOUCH PANELS & DEVICES</span>
          <h2 className="text-[clamp(32px,3.5vw,52px)] font-semibold leading-[1.05] tracking-[-0.02em] text-white mb-4">
            Your Home, Your Control
          </h2>
          <p className="text-base text-white/65 max-w-[560px] mx-auto">
            NeoNest Smart Touch Panels put automation at your fingertips.
          </p>
        </div>

       <div className="rounded-[20px] overflow-hidden mb-10 shadow-card bg-[#0B0B0E] flex items-center justify-center p-3 md:p-6">

  <img
    src="/products/panels/panels-flatlay.webp"
    srcSet="/products/panels/panels-flatlay-800.webp 800w, /products/panels/panels-flatlay.webp 1600w"
    sizes="(max-width: 1100px) 92vw, 1100px"
    alt="Neonest smart touch panels in 3.5 inch, 4 inch and 6 inch sizes"
    width={1600}
    height={846}
    loading="lazy"
    decoding="async"
    className="w-full max-w-[1100px] h-auto object-contain"
  />

</div>
        <div ref={gridRef} className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {devices.map((device) => (
            <div
              key={device.name}
              className="device-card flex gap-4 bg-[#0D0D0F] rounded-2xl p-5 border border-white/[0.08] hover:border-[rgba(0,230,200,0.2)] transition-all duration-300"
            >
              <div className="w-[80px] h-[80px] shrink-0 rounded-xl overflow-hidden bg-[#1E1E24] border border-white/[0.06] flex items-center justify-center p-2">

  <img
    src={device.image}
    alt={device.name}
    width={80}
    height={80}
    loading="lazy"
    decoding="async"
    className="w-full h-full object-contain"
  />

</div>
              <div className="flex-1">
                <h3 className="text-base font-semibold text-white mb-1.5">{device.name}</h3>
                <p className="text-sm text-white/50 leading-relaxed">{device.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

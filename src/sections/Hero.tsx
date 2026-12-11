import { useEffect, useRef, useState } from 'react';
import gsap from 'gsap';
import { Play, ChevronDown } from 'lucide-react';


export default function Hero() {
  const [scene, setScene] = useState('Evening')
const [brightness, setBrightness] = useState(65)
const sceneColors = {
  Morning: 'rgba(255,210,140,0.35)',
  Evening: 'rgba(0,230,200,0.18)',
  Night: 'rgba(0,60,120,0.30)',
}
  const sectionRef = useRef<HTMLElement>(null);
  const labelRef = useRef<HTMLParagraphElement>(null);
  const headlineRef = useRef<HTMLHeadingElement>(null);
  const subRef = useRef<HTMLParagraphElement>(null);
  const ctaRef = useRef<HTMLDivElement>(null);
  const cardRef = useRef<HTMLDivElement>(null);
  const bgRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const ctx = gsap.context(() => {
      const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });

      // Hero text and image are the LCP elements: they render immediately (no fade-in).
      if (cardRef.current) {
        tl.from(cardRef.current, { y: 30, opacity: 0, duration: 0.8 }, 0.4);
      }
    }, sectionRef);

    return () => ctx.revert();
  }, []);

  return (
    <section
      ref={sectionRef}
      id="home"
      className="relative min-h-[115vh] md:min-h-screen flex items-center justify-center overflow-hidden"
    >
      {/* Background Image */}
      <div ref={bgRef} className="absolute inset-0 z-0">
        <img
          src="/hero-living-room.webp"
          srcSet="/hero-living-room-768.webp 768w, /hero-living-room.webp 1344w"
          sizes="100vw"
          width={1344}
          height={768}
          alt="Living room with Neonest smart lighting, motorised curtains and touch panel control"
          fetchPriority="high"
          decoding="async"
          className="w-full h-full object-cover transition-all duration-700"
          style={{ filter: `brightness(${0.7 + brightness / 100})` }}
        />
      </div>

      {/* Dark Overlays */}

<div
  className="absolute inset-0 z-[1] pointer-events-none"
  style={{
    background:
      'linear-gradient(to bottom, rgba(0,0,0,0.48), rgba(0,0,0,0.8))',
  }}
/>

<div
  className="absolute inset-0 z-[1] pointer-events-none transition-all duration-700"
  style={{
    background: `
      radial-gradient(
        ellipse 80% 60% at 50% 100%,
        ${sceneColors[scene as keyof typeof sceneColors]} 0%,
        transparent 70%
      )
    `,
    mixBlendMode: 'screen',
  }}
/>

<div
  className="absolute inset-0 z-[1] pointer-events-none"
  style={{
    background:
      'radial-gradient(circle at 80% 20%, rgba(0,168,232,0.08) 0%, transparent 50%)',
  }}
/>
      {/* Content */}
      <div className="relative z-10 container-main text-center flex flex-col items-center pt-20 md:pt-0 md:-translate-y-10">
        <p
          ref={labelRef}
          className="text-sm font-semibold uppercase tracking-[0.14em] text-[#00E6C8] mb-6"
        >
          Mumbai · Navi Mumbai · Thane
        </p>

        <h1 ref={headlineRef} className="mb-6">
          <span className="block text-[clamp(36px,10vw,88px)] md:text-[clamp(48px,6vw,88px)] font-bold leading-[0.95] tracking-[-0.03em] text-white text-glow">
            Your Home, Your Way
          </span>
          <span className="block mt-5 text-[clamp(19px,4.8vw,26px)] md:text-[clamp(22px,2.1vw,30px)] font-semibold leading-snug tracking-[-0.01em] text-white">
            Smart Home Automation in Mumbai, Navi Mumbai &amp; Thane
          </span>
        </h1>

        <p
          ref={subRef}
          className="text-lg md:text-xl text-white/90 max-w-[600px] mb-10 leading-relaxed"
        >
          Premium smart home automation for apartments and villas — lighting, smart locks, touch panels, curtains and security, designed and installed by Neonest.
        </p>

        <div ref={ctaRef} className="flex flex-col sm:flex-row items-center gap-4">
          <a
            href="/plan-your-smart-home/"
            className="gradient-bg text-[#0D0D0F] font-semibold text-sm px-8 py-3.5 rounded-full hover:brightness-110 hover:scale-[1.03] transition-all duration-300"
          >
            Plan Your Smart Home
          </a>
          <a
            href="#products"
            className="text-white border border-white/30 px-8 py-3.5 rounded-full hover:border-[#00E6C8] transition-all duration-300 text-sm font-medium hidden sm:inline-flex"
          >
            Explore Products
          </a>
          <a
  href="#demo-video"
  className="flex items-center gap-2 text-white border border-white/30 px-8 py-3.5 rounded-full hover:border-[#00E6C8] hover:bg-[rgba(0,230,200,0.08)] transition-all duration-300 text-sm font-medium"
>
  <Play size={16} fill="currentColor" />
  Watch Video
</a>
        </div>
      
{/* Mobile Smart Card */}
<div className="md:hidden mt-12">
  <div className="glass rounded-2xl p-5 w-[250px] border border-white/10 shadow-float">

    <div className="flex items-center justify-between mb-4">
      <span className="text-sm font-medium text-white">
        Living Room
      </span>

      <span className="text-xs text-[#00E6C8] font-mono">
        24°C
      </span>
    </div>

    <div className="flex gap-2 mb-4 justify-center">
      {['Morning', 'Evening', 'Night'].map((item) => (
        <button
          key={item}
          onClick={() => {
            setScene(item)

            if (item === 'Morning') setBrightness(100)
            if (item === 'Evening') setBrightness(65)
            if (item === 'Night') setBrightness(25)
          }}
          className={`cursor-pointer text-xs px-3 py-1.5 rounded-full transition-all duration-300 ${
            scene === item
              ? 'bg-[#00E6C8] text-black border border-[#00E6C8]'
              : 'bg-white/10 text-white/85 border border-white/15 hover:border-white/30'
          }`}
        >
          {item}
        </button>
      ))}
    </div>

    <div className="flex items-center gap-3">
      <span className="text-xs text-white/70">
        Brightness
      </span>

      <input
        type="range"
        min="0"
        max="100"
        value={brightness}
        onChange={(e) => setBrightness(Number(e.target.value))}
        aria-label="Living room brightness"
        className="flex-1 accent-[#00E6C8] h-6"
      />

      <span className="text-xs text-white/60 font-mono">
        {brightness}%
      </span>
    </div>

  </div>
</div>
      
  </div>          
{/* Desktop Floating Card */}
<div
  ref={cardRef}
  className="hidden md:block absolute bottom-16 right-24 lg:right-28 z-10"
>
  <div className="glass rounded-2xl relative z-[100] p-5 w-[280px] border border-white/10 shadow-float">

    <div className="flex items-center justify-between mb-4">
      <span className="text-sm font-medium text-white">
        Living Room
      </span>

      <span className="text-xs text-[#00E6C8] font-mono">
        24°C
      </span>
    </div>

    <div className="flex gap-2 mb-4">
      {['Morning', 'Evening', 'Night'].map((item) => (
        <button
          key={item}
          onClick={() => {
            setScene(item)

            if (item === 'Morning') setBrightness(100)
            if (item === 'Evening') setBrightness(65)
            if (item === 'Night') setBrightness(25)
          }}
          className={`cursor-pointer text-xs px-3 py-1.5 rounded-full transition-all duration-300 ${
            scene === item
              ? 'bg-[#00E6C8] text-black border border-[#00E6C8]'
              : 'bg-white/10 text-white/85 border border-white/15 hover:border-white/30'
          }`}
        >
          {item}
        </button>
      ))}
    </div>

    <div className="flex items-center gap-3">
      <span className="text-xs text-white/70">
        Brightness
      </span>

      <input
        type="range"
        min="0"
        max="100"
        value={brightness}
        onChange={(e) => setBrightness(Number(e.target.value))}
        aria-label="Living room brightness"
        className="flex-1 accent-[#00E6C8] h-6"
      />

      <span className="text-xs text-white/60 font-mono">
        {brightness}%
      </span>
    </div>

  </div>
</div>
      {/* Scroll Indicator */}
      <div className="absolute bottom-8 left-1/2 -translate-x-1/2 z-10 animate-float">
        <ChevronDown className="w-6 h-6 text-white/40" />
      </div>
    </section>
  );
}

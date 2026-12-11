type Logo = { file: string; name: string; w: number; h: number };

const clientLogos: Logo[] = [
  { file: 'swamiraj.webp', name: 'Swamiraj', w: 226, h: 128 },
  { file: 'dosti.webp', name: 'Dosti', w: 128, h: 128 },
  { file: 'hiranandani.webp', name: 'Hiranandani', w: 171, h: 128 },
  { file: 'mohan.webp', name: 'Mohan', w: 257, h: 128 },
  { file: 'tharwani.webp', name: 'Tharwani', w: 371, h: 128 },
  { file: 'runwal.webp', name: 'Runwal', w: 101, h: 128 },
  { file: 'mehta.webp', name: 'Mehta', w: 196, h: 101 },
  { file: 'lodha.webp', name: 'Lodha', w: 365, h: 128 },
];

const partnerLogos: Logo[] = [
  { file: 'auxo.webp', name: 'Auxo', w: 194, h: 73 },
  { file: 'helvar.webp', name: 'Helvar', w: 282, h: 128 },
  { file: 'sylvania.webp', name: 'Sylvania', w: 410, h: 123 },
];

export default function Partners() {
  return (
    <section className="bg-[#0D0D0F] py-20 overflow-hidden">
      <div className="container-main">
        {/* CLIENTS */}
        <div className="mb-16">
          <p className="text-center text-[#00E6C8] text-sm tracking-[0.25em] mb-10">
            PROJECTS ACROSS PREMIUM DEVELOPMENTS
          </p>

          {/* The marquee track is wider than the screen on purpose; this wrapper clips it so the page never scrolls sideways. */}
          <div className="logo-marquee relative overflow-hidden max-w-full rounded-[28px] border border-white/10 bg-white/[0.02]">
            <div className="flex animate-marquee gap-10 py-12 px-10 w-max">
              {[0, 1].map((copy) =>
                clientLogos.map((logo) => (
                  <div
                    key={`${copy}-${logo.file}`}
                    aria-hidden={copy === 1 ? true : undefined}
                    className="flex items-center justify-center min-w-[220px] h-[90px] rounded-2xl bg-white/[0.02] border border-white/[0.04]"
                  >
                    <img
                      src={`/logos/${logo.file}`}
                      alt={copy === 0 ? `${logo.name} logo` : ''}
                      width={logo.w}
                      height={logo.h}
                      loading="lazy"
                      decoding="async"
                      className="max-h-14 w-auto object-contain opacity-80 mix-blend-lighten"
                    />
                  </div>
                )),
              )}
            </div>
          </div>
        </div>

        {/* PARTNERS */}
        <div>
          <p className="text-center text-[#00E6C8] text-sm tracking-[0.25em] mb-10">
            AUTOMATION &amp; TECHNOLOGY PARTNERS
          </p>

          <div className="grid grid-cols-2 md:grid-cols-3 gap-6 max-w-4xl mx-auto">
            {partnerLogos.map((logo) => (
              <div
                key={logo.file}
                className="rounded-3xl border border-white/10 bg-white/[0.03] h-[140px] p-6 flex items-center justify-center hover:border-[#00E6C8]/30 transition-all duration-300 hover:-translate-y-1"
              >
                <img
                  src={`/logos/${logo.file}`}
                  alt={`${logo.name} logo`}
                  width={logo.w}
                  height={logo.h}
                  loading="lazy"
                  decoding="async"
                  className="max-h-16 w-auto object-contain opacity-80 hover:opacity-100 transition-all duration-300 mix-blend-lighten"
                />
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}

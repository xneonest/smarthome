import { useState } from 'react';
import { Play } from 'lucide-react';

const VIDEO_ID = 'WjcdnZgmDdg';

export default function Demovideo() {
  // The YouTube player (about 1 MB of script) loads only when the visitor presses play.
  const [playing, setPlaying] = useState(false);

  return (
    <section id="demo-video" className="bg-[#0D0D0F] py-24 overflow-hidden">
      <div className="container-main">
        {/* Heading */}
        <div className="text-center mb-14">
          <p className="text-[#00E6C8] text-sm tracking-[0.25em] mb-4">EXPERIENCE NEONEST</p>

          <h2 className="text-[clamp(34px,4vw,60px)] font-semibold leading-[1.05] tracking-[-0.03em] text-white">
            See Smart Living
            <br />
            In Action
          </h2>

          <p className="text-white/70 text-lg max-w-2xl mx-auto mt-6">
            Discover how Neonest transforms modern homes into intelligent living experiences through seamless automation.
          </p>
        </div>

        {/* Video Container */}
        <div className="relative rounded-[32px] overflow-hidden border border-white/10 bg-white/[0.03] shadow-2xl">
          <div className="aspect-video">
            {playing ? (
              <iframe
                className="w-full h-full"
                src={`https://www.youtube.com/embed/${VIDEO_ID}?autoplay=1&rel=0`}
                title="Neonest smart home demo video"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowFullScreen
              />
            ) : (
              <button
                type="button"
                onClick={() => setPlaying(true)}
                aria-label="Play the Neonest smart home demo video"
                className="group relative block w-full h-full"
              >
                <img
                  src={`https://i.ytimg.com/vi/${VIDEO_ID}/maxresdefault.jpg`}
                  srcSet={`https://i.ytimg.com/vi/${VIDEO_ID}/sddefault.jpg 640w, https://i.ytimg.com/vi/${VIDEO_ID}/maxresdefault.jpg 1280w`}
                  sizes="(max-width: 700px) 92vw, 1150px"
                  alt="Neonest smart home demo video preview"
                  width={1280}
                  height={720}
                  loading="lazy"
                  decoding="async"
                  className="w-full h-full object-cover"
                />
                <span className="absolute inset-0 flex items-center justify-center bg-black/35 group-hover:bg-black/20 transition-colors duration-300">
                  <span className="w-20 h-20 rounded-full gradient-bg flex items-center justify-center text-[#0D0D0F] shadow-float group-hover:scale-105 transition-transform duration-300">
                    <Play size={30} fill="currentColor" />
                  </span>
                </span>
              </button>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}

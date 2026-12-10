import {
  AbsoluteFill,
  Audio,
  Sequence,
  interpolate,
  random,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Person, type Look } from "./Characters";
import { discoursData } from "./discoursData";
import { CLAMP, GOLD, SANS, SERIF } from "./Story";

/**
 * Animated sermon: the speaker's own (cleaned) voice drives everything.
 * - "orator" parts show a speaker at a lectern whose mouth follows the audio level
 * - "scene" parts illustrate the chapters of Revelation the speaker talks about
 * - captions light up word by word from the transcription timings
 */

export type SceneId =
  | "lampes"
  | "trone"
  | "sceaux"
  | "trompettes"
  | "livre"
  | "guerre"
  | "sion"
  | "babylone"
  | "jerusalem";

export type Part = {
  kind: "orator" | "scene";
  scene?: SceneId;
  title?: string;
  subtitle?: string;
  from: number;
  to: number;
};

export type DiscoursData = {
  fps: number;
  durationInFrames: number;
  audio: string;
  music: string | null;
  parts: Part[];
  words: [string, number][];
  mouth: number[];
  cues: { label: string; at: number }[];
};

export type DiscoursProps = { data: DiscoursData; speaker: Look };

export const discoursDefaults: DiscoursProps = {
  data: discoursData,
  speaker: {
    skin: "#6b3e1f",
    hair: "#111",
    hairStyle: "short",
    shirt: "#1e3a5f",
    pants: "#111827",
  },
};

// --- shared helpers --------------------------------------------------------------

const Dust: React.FC<{ color?: string; n?: number; speed?: number }> = ({
  color = GOLD,
  n = 50,
  speed = 1,
}) => {
  const frame = useCurrentFrame();
  return (
    <>
      {new Array(n).fill(0).map((_, i) => {
        const x = random(`px${i}`) * 1080 + Math.sin(frame / 45 + i) * 25;
        const y =
          1920 -
          ((random(`py${i}`) * 2100 +
            frame * speed * (0.4 + random(`ps${i}`))) %
            2100);
        const r = 2 + random(`pr${i}`) * 5;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: r,
              height: r,
              borderRadius: "50%",
              background: color,
              opacity: 0.25 + 0.5 * Math.abs(Math.sin(frame / 30 + i)),
              boxShadow: `0 0 ${r * 3}px ${color}`,
            }}
          />
        );
      })}
    </>
  );
};

const Push: React.FC<{
  len: number;
  children: React.ReactNode;
  from?: number;
  to?: number;
}> = ({ len, children, from = 1, to = 1.08 }) => {
  const frame = useCurrentFrame();
  const s = interpolate(frame, [0, len], [from, to], CLAMP);
  return (
    <AbsoluteFill style={{ transform: `scale(${s})` }}>{children}</AbsoluteFill>
  );
};

const Sky: React.FC<{
  top: string;
  bottom: string;
  glow?: string;
  glowY?: number;
}> = ({ top, bottom, glow, glowY = 35 }) => (
  <AbsoluteFill
    style={{ background: `linear-gradient(180deg, ${top}, ${bottom})` }}
  >
    {glow ? (
      <AbsoluteFill
        style={{
          background: `radial-gradient(circle at 50% ${glowY}%, ${glow}, transparent 60%)`,
        }}
      />
    ) : null}
  </AbsoluteFill>
);

const Rays: React.FC<{
  color: string;
  opacity?: number;
  cx?: number;
  cy?: number;
}> = ({ color, opacity = 0.25, cx = 540, cy = 0 }) => {
  const frame = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <radialGradient id="rayfade" cx={cx / 1080} cy={cy / 1920} r="1">
          <stop offset="0" stopColor={color} stopOpacity={opacity} />
          <stop offset="0.7" stopColor={color} stopOpacity={0} />
        </radialGradient>
      </defs>
      <g transform={`rotate(${Math.sin(frame / 90) * 3} ${cx} ${cy})`}>
        {new Array(9).fill(0).map((_, i) => {
          const a = ((i - 4) * 11 * Math.PI) / 180;
          const w = 0.05;
          const L = 2600;
          const p = (k: number) =>
            `${cx + Math.sin(a + k) * L},${cy + Math.cos(a + k) * L}`;
          return (
            <polygon
              key={i}
              points={`${cx},${cy} ${p(-w)} ${p(w)}`}
              fill="url(#rayfade)"
            />
          );
        })}
      </g>
    </svg>
  );
};

// --- scenes -----------------------------------------------------------------------

const Flame: React.FC<{
  x: number;
  y: number;
  s: number;
  on: number;
  i: number;
}> = ({ x, y, s, on, i }) => {
  const frame = useCurrentFrame();
  const fl =
    1 + Math.sin(frame / 3 + i * 2) * 0.08 + Math.sin(frame / 5.3 + i) * 0.06;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={on}>
      <circle r={70} fill="url(#flameGlow)" />
      <path
        d="M0 -48 C16 -28 20 -10 0 8 C-20 -10 -16 -28 0 -48 Z"
        fill="#fde68a"
        transform={`scale(${1 / fl} ${fl})`}
      />
      <path d="M0 -30 C8 -18 9 -6 0 4 C-9 -6 -8 -18 0 -30 Z" fill="#fff7ed" />
    </g>
  );
};

const Lampes: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const xs = [140, 273, 406, 540, 674, 807, 940];
  return (
    <Push len={len}>
      <Sky
        top="#05030c"
        bottom="#1a0f05"
        glow="rgba(250,190,90,0.25)"
        glowY={55}
      />
      <Dust n={40} speed={0.6} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <defs>
          <radialGradient id="flameGlow">
            <stop offset="0" stopColor="#fcd34d" stopOpacity={0.9} />
            <stop offset="1" stopColor="#f59e0b" stopOpacity={0} />
          </radialGradient>
          <linearGradient id="goldM" x1="0" x2="1">
            <stop offset="0" stopColor="#92400e" />
            <stop offset="0.5" stopColor="#fcd34d" />
            <stop offset="1" stopColor="#92400e" />
          </linearGradient>
        </defs>
        {/* star (the messenger) */}
        <g
          transform={`translate(540 520) rotate(${frame / 4})`}
          opacity={interpolate(frame, [len * 0.45, len * 0.6], [0, 1], CLAMP)}
        >
          <circle r={120} fill="url(#flameGlow)" />
          {new Array(8).fill(0).map((_, i) => (
            <path
              key={i}
              d="M0 -90 L10 -10 L0 0 L-10 -10 Z"
              fill="#fff7ed"
              transform={`rotate(${i * 45})`}
            />
          ))}
        </g>
        {xs.map((x, i) => {
          const y = 1150 - Math.sin((i / 6) * Math.PI) * 120;
          const on = interpolate(
            frame,
            [15 + i * 10, 30 + i * 10],
            [0, 1],
            CLAMP,
          );
          return (
            <g key={i}>
              <rect
                x={x - 6}
                y={y}
                width={12}
                height={260}
                fill="url(#goldM)"
              />
              <path
                d={`M${x - 55} ${y + 270} L${x + 55} ${y + 270} L${x + 30} ${y + 240} L${x - 30} ${y + 240} Z`}
                fill="url(#goldM)"
              />
              <path
                d={`M${x - 40} ${y} Q${x} ${y + 40} ${x + 40} ${y} Z`}
                fill="url(#goldM)"
              />
              <Flame x={x} y={y - 10} s={1} on={on} i={i} />
            </g>
          );
        })}
      </svg>
    </Push>
  );
};

const Scroll: React.FC<{
  broken: number;
  x?: number;
  y?: number;
  s?: number;
}> = ({ broken, x = 540, y = 980, s = 1 }) => {
  const frame = useCurrentFrame();
  return (
    <g
      transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(frame / 50) * 1.5})`}
    >
      <rect x={-300} y={-110} width={600} height={220} rx={20} fill="#f3e2b8" />
      <rect
        x={-300}
        y={-110}
        width={600}
        height={220}
        rx={20}
        fill="url(#paper)"
      />
      <rect x={-340} y={-130} width={60} height={260} rx={30} fill="#b45309" />
      <rect x={280} y={-130} width={60} height={260} rx={30} fill="#b45309" />
      {new Array(7).fill(0).map((_, i) => {
        const b = Math.min(1, Math.max(0, broken - i));
        const sx = -225 + i * 75;
        return (
          <g key={i} transform={`translate(${sx} 0)`}>
            <line
              x1={0}
              y1={-110}
              x2={0}
              y2={110}
              stroke="#7f1d1d"
              strokeWidth={5}
              opacity={1 - b}
            />
            <g
              transform={`translate(${-b * 20} ${b * 40}) rotate(${-b * 30})`}
              opacity={1 - b * 0.9}
            >
              <circle r={28} fill="#b91c1c" />
              <circle r={18} fill="none" stroke="#7f1d1d" strokeWidth={4} />
            </g>
            {b > 0 && b < 1 ? (
              <circle
                r={30 + b * 80}
                fill="none"
                stroke={GOLD}
                strokeWidth={4}
                opacity={1 - b}
              />
            ) : null}
          </g>
        );
      })}
    </g>
  );
};

const PaperDefs: React.FC = () => (
  <defs>
    <linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff" stopOpacity={0.35} />
      <stop offset="1" stopColor="#92400e" stopOpacity={0.25} />
    </linearGradient>
  </defs>
);

const Trone: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  return (
    <Push len={len}>
      <Sky
        top="#0b0620"
        bottom="#1d1240"
        glow="rgba(255,255,255,0.55)"
        glowY={30}
      />
      <Rays color="#fff7ed" opacity={0.35} cx={540} cy={560} />
      <Dust n={50} color="#e0e7ff" speed={0.4} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <PaperDefs />
        {/* rainbow around the throne */}
        <g transform="translate(540 560)">
          {[260, 210, 165].map((r, i) => (
            <circle
              key={r}
              r={r}
              fill="none"
              stroke={["#34d399", "#93c5fd", "#fde68a"][i]}
              strokeWidth={6}
              strokeDasharray="30 22"
              opacity={0.55}
              transform={`rotate(${(i % 2 ? -1 : 1) * frame * 0.4})`}
            />
          ))}
          <circle r={120} fill="#fffbeb" opacity={0.9} />
          <circle r={160} fill="#fde68a" opacity={0.25} />
        </g>
        <g opacity={interpolate(frame, [len * 0.35, len * 0.5], [0, 1], CLAMP)}>
          <Scroll broken={0} y={1080} s={0.95} />
        </g>
      </svg>
    </Push>
  );
};

const Sceaux: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const broken = interpolate(frame, [len * 0.1, len * 0.6], [0, 7], CLAMP);
  const dawn = interpolate(frame, [len * 0.6, len * 0.95], [0, 1], CLAMP);
  return (
    <Push len={len}>
      <Sky top="#120a1e" bottom="#2b0f0f" />
      <AbsoluteFill
        style={{
          opacity: dawn,
          background:
            "linear-gradient(180deg, #1e3a8a 0%, #f59e0b 75%, #fde68a 100%)",
        }}
      />
      <Rays color="#fde68a" opacity={0.35 * dawn} cx={540} cy={1500} />
      <Dust n={40} speed={0.8} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <PaperDefs />
        <Scroll broken={broken} y={900} />
        <circle
          cx={540}
          cy={1600}
          r={260}
          fill="#fde68a"
          opacity={dawn * 0.9}
        />
      </svg>
    </Push>
  );
};

const Trumpet: React.FC<{ x: number; y: number; a: number; blow: number }> = ({
  x,
  y,
  a,
  blow,
}) => (
  <g transform={`translate(${x} ${y}) rotate(${a})`}>
    {blow > 0 && blow < 1
      ? [0, 1, 2].map((k) => (
          <path
            key={k}
            d={`M 140 ${-60 - k * 40 - blow * 120} Q ${200 + k * 50 + blow * 120} 0 140 ${60 + k * 40 + blow * 120}`}
            fill="none"
            stroke={GOLD}
            strokeWidth={5}
            opacity={(1 - blow) * (1 - k * 0.25)}
          />
        ))
      : null}
    <rect x={-120} y={-8} width={200} height={16} rx={8} fill="url(#goldT)" />
    <path d="M60 -10 L150 -55 L150 55 L60 10 Z" fill="url(#goldT)" />
    <circle cx={-125} cy={0} r={14} fill="url(#goldT)" />
  </g>
);

const Trompettes: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const step = (len * 0.85) / 7;
  return (
    <Push len={len}>
      <Sky
        top="#0f172a"
        bottom="#3b1d0a"
        glow="rgba(252,211,77,0.25)"
        glowY={45}
      />
      <Dust n={40} speed={1.2} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <defs>
          <linearGradient id="goldT" x1="0" x2="0" y1="0" y2="1">
            <stop offset="0" stopColor="#fde68a" />
            <stop offset="1" stopColor="#b45309" />
          </linearGradient>
        </defs>
        {new Array(7).fill(0).map((_, i) => {
          const t0 = 10 + i * step;
          const appear = interpolate(frame, [t0 - 10, t0], [0, 1], CLAMP);
          const blow = interpolate(frame, [t0, t0 + 40], [0, 1], CLAMP);
          const ang = -60 + i * 20;
          const r = 380;
          const x = 540 + Math.sin((ang * Math.PI) / 180) * r * 0.9;
          const y = 980 - Math.cos((ang * Math.PI) / 180) * r * 0.55;
          return (
            <g key={i} opacity={appear}>
              <Trumpet x={x} y={y} a={ang - 90} blow={blow} />
              <text
                x={x}
                y={y + 80}
                textAnchor="middle"
                fontFamily={SANS}
                fontSize={34}
                fontWeight={800}
                fill={GOLD}
              >
                {i + 1}
              </text>
            </g>
          );
        })}
      </svg>
    </Push>
  );
};

const Witness: React.FC<{ x: number; on: number }> = ({ x, on }) => (
  <g transform={`translate(${x} 1380)`} opacity={on}>
    <circle cx={0} cy={-260} r={42} fill="#0b0b12" />
    <path d="M-60 -210 Q0 -230 60 -210 L80 0 L-80 0 Z" fill="#0b0b12" />
    <circle cx={70} cy={-170} r={40} fill="url(#flameGlow2)" />
    <path
      d="M70 -195 C80 -182 80 -170 70 -160 C60 -170 60 -182 70 -195 Z"
      fill="#fde68a"
    />
  </g>
);

const Livre: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const open = interpolate(frame, [10, 50], [0, 1], CLAMP);
  const w = interpolate(frame, [len * 0.5, len * 0.65], [0, 1], CLAMP);
  return (
    <Push len={len}>
      <Sky
        top="#0b1020"
        bottom="#2a1a08"
        glow="rgba(255,240,200,0.4)"
        glowY={40}
      />
      <Rays color="#fffbeb" opacity={0.3 * open} cx={540} cy={760} />
      <Dust n={50} speed={0.7} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <defs>
          <radialGradient id="flameGlow2">
            <stop offset="0" stopColor="#fcd34d" stopOpacity={0.9} />
            <stop offset="1" stopColor="#f59e0b" stopOpacity={0} />
          </radialGradient>
        </defs>
        <g transform={`translate(540 760) scale(${0.8 + open * 0.2})`}>
          <path
            d={`M0 -10 L${-260 * open} -60 L${-260 * open} 160 L0 200 Z`}
            fill="#fffbeb"
            stroke="#b45309"
            strokeWidth={6}
          />
          <path
            d={`M0 -10 L${260 * open} -60 L${260 * open} 160 L0 200 Z`}
            fill="#fef3c7"
            stroke="#b45309"
            strokeWidth={6}
          />
          {[0, 1, 2, 3, 4].map((k) => (
            <g key={k} stroke="#d6a35c" strokeWidth={5} opacity={open}>
              <line x1={-230} y1={-20 + k * 34} x2={-30} y2={10 + k * 34} />
              <line x1={30} y1={10 + k * 34} x2={230} y2={-20 + k * 34} />
            </g>
          ))}
        </g>
        <Witness x={300} on={w} />
        <Witness x={780} on={w} />
      </svg>
    </Push>
  );
};

const Guerre: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const win = interpolate(frame, [len * 0.45, len * 0.75], [0, 1], CLAMP);
  const shake = (1 - win) * Math.sin(frame / 2) * 6;
  return (
    <Push len={len}>
      <Sky top="#1a0505" bottom="#050505" />
      <AbsoluteFill
        style={{
          opacity: win,
          background:
            "linear-gradient(180deg,#fffbeb 0%, #fbbf24 35%, #1e293b 100%)",
        }}
      />
      <Rays color="#fff7ed" opacity={0.2 + win * 0.4} cx={540} cy={0} />
      <Dust n={60} color={win > 0.5 ? GOLD : "#ef4444"} speed={1.5} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        {/* dragon silhouette */}
        <g
          transform={`translate(${540 + shake} ${1050 + win * 600}) scale(${1 - win * 0.3})`}
          opacity={1 - win}
        >
          <path
            d={`M-420 80 C-300 ${-60 + Math.sin(frame / 8) * 30} -150 ${160 + Math.sin(frame / 9) * 30} 0 40 C120 -60 220 ${90 + Math.sin(frame / 7) * 25} 330 -40 L420 -120 L380 -20 L440 -30 L350 30 C220 160 120 20 0 130 C-150 260 -300 60 -420 80 Z`}
            fill="#7f1d1d"
          />
          <path
            d="M-200 0 L-260 -200 L-120 -40 Z M80 -20 L60 -240 L180 -30 Z"
            fill="#991b1b"
          />
          <circle cx={395} cy={-70} r={8} fill="#fde047" />
        </g>
        {/* light sword */}
        <g opacity={win}>
          <rect
            x={530}
            y={-100}
            width={20}
            height={1000 * win}
            fill="#fffbeb"
          />
          <circle cx={540} cy={900 * win} r={60} fill="#fffbeb" opacity={0.6} />
        </g>
        {/* crown */}
        <g
          transform="translate(540 760)"
          opacity={interpolate(frame, [len * 0.75, len * 0.9], [0, 1], CLAMP)}
        >
          <path
            d="M-150 60 L-150 -60 L-80 0 L0 -100 L80 0 L150 -60 L150 60 Z"
            fill={GOLD}
            stroke="#b45309"
            strokeWidth={6}
          />
          {[-150, 0, 150].map((x) => (
            <circle
              key={x}
              cx={x}
              cy={x === 0 ? -100 : -60}
              r={16}
              fill="#fff7ed"
            />
          ))}
        </g>
      </svg>
    </Push>
  );
};

const Sion: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const fill = interpolate(frame, [10, len * 0.8], [0, 1], CLAMP);
  const N = 220;
  return (
    <Push len={len} from={1.08} to={1}>
      <Sky
        top="#1e3a8a"
        bottom="#f59e0b"
        glow="rgba(255,250,220,0.6)"
        glowY={40}
      />
      <Rays color="#fffbeb" opacity={0.4} cx={540} cy={640} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <circle cx={540} cy={640} r={140} fill="#fffbeb" />
        <path
          d="M-50 1920 L-50 1300 L540 820 L1130 1300 L1130 1920 Z"
          fill="#3b2a1a"
        />
        <path d="M200 1100 L540 820 L880 1100 Z" fill="#57402a" />
        {new Array(N).fill(0).map((_, i) => {
          const on = i / N < fill ? 1 : 0;
          const row = Math.floor(Math.sqrt(i));
          const k = i - row * row;
          const x = 540 + (k - row) * 26;
          const y = 860 + row * 28;
          return (
            <g key={i} opacity={on}>
              <circle cx={x} cy={y - 10} r={6} fill="#fffbeb" />
              <rect
                x={x - 6}
                y={y - 4}
                width={12}
                height={16}
                rx={4}
                fill="#fffbeb"
              />
            </g>
          );
        })}
      </svg>
      <Dust n={40} color="#fffbeb" speed={0.5} />
    </Push>
  );
};

const Babylone: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const fall = interpolate(frame, [len * 0.45, len * 0.95], [0, 1], CLAMP);
  const towers = [
    [120, 520],
    [250, 760],
    [380, 600],
    [500, 900],
    [640, 680],
    [770, 820],
    [900, 560],
  ];
  return (
    <Push len={len}>
      <Sky
        top="#1c0a0a"
        bottom="#4c1d1d"
        glow="rgba(239,68,68,0.25)"
        glowY={60}
      />
      <Dust n={60} color="#fca5a5" speed={0.8 + fall * 2} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        {towers.map(([x, h], i) => {
          const d = Math.max(0, fall - i * 0.05);
          return (
            <g
              key={i}
              transform={`translate(${x} ${1500 + d * h}) rotate(${d * (i % 2 ? 12 : -12)})`}
              opacity={1 - d * 0.6}
            >
              <rect x={-55} y={-h} width={110} height={h} fill="#160606" />
              <path d={`M-55 ${-h} L0 ${-h - 70} L55 ${-h} Z`} fill="#160606" />
              {new Array(Math.floor(h / 90)).fill(0).map((_, k) => (
                <rect
                  key={k}
                  x={-15}
                  y={-h + 40 + k * 90}
                  width={30}
                  height={40}
                  fill="#f59e0b"
                  opacity={0.5 * (1 - d)}
                />
              ))}
            </g>
          );
        })}
        <rect x={0} y={1500} width={1080} height={420} fill="#0a0303" />
        {/* golden cup tipping over */}
        <g
          transform={`translate(540 520) rotate(${fall * 100})`}
          opacity={1 - fall * 0.7}
        >
          <path
            d="M-90 -80 L90 -80 Q80 40 0 60 Q-80 40 -90 -80 Z"
            fill={GOLD}
          />
          <rect x={-10} y={60} width={20} height={70} fill={GOLD} />
          <rect x={-60} y={130} width={120} height={18} rx={8} fill={GOLD} />
        </g>
      </svg>
    </Push>
  );
};

const Jerusalem: React.FC<{ len: number }> = ({ len }) => {
  const frame = useCurrentFrame();
  const down = spring({
    frame: frame - 5,
    fps: 30,
    config: { damping: 200 },
    durationInFrames: Math.round(len * 0.5),
  });
  const tree = interpolate(frame, [len * 0.5, len * 0.75], [0, 1], CLAMP);
  return (
    <Push len={len}>
      <Sky
        top="#e0f2fe"
        bottom="#fde68a"
        glow="rgba(255,255,255,0.8)"
        glowY={35}
      />
      <Rays color="#ffffff" opacity={0.5} cx={540} cy={500} />
      <svg
        width={1080}
        height={1920}
        style={{ position: "absolute", inset: 0 }}
      >
        <defs>
          <linearGradient id="cityG" x1="0" x2="0" y1="0" y2="1">
            <stop offset="0" stopColor="#fef9c3" />
            <stop offset="1" stopColor="#f59e0b" />
          </linearGradient>
        </defs>
        <g
          transform={`translate(540 ${interpolate(down, [0, 1], [-500, 760])})`}
        >
          <circle r={420} fill="#fffbeb" opacity={0.45} />
          <rect
            x={-300}
            y={-200}
            width={600}
            height={360}
            rx={10}
            fill="url(#cityG)"
            stroke="#fde68a"
            strokeWidth={8}
          />
          {[-220, -110, 0, 110, 220].map((x) => (
            <g key={x}>
              <rect
                x={x - 32}
                y={-300}
                width={64}
                height={110}
                fill="url(#cityG)"
              />
              <path
                d={`M${x - 36} -300 L${x} -350 L${x + 36} -300 Z`}
                fill="#fde68a"
              />
            </g>
          ))}
          {[-180, -60, 60, 180].map((x) => (
            <path
              key={x}
              d={`M${x - 30} 160 L${x - 30} 70 Q${x} 30 ${x + 30} 70 L${x + 30} 160 Z`}
              fill="#fffbeb"
            />
          ))}
        </g>
        {/* river of life */}
        <path
          d={`M540 1160 C 480 1350 620 1500 540 1920`}
          fill="none"
          stroke="#7dd3fc"
          strokeWidth={70}
          strokeLinecap="round"
          strokeDasharray="2000"
          strokeDashoffset={2000 * (1 - down)}
          opacity={0.85}
        />
        {/* tree of life */}
        {[300, 780].map((x) => (
          <g key={x} transform={`translate(${x} 1560) scale(${tree})`}>
            <rect x={-18} y={-220} width={36} height={220} fill="#78350f" />
            <circle cx={0} cy={-290} r={140} fill="#16a34a" />
            <circle cx={-80} cy={-230} r={90} fill="#22c55e" />
            <circle cx={80} cy={-230} r={90} fill="#22c55e" />
            {new Array(9).fill(0).map((_, k) => (
              <circle
                key={k}
                cx={Math.cos(k) * 100}
                cy={-280 + Math.sin(k * 1.7) * 90}
                r={14}
                fill="#fde047"
              />
            ))}
          </g>
        ))}
      </svg>
      <Dust n={50} color="#ffffff" speed={0.5} />
    </Push>
  );
};

// --- orator --------------------------------------------------------------------

const Orator: React.FC<{
  look: Look;
  mouth: number[];
  start: number;
  len: number;
  cues: { label: string; at: number }[];
}> = ({ look, mouth, start, len, cues }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const g = start + frame;
  const m = mouth[g] ?? 0;
  const spot = 0.85 + 0.15 * Math.sin(frame / 40);
  const zoom = interpolate(frame, [0, len], [1, 1.07], CLAMP);
  const local = cues.filter((c) => c.at >= start && c.at < start + len);
  return (
    <AbsoluteFill>
      <AbsoluteFill
        style={{ transform: `scale(${zoom})`, transformOrigin: "50% 40%" }}
      >
        {/* backdrop: curtains + window of light */}
        <AbsoluteFill
          style={{
            background: "linear-gradient(180deg,#1a0b0b,#2d0f12 60%,#0c0505)",
          }}
        />
        {new Array(9).fill(0).map((_, i) => (
          <div
            key={i}
            style={{
              position: "absolute",
              left: i * 125 - 20,
              top: 0,
              width: 130,
              height: 1500,
              background:
                "linear-gradient(90deg, rgba(0,0,0,0.35), rgba(255,255,255,0.05), rgba(0,0,0,0.35))",
            }}
          />
        ))}
        {/* cross of light */}
        <div
          style={{
            position: "absolute",
            left: 525,
            top: 150,
            width: 30,
            height: 380,
            background: "#fde68a",
            boxShadow: "0 0 80px 20px rgba(253,224,140,0.5)",
            opacity: 0.9,
          }}
        />
        <div
          style={{
            position: "absolute",
            left: 445,
            top: 250,
            width: 190,
            height: 30,
            background: "#fde68a",
            boxShadow: "0 0 80px 20px rgba(253,224,140,0.5)",
            opacity: 0.9,
          }}
        />
        {/* spotlight */}
        <AbsoluteFill
          style={{
            background: `radial-gradient(ellipse 55% 40% at 50% 62%, rgba(255,236,190,${0.35 * spot}), transparent 70%)`,
          }}
        />
        <Dust n={30} speed={0.4} />
        {/* speaker */}
        <div style={{ position: "absolute", left: 540 - 500, bottom: 120 }}>
          <Person
            look={look}
            pose="preach"
            mood="neutral"
            mouth={m}
            height={1500}
          />
        </div>
        {/* lectern with open Bible */}
        <svg
          width={1080}
          height={1920}
          style={{ position: "absolute", inset: 0 }}
        >
          <path d="M300 1330 L780 1330 L740 1920 L340 1920 Z" fill="#3f1d0b" />
          <path d="M300 1330 L780 1330 L760 1380 L320 1380 Z" fill="#5c2c12" />
          <rect
            x={500}
            y={1420}
            width={80}
            height={80}
            rx={6}
            fill="#fbbf24"
            opacity={0.8}
          />
          <rect x={530} y={1430} width={20} height={60} fill="#5c2c12" />
          <rect x={512} y={1450} width={56} height={14} fill="#5c2c12" />
          <path d="M540 1300 L400 1270 L400 1330 L540 1345 Z" fill="#fffbeb" />
          <path d="M540 1300 L680 1270 L680 1330 L540 1345 Z" fill="#fef3c7" />
        </svg>
      </AbsoluteFill>
      {/* exhortation checklist */}
      {local.length ? (
        <div
          style={{
            position: "absolute",
            top: 150,
            left: 60,
            right: 60,
            display: "flex",
            flexWrap: "wrap",
            gap: 18,
            justifyContent: "center",
          }}
        >
          {local.map((c) => {
            const p = spring({ frame: g - c.at, fps, config: { damping: 13 } });
            return (
              <div
                key={c.label}
                style={{
                  transform: `scale(${p})`,
                  opacity: p,
                  fontFamily: SANS,
                  fontWeight: 800,
                  fontSize: 44,
                  color: "#2a1606",
                  background: `linear-gradient(90deg, ${GOLD}, #fdba74)`,
                  padding: "16px 34px",
                  borderRadius: 999,
                  boxShadow: "0 0 30px rgba(253,200,120,0.6)",
                }}
              >
                ✓ {c.label}
              </div>
            );
          })}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// --- overlays --------------------------------------------------------------------

const ChapterTitle: React.FC<{
  title: string;
  subtitle?: string;
  dark?: boolean;
}> = ({ title, subtitle, dark }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = spring({ frame: frame - 5, fps, config: { damping: 200 } });
  return (
    <div
      style={{
        position: "absolute",
        top: 150,
        left: 60,
        right: 60,
        textAlign: "center",
        opacity: p,
        transform: `translateY(${(1 - p) * -30}px)`,
      }}
    >
      <div
        style={{
          fontFamily: SANS,
          fontSize: 40,
          fontWeight: 800,
          letterSpacing: 10,
          color: dark ? "#92400e" : GOLD,
          textTransform: "uppercase",
        }}
      >
        {title}
      </div>
      {subtitle ? (
        <div
          style={{
            marginTop: 14,
            fontFamily: SERIF,
            fontSize: 74,
            fontWeight: 700,
            color: dark ? "#1e1027" : "white",
            textShadow: dark ? undefined : "0 4px 30px rgba(0,0,0,0.6)",
            lineHeight: 1.1,
          }}
        >
          {subtitle}
        </div>
      ) : null}
      <div
        style={{
          margin: "20px auto 0",
          height: 4,
          width: 220 * p,
          background: dark ? "#92400e" : GOLD,
          borderRadius: 2,
        }}
      />
    </div>
  );
};

const Captions: React.FC<{ words: [string, number][] }> = ({ words }) => {
  const frame = useCurrentFrame();
  const t = frame / 30;
  // current word
  let wi = -1;
  for (let i = 0; i < words.length; i++) if (words[i][1] <= t + 0.02) wi = i;
  if (wi < 0) return null;
  // chunk = up to 6 words, breaking on long pauses
  const starts: number[] = [0];
  for (let i = 1; i < words.length; i++) {
    const s = starts[starts.length - 1];
    if (i - s >= 6 || words[i][1] - words[i - 1][1] > 1.2) starts.push(i);
  }
  let cs = 0;
  for (const s of starts) if (s <= wi) cs = s;
  const ce = starts.find((s) => s > cs) ?? words.length;
  // hide after a long silence
  const lastEnd = words[ce - 1][1] + 1.6;
  if (t > lastEnd && ce === words.length) return null;
  if (t > lastEnd && ce < words.length && words[ce][1] - t > 0.3) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: 50,
        right: 50,
        bottom: 230,
        textAlign: "center",
        fontFamily: SANS,
        fontSize: 62,
        fontWeight: 800,
        lineHeight: 1.25,
        textShadow: "0 4px 18px rgba(0,0,0,0.95), 0 0 6px rgba(0,0,0,0.9)",
      }}
    >
      <span
        style={{
          display: "inline-block",
          padding: "16px 30px",
          borderRadius: 30,
          background: "rgba(12,10,24,0.58)",
        }}
      >
        {words.slice(cs, ce).map(([w], k) => {
          const i = cs + k;
          const on = i <= wi;
          return (
            <span
              key={i}
              style={{
                color:
                  i === wi ? GOLD : on ? "white" : "rgba(255,255,255,0.55)",
              }}
            >
              {w}{" "}
            </span>
          );
        })}
      </span>
    </div>
  );
};

const SCENES: Record<
  SceneId,
  { C: React.FC<{ len: number }>; dark?: boolean }
> = {
  lampes: { C: Lampes },
  trone: { C: Trone },
  sceaux: { C: Sceaux },
  trompettes: { C: Trompettes },
  livre: { C: Livre },
  guerre: { C: Guerre },
  sion: { C: Sion },
  babylone: { C: Babylone },
  jerusalem: { C: Jerusalem, dark: true },
};

const Fade: React.FC<{ len: number; children: React.ReactNode }> = ({
  len,
  children,
}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 10, len - 10, len], [0, 1, 1, 0], CLAMP);
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};

export const Discours: React.FC<DiscoursProps> = ({ data, speaker }) => {
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {data.parts.map((p, i) => {
        const len = p.to - p.from;
        const sc = p.scene ? SCENES[p.scene] : null;
        return (
          <Sequence key={i} from={p.from} durationInFrames={len}>
            <Fade len={len}>
              {p.kind === "orator" || !sc ? (
                <Orator
                  look={speaker}
                  mouth={data.mouth}
                  start={p.from}
                  len={len}
                  cues={data.cues}
                />
              ) : (
                <sc.C len={len} />
              )}
              {p.title ? (
                <ChapterTitle
                  title={p.title}
                  subtitle={p.subtitle}
                  dark={sc?.dark}
                />
              ) : null}
            </Fade>
          </Sequence>
        );
      })}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at 50% 45%, transparent 60%, rgba(0,0,0,0.5))",
        }}
      />
      <Captions words={data.words} />
      <Audio src={staticFile(data.audio)} />
      {data.music ? <Audio src={staticFile(data.music)} volume={0.12} /> : null}
    </AbsoluteFill>
  );
};

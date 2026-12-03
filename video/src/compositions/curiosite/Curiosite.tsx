import {
  AbsoluteFill,
  Audio,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import timeline from "../curiosite.timeline.json";
import { COL, Person } from "./People";

/* "La plus belle forme d'amour": an original illustrated French explainer
   on curiosity in relationships. One drawn scene per sentence, word-by-word
   captions, a progress bar and an end card. */

type Word = { w: string; t: number };
type Sentence = {
  scene: string;
  start: number;
  end: number;
  text: string;
  words: Word[];
  sceneStart: number;
  sceneEnd: number;
};
export type CuriositeProps = {
  audioFile: string;
  durationSeconds: number;
  title: string;
  sentences: Sentence[];
  cta: { start: number; text: string };
};
export const curiositeDefaults = timeline as CuriositeProps;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => x * x * (3 - 2 * x);
const SERIF = "'FreeSerif', 'Liberation Serif', serif";
const SANS = "Inter, sans-serif";

type SceneCtx = { lt: number; dur: number; fps: number; w: (prefix: string, fallback?: number) => number };

/* ------------------------------------------------------------------ */
/* Small drawing kit                                                   */
/* ------------------------------------------------------------------ */

const pop = (c: SceneCtx, at: number, damping = 11) =>
  c.lt < at ? 0 : spring({ frame: (c.lt - at) * c.fps, fps: c.fps, config: { damping, mass: 0.7 } });
const fade = (c: SceneCtx, a: number, b: number) => ease(interpolate(c.lt, [a, b], [0, 1], clamp));

const HEART = "M0 30 C -30 5 -60 -12 -60 -38 C -60 -62 -32 -74 0 -48 C 32 -74 60 -62 60 -38 C 60 -12 30 5 0 30 Z";

const Heart: React.FC<{ x: number; y: number; s?: number; color?: string; op?: number }> = ({ x, y, s = 1, color = "#E0475E", op = 1 }) => (
  <path d={HEART} transform={`translate(${x} ${y}) scale(${s})`} fill={color} opacity={op} />
);

const Bubble: React.FC<{
  x: number;
  y: number;
  text: string;
  k: number;
  tail?: "left" | "right" | "down";
  color?: string;
  ink?: string;
  size?: number;
}> = ({ x, y, text, k, tail = "down", color = "#fff", ink = COL.ink, size = 34 }) => {
  if (k <= 0.001) return null;
  const w = Math.max(90, text.length * size * 0.56 + 60);
  const h = size * 1.9;
  const tx = tail === "left" ? -w / 2 + 40 : tail === "right" ? w / 2 - 40 : 0;
  return (
    <g transform={`translate(${x} ${y}) scale(${k})`} opacity={Math.min(1, k * 1.5)}>
      <rect x={-w / 2 + 6} y={-h / 2 + 8} width={w} height={h} rx={h / 2} fill="rgba(31,42,68,0.12)" />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={color} />
      <path d={`M${tx - 14} ${h / 2 - 2} L ${tx} ${h / 2 + 22} L ${tx + 14} ${h / 2 - 2} Z`} fill={color} />
      <text x={0} y={size * 0.35} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={size} fill={ink}>
        {text}
      </text>
    </g>
  );
};

const Chip: React.FC<{ x: number; y: number; text: string; k: number; color: string; ink?: string; size?: number }> = ({
  x,
  y,
  text,
  k,
  color,
  ink = "#fff",
  size = 32,
}) => {
  if (k <= 0.001) return null;
  const w = text.length * size * 0.6 + 56;
  return (
    <g transform={`translate(${x} ${y}) scale(${k})`} opacity={Math.min(1, k * 1.4)}>
      <rect x={-w / 2} y={-size} width={w} height={size * 2} rx={size} fill={color} />
      <text x={0} y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={size} fill={ink} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};

const Sofa: React.FC<{ x: number; y: number; w?: number }> = ({ x, y, w = 760 }) => (
  <g transform={`translate(${x} ${y})`}>
    <ellipse cx={0} cy={8} rx={w / 2 + 30} ry={18} fill="rgba(31,42,68,0.12)" />
    <rect x={-w / 2} y={-260} width={w} height={170} rx={40} fill="#E2A33E" />
    <rect x={-w / 2 + 20} y={-140} width={w - 40} height={100} rx={30} fill={COL.mustard} />
    <rect x={-w / 2 - 40} y={-200} width={80} height={170} rx={36} fill="#D69636" />
    <rect x={w / 2 - 40} y={-200} width={80} height={170} rx={36} fill="#D69636" />
    <rect x={-w / 2 + 10} y={-40} width={22} height={40} rx={6} fill="#7A5230" />
    <rect x={w / 2 - 32} y={-40} width={22} height={40} rx={6} fill="#7A5230" />
  </g>
);

const Plant: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {[-40, -15, 10, 35].map((a, i) => (
      <ellipse key={i} cx={Math.sin((a * Math.PI) / 180) * 60} cy={-120 - (i % 2) * 30} rx={22} ry={60} transform={`rotate(${a} 0 -60)`} fill={i % 2 ? "#7FA37C" : COL.sage} />
    ))}
    <path d="M-45 -60 L 45 -60 L 35 0 L -35 0 Z" fill={COL.terracotta} />
  </g>
);

const Lamp: React.FC<{ x: number; y: number; glow?: number }> = ({ x, y, glow = 0.4 }) => (
  <g transform={`translate(${x} ${y})`}>
    <circle cx={0} cy={-330} r={140} fill="#FFE3A3" opacity={glow * 0.35} />
    <rect x={-4} y={-300} width={8} height={300} fill={COL.ink} />
    <path d="M-60 -300 L 60 -300 L 40 -380 L -40 -380 Z" fill="#F5D28A" />
    <ellipse cx={0} cy={0} rx={50} ry={10} fill={COL.ink} />
  </g>
);

/* ------------------------------------------------------------------ */
/* Scenes (panel space: 1080 × 1200, floor at y≈1040)                  */
/* ------------------------------------------------------------------ */

const FLOOR = 1040;

const Room: React.FC = () => (
  <g>
    <rect x={0} y={FLOOR} width={1080} height={160} fill="rgba(31,42,68,0.06)" />
    <rect x={120} y={170} width={250} height={320} rx={20} fill="rgba(255,255,255,0.6)" />
    <line x1={245} y1={170} x2={245} y2={490} stroke="rgba(31,42,68,0.08)" strokeWidth={8} />
    <line x1={120} y1={330} x2={370} y2={330} stroke="rgba(31,42,68,0.08)" strokeWidth={8} />
    <circle cx={850} cy={260} r={70} fill="rgba(255,255,255,0.55)" />
  </g>
);

const SceneTitle: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const draw = fade(c, 0.3, 2.2);
  const len = 520;
  return (
    <g>
      <Room />
      <Plant x={150} y={FLOOR} s={1.1} />
      <Lamp x={985} y={FLOOR} glow={0.6} />
      <Person who="lea" x={330} y={FLOOR} pose="stand" expr="smile" look={1} t={c.lt} scale={0.95} />
      <Person who="sam" x={730} y={FLOOR} pose="stand" expr="smile" look={-1} t={c.lt + 1} scale={0.95} />
      <path
        d={HEART}
        transform="translate(540 300) scale(2.2)"
        fill="none"
        stroke="#E0475E"
        strokeWidth={4}
        strokeDasharray={len}
        strokeDashoffset={len * (1 - draw)}
        strokeLinecap="round"
      />
      <text x={540} y={290} textAnchor="middle" fontFamily={SERIF} fontSize={110} fill="#E0475E" opacity={fade(c, 1.6, 2.4)}>
        ?
      </text>
    </g>
  );
};

const ScenePoison: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const crack = fade(c, 1.4, 3.2);
  const split = fade(c, 3.6, 4.6) * 18;
  return (
    <g>
      <Room />
      <Sofa x={540} y={FLOOR} />
      <Person who="lea" x={360} y={FLOOR - 40} sitting pose="listen" expr="neutral" look={1} t={c.lt} scale={0.9} />
      <Person who="sam" x={720} y={FLOOR - 40} sitting pose="phone" expr="neutral" look={0} t={c.lt + 2} scale={0.9} />
      <g transform="translate(540 260)">
        <g transform={`translate(${-split} 0) rotate(${-split * 0.4})`}>
          <path d={HEART} transform="scale(2)" fill="#E0475E" clipPath="url(#leftHalf)" />
        </g>
        <g transform={`translate(${split} 0) rotate(${split * 0.4})`}>
          <path d={HEART} transform="scale(2)" fill="#C93A50" clipPath="url(#rightHalf)" />
        </g>
        <path
          d="M0 -96 L -14 -60 L 10 -30 L -12 0 L 8 30 L 0 60"
          fill="none"
          stroke={COL.cream}
          strokeWidth={7}
          strokeLinejoin="round"
          strokeDasharray={200}
          strokeDashoffset={200 * (1 - crack)}
        />
      </g>
      <defs>
        <clipPath id="leftHalf">
          <rect x={-70} y={-80} width={70} height={120} />
        </clipPath>
        <clipPath id="rightHalf">
          <rect x={0} y={-80} width={70} height={120} />
        </clipPath>
      </defs>
    </g>
  );
};

const SceneAsking: React.FC<{ c: SceneCtx }> = ({ c }) => (
  <g>
    <Room />
    <Sofa x={540} y={FLOOR} />
    <Person who="lea" x={360} y={FLOOR - 40} sitting pose="ask" expr={c.lt < 3 ? "talk" : "smile"} look={1} t={c.lt} scale={0.9} />
    <Person who="sam" x={720} y={FLOOR - 40} sitting pose="phone" expr="neutral" look={0} t={c.lt + 2} scale={0.9} />
    <Bubble x={330} y={470} text="Comment tu te sens ?" k={pop(c, 0.3)} tail="right" />
    <Bubble x={300} y={340} text="Et ta journée ?" k={pop(c, 1.2)} tail="right" />
    <Bubble x={380} y={210} text="Qu'est-ce qui te pèse ?" k={pop(c, 2.1)} tail="right" />
  </g>
);

const SceneNoReturn: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const q = pop(c, 0.5);
  const gone = fade(c, 1.6, 2.6);
  return (
    <g>
      <Room />
      <Sofa x={540} y={FLOOR} />
      <Person who="lea" x={360} y={FLOOR - 40} sitting pose="stand" expr="sad" look={0.6} t={c.lt} scale={0.9} />
      <Person who="sam" x={720} y={FLOOR - 40} sitting pose="phone" expr="neutral" look={0} t={c.lt + 2} scale={0.9} />
      <g opacity={1 - gone} transform={`translate(0 ${-gone * 40})`}>
        <Bubble x={760} y={330} text="Et toi ?" k={q} tail="left" color="#fff" ink="#9AA3B5" />
      </g>
      <path d="M690 420 C 600 360, 520 360, 430 420" fill="none" stroke="#9AA3B5" strokeWidth={5} strokeDasharray="14 14" opacity={0.6 * (1 - gone)} />
      <text x={540} y={250} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontSize={64} fill="#9AA3B5" opacity={gone}>
        …
      </text>
    </g>
  );
};

const SceneMagnifier: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const m = pop(c, 0.2, 14);
  const lx = interpolate(m, [0, 1], [260, 640]);
  const ly = interpolate(m, [0, 1], [700, 640]);
  const icons = ["☀", "☁", "★", "♪"];
  return (
    <g>
      <Room />
      <Person who="lea" x={270} y={FLOOR} pose="reach" expr="happy" look={1} t={c.lt} scale={0.95} />
      <Person who="sam" x={720} y={FLOOR} pose="stand" expr="closed" look={-0.5} t={c.lt + 1} scale={0.95} />
      <defs>
        <clipPath id="lens">
          <circle cx={lx} cy={ly} r={118} />
        </clipPath>
      </defs>
      <g clipPath="url(#lens)">
        <circle cx={lx} cy={ly} r={118} fill="#FFF6E5" />
        <Heart x={lx} y={ly + 12} s={1.3} />
        {icons.map((ic, i) => {
          const a = (i / 4) * Math.PI * 2 + c.lt * 0.8;
          return (
            <text key={i} x={lx + Math.cos(a) * 70} y={ly + Math.sin(a) * 70 + 14} textAnchor="middle" fontSize={38} fill={[COL.mustard, COL.sky, COL.terracotta, COL.teal][i]} opacity={fade(c, 0.8 + i * 0.2, 1.2 + i * 0.2)}>
              {ic}
            </text>
          );
        })}
      </g>
      <circle cx={lx} cy={ly} r={118} fill="none" stroke={COL.ink} strokeWidth={14} />
      <line x1={lx - 84} y1={ly + 84} x2={lx - 190} y2={ly + 190} stroke={COL.ink} strokeWidth={30} strokeLinecap="round" />
      <path d={`M${lx - 70} ${ly - 60} q 30 -30 70 -36`} stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" opacity={0.8} />
    </g>
  );
};

const SceneGap: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const alone = fade(c, c.w("seuls", 3.2) - 0.2, c.w("seuls", 3.2) + 0.8);
  const apart = alone * 40;
  const dream = pop(c, c.w("rêver", 1.4));
  return (
    <g>
      <path d={`M0 ${FLOOR - 120} L ${430 - apart} ${FLOOR - 120} L ${410 - apart} 1200 L 0 1200 Z`} fill="#C7B79F" />
      <path d={`M1080 ${FLOOR - 120} L ${650 + apart} ${FLOOR - 120} L ${670 + apart} 1200 L 1080 1200 Z`} fill="#C7B79F" />
      <rect x={0} y={FLOOR - 128} width={430 - apart} height={14} fill={COL.sage} />
      <rect x={650 + apart} y={FLOOR - 128} width={430} height={14} fill={COL.sage} />
      <Person who="lea" x={280 - apart} y={FLOOR - 120} pose="reach" expr={alone > 0.5 ? "sad" : "smile"} look={1} t={c.lt} scale={0.85} />
      <Person who="sam" x={800 + apart} y={FLOOR - 120} pose={alone > 0.5 ? "stand" : "reach"} expr={alone > 0.5 ? "sad" : "smile"} look={-1} t={c.lt + 1} scale={0.85} />
      {/* attraction */}
      {Array.from({ length: 5 }, (_, i) => {
        const k = ((c.lt * 0.5 + i / 5) % 1 + 1) % 1;
        const x = 360 + k * 360;
        const y = 470 - Math.sin(k * Math.PI) * 90;
        return <Heart key={i} x={x} y={y} s={0.35} op={(1 - alone) * Math.sin(k * Math.PI)} />;
      })}
      {/* shared dream */}
      <g transform={`translate(540 230) scale(${dream})`} opacity={(1 - alone * 0.6) * Math.min(1, dream * 1.4)}>
        <ellipse cx={0} cy={0} rx={190} ry={120} fill="#fff" />
        <circle cx={-120} cy={130} r={22} fill="#fff" />
        <circle cx={-150} cy={175} r={12} fill="#fff" />
        <circle cx={120} cy={130} r={22} fill="#fff" />
        <circle cx={150} cy={175} r={12} fill="#fff" />
        <rect x={-60} y={-10} width={120} height={80} fill={COL.terracotta} />
        <path d="M-80 -6 L 0 -70 L 80 -6 Z" fill={COL.navy} />
        <rect x={-15} y={30} width={30} height={40} fill={COL.mustard} />
        <circle cx={110} cy={-50} r={26} fill={COL.mustard} />
      </g>
    </g>
  );
};

const SceneStorm: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const calm = fade(c, 2.2, 3.8);
  const flash = c.lt < 1.6 && Math.floor(c.lt * 6) % 4 === 0 ? 1 : 0;
  const cloud = `#${Math.round(0x5d + (0xd8 - 0x5d) * calm).toString(16)}${Math.round(0x63 + (0xdd - 0x63) * calm).toString(16)}${Math.round(0x75 + (0xe8 - 0x75) * calm).toString(16)}`;
  return (
    <g>
      <Room />
      <Person who="lea" x={300} y={FLOOR} pose="ask" expr={calm > 0.5 ? "smile" : "neutral"} look={1} t={c.lt} scale={0.95} />
      <Person who="sam" x={780} y={FLOOR} pose={calm > 0.5 ? "stand" : "cross"} expr={calm > 0.5 ? "smile" : "worried"} look={-1} t={c.lt + 1} scale={0.95} />
      <circle cx={640} cy={220} r={70} fill={COL.mustard} opacity={calm} />
      <g transform={`translate(540 ${250 - calm * 30})`}>
        {[[-120, 20, 80], [-40, -20, 100], [60, 0, 90], [140, 30, 70]].map(([x, y, r], i) => (
          <circle key={i} cx={x} cy={y} r={r} fill={cloud} />
        ))}
        <rect x={-190} y={20} width={400} height={80} rx={40} fill={cloud} />
        {flash ? <path d="M-10 90 L -40 170 L 0 170 L -30 250 L 40 150 L 5 150 L 30 90 Z" fill={COL.mustard} /> : null}
        {Array.from({ length: 10 }, (_, i) => {
          const y = 120 + (((c.lt * 300 + i * 53) % 160) + 160) % 160;
          return <line key={i} x1={-160 + i * 36} y1={y} x2={-166 + i * 36} y2={y + 22} stroke={COL.sky} strokeWidth={5} strokeLinecap="round" opacity={0.8 * (1 - calm)} />;
        })}
      </g>
      <Bubble x={320} y={470} text="Qu'est-ce que tu ressens ?" k={pop(c, 0.9)} tail="right" size={30} />
    </g>
  );
};

const Iceberg: React.FC<{ c: SceneCtx; reveal: [number, number, number]; pan: number; beam: number }> = ({ c, reveal, pan, beam }) => {
  const bob = Math.sin(c.lt * 1.3) * 6;
  return (
    <g transform={`translate(0 ${-pan})`}>
      <rect x={0} y={0} width={1080} height={520} fill="#EAF2F7" />
      <rect x={0} y={520} width={1080} height={1400} fill="#3E7FA6" />
      <rect x={0} y={520} width={1080} height={1400} fill="url(#deep)" />
      <defs>
        <linearGradient id="deep" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#5B9BC2" stopOpacity="0.6" />
          <stop offset="1" stopColor="#123A5A" stopOpacity="1" />
        </linearGradient>
      </defs>
      <g transform={`translate(540 ${520 + bob})`}>
        <path d="M-150 0 L -90 -170 L -30 -120 L 20 -230 L 90 -110 L 160 0 Z" fill="#fff" />
        <path d="M20 -230 L 90 -110 L 160 0 L 60 0 Z" fill="#D9E8F2" />
        <path d="M-150 0 L 160 0 L 330 260 L 260 620 L -40 760 L -320 560 L -330 240 Z" fill="#CFE5F2" opacity={0.9} />
        <path d="M160 0 L 330 260 L 260 620 L 120 690 Z" fill="#B3D3E6" opacity={0.9} />
        <Chip x={0} y={-60} text="DISPUTE" k={pop(c, 0.3)} color="#E0475E" />
        <Chip x={-20} y={200} text="Être écouté" k={reveal[0]} color={COL.navy} />
        <Chip x={20} y={340} text="Être rassuré" k={reveal[1]} color={COL.teal} />
        <Chip x={-10} y={480} text="Être reconnu" k={reveal[2]} color={COL.terracotta} />
      </g>
      {beam > 0 ? (
        <g opacity={beam}>
          <path d={`M540 560 L ${300 + Math.sin(c.lt * 1.4) * 140} 1260 L ${640 + Math.sin(c.lt * 1.4) * 140} 1260 Z`} fill="#FFE7A3" opacity={0.35} />
          <circle cx={540} cy={560} r={26} fill="#FFE7A3" />
        </g>
      ) : null}
      {Array.from({ length: 12 }, (_, i) => {
        const y = 1300 - (((c.lt * 60 + i * 97) % 760) + 760) % 760;
        return <circle key={i} cx={120 + ((i * 173) % 860)} cy={y} r={6 + (i % 3) * 3} fill="#fff" opacity={0.35} />;
      })}
    </g>
  );
};

const SceneIceberg: React.FC<{ c: SceneCtx }> = ({ c }) => (
  <Iceberg c={c} reveal={[pop(c, c.w("écouté", 3)), pop(c, c.w("rassuré", 3.6)), pop(c, c.w("reconnu", 4.2))]} pan={0} beam={0} />
);

const SceneDive: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const pan = 260 * ease(interpolate(c.lt, [0, 1.6], [0, 1], clamp));
  return (
    <g>
      <Iceberg c={c} reveal={[1, 1, 1]} pan={pan} beam={fade(c, 0.6, 1.2)} />
      <Chip x={540} y={1130} text="avant le conflit" k={pop(c, c.w("avant", 1.6))} color={COL.mustard} ink={COL.ink} size={34} />
    </g>
  );
};

const SceneUnsafe: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const crack = fade(c, c.w("sécurité", 3) - 0.3, c.w("sécurité", 3) + 0.6);
  return (
    <g>
      <Room />
      <Person who="lea" x={340} y={FLOOR} sitting pose="hug" expr="worried" look={0.4} t={c.lt} scale={0.85} />
      <circle cx={340} cy={FLOOR - 270} r={270} fill="rgba(169,201,227,0.25)" stroke="#A9C9E3" strokeWidth={6} />
      <path d={`M${340 + 190} ${FLOOR - 460} l -40 60 l 30 30 l -50 70`} stroke="#A9C9E3" strokeWidth={6} fill="none" strokeDasharray={260} strokeDashoffset={260 * (1 - crack)} />
      <Person who="sam" x={820} y={FLOOR} pose="cross" expr="neutral" look={-0.6} t={c.lt + 1} scale={0.85} />
      <g transform={`translate(820 250) scale(${pop(c, 0.4)})`}>
        <path d="M0 -70 L 60 -45 L 55 20 Q 40 60 0 80 Q -40 60 -55 20 L -60 -45 Z" fill={COL.sage} />
        <path d="M0 -70 L 10 -20 L -8 10 L 6 40" stroke={COL.cream} strokeWidth={6} fill="none" opacity={crack} />
      </g>
    </g>
  );
};

const SceneDismissed: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const t1 = c.w("ignoré", 2);
  const t2 = c.w("minimisé", 3);
  const shrink = 1 - fade(c, t1, t2 + 0.6) * 0.45;
  return (
    <g>
      <Room />
      <Person who="lea" x={300} y={FLOOR} pose="talk" expr={c.lt > t1 ? "sad" : "talk"} look={1} t={c.lt} scale={0.95} />
      <Person who="sam" x={790} y={FLOOR} pose={c.lt > t1 - 0.3 ? "stop" : "cross"} expr="neutral" look={-1} t={c.lt + 1} scale={0.95} />
      <g opacity={0.4 + 0.6 * shrink}>
        <Bubble x={330} y={420} text="J'ai besoin de te parler…" k={pop(c, 0.3) * shrink} tail="right" size={30} />
      </g>
      <Bubble x={760} y={300} text="Tu exagères." k={pop(c, t1)} tail="left" color={COL.ink} ink="#fff" />
      <Bubble x={780} y={180} text="C'est rien." k={pop(c, t2)} tail="left" color={COL.ink} ink="#fff" />
    </g>
  );
};

const Wall: React.FC<{ c: SceneCtx; built: number; open?: number }> = ({ c, built, open = 0 }) => {
  const bricks = [];
  for (let row = 0; row < 6; row++) {
    for (let col = 0; col < 2; col++) {
      const i = row * 2 + col;
      const at = 0.4 + 0.22 * i;
      const k = built >= 1 ? 1 : c.lt < at ? 0 : spring({ frame: (c.lt - at) * c.fps, fps: c.fps, config: { damping: 14 } });
      const x = 440 + col * 102;
      const y = FLOOR - 70 - row * 80;
      const fall = open * (row + 1) * 30;
      bricks.push(
        <rect
          key={i}
          x={x}
          y={y - (1 - k) * 300 + fall}
          width={98}
          height={74}
          rx={6}
          fill={i % 3 ? "#C2593A" : "#B24F33"}
          opacity={k * (1 - open)}
          transform={open ? `rotate(${(col ? 1 : -1) * open * 40} ${x + 49} ${y + 37})` : undefined}
        />,
      );
    }
  }
  return <g>{bricks}</g>;
};

const SceneWall: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const zip = c.lt > c.w("taire", 1.2);
  return (
    <g>
      <Room />
      <Person who="lea" x={260} y={FLOOR} pose={zip ? "stand" : "zip"} expr="neutral" zipped={zip} look={0.3} t={c.lt} scale={0.9} />
      <Person who="sam" x={830} y={FLOOR} pose="stand" expr="neutral" look={-0.3} t={c.lt + 1} scale={0.9} />
      <Wall c={c} built={0} />
      <Chip x={540} y={200} text="« Plus de dispute »" k={pop(c, c.w("plus", 3))} color={COL.cream} ink={COL.ink} size={34} />
    </g>
  );
};

const ScenePrice: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const snap = fade(c, c.w("lien", 5) - 0.1, c.w("lien", 5) + 0.5);
  const swing = Math.sin(c.lt * 2) * 6;
  return (
    <g>
      <Room />
      <Person who="lea" x={260} y={FLOOR} pose="stand" expr="sad" look={0.3} t={c.lt} scale={0.9} />
      <Person who="sam" x={830} y={FLOOR} pose="stand" expr="sad" look={-0.3} t={c.lt + 1} scale={0.9} />
      <Wall c={c} built={1} />
      <Heart x={260} y={330} s={0.7} color={snap > 0.5 ? "#B8B8C2" : "#E0475E"} />
      <Heart x={830} y={330} s={0.7} color={snap > 0.5 ? "#B8B8C2" : "#E0475E"} />
      <path d={`M300 320 Q 400 ${250 + snap * 80} ${520 - snap * 40} ${300 + snap * 60}`} stroke="#E0475E" strokeWidth={5} fill="none" />
      <path d={`M790 320 Q 680 ${250 + snap * 80} ${560 + snap * 40} ${300 + snap * 60}`} stroke="#E0475E" strokeWidth={5} fill="none" />
      <g transform={`translate(540 430) rotate(${swing})`} opacity={pop(c, c.w("prix", 3.5))}>
        <line x1={0} y1={-80} x2={0} y2={0} stroke={COL.ink} strokeWidth={4} />
        <path d="M-130 0 L 130 0 L 160 70 L 130 220 L -130 220 Z" fill="#FFF8EC" stroke={COL.ink} strokeWidth={5} />
        <circle cx={0} cy={22} r={10} fill={COL.ink} />
        <text x={0} y={95} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill={COL.terracotta}>
          LE PRIX
        </text>
        <text x={0} y={145} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontSize={34} fill={COL.ink} opacity={fade(c, c.w("confiance", 4.2), c.w("confiance", 4.2) + 0.4)}>
          sa confiance
        </text>
        <text x={0} y={190} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontSize={34} fill={COL.ink} opacity={fade(c, c.w("lien", 5), c.w("lien", 5) + 0.4)}>
          votre lien
        </text>
      </g>
    </g>
  );
};

const SceneDoor: React.FC<{ c: SceneCtx }> = ({ c }) => {
  const open = fade(c, 0.2, 1.4);
  const walk = fade(c, 1.0, 2.6);
  const glow = fade(c, 2.8, 4.2);
  return (
    <g>
      <Room />
      <circle cx={540} cy={700} r={420} fill="#FFE3A3" opacity={0.35 * open} />
      <Wall c={c} built={1} open={open} />
      <Person who="lea" x={300} y={FLOOR} pose={glow > 0.4 ? "open" : "stand"} expr={walk > 0.6 ? "happy" : "neutral"} look={1} t={c.lt} scale={0.9} />
      <Person who="sam" x={830 - walk * 300} y={FLOOR} pose="ask" expr="smile" look={-1} t={c.lt + 1} scale={0.9} />
      <Bubble x={560} y={330} text="Et toi… vraiment ?" k={pop(c, 1.6)} tail="down" />
      <Heart x={420} y={220} s={1.2 * pop(c, 3)} op={glow} />
    </g>
  );
};

const SCENES: Record<string, React.FC<{ c: SceneCtx }>> = {
  title: SceneTitle,
  poison: ScenePoison,
  asking: SceneAsking,
  noreturn: SceneNoReturn,
  magnifier: SceneMagnifier,
  gap: SceneGap,
  storm: SceneStorm,
  iceberg: SceneIceberg,
  dive: SceneDive,
  unsafe: SceneUnsafe,
  dismissed: SceneDismissed,
  wall: SceneWall,
  price: ScenePrice,
  door: SceneDoor,
};

const TINT: Record<string, string> = {
  title: "#F7DCD3",
  poison: "#E6DDF2",
  asking: "#DCE9F3",
  noreturn: "#E3E7EE",
  magnifier: "#F8E7C4",
  gap: "#E3EEDF",
  storm: "#E2E4EC",
  iceberg: "#DCEBF5",
  dive: "#CFE1EE",
  unsafe: "#E6DDF2",
  dismissed: "#F7DCD3",
  wall: "#F3DDD2",
  price: "#F1D8CC",
  door: "#FAE8C3",
};

/* ------------------------------------------------------------------ */
/* Captions & composition                                              */
/* ------------------------------------------------------------------ */

const Captions: React.FC<{ s: Sentence; t: number }> = ({ s, t }) => {
  const lt = t - s.start;
  const tokens = s.text.split(/\s+/);
  const times: number[] = [];
  let j = 0;
  for (const tok of tokens) {
    times.push(s.words[j]?.t ?? 99);
    if (s.words[j] && tok.replace(/[^\p{L}']/gu, "").length > 0) j++;
  }
  let current = -1;
  times.forEach((x, i) => {
    if (lt >= x - 0.05) current = i;
  });
  const out = interpolate(t, [s.end + 0.3, s.end + 0.55], [1, 0], clamp);
  return (
    <div
      style={{
        position: "absolute",
        left: 80,
        right: 80,
        top: 1480,
        textAlign: "center",
        fontFamily: SANS,
        fontWeight: 700,
        fontSize: 50,
        lineHeight: 1.32,
        color: COL.ink,
        opacity: out,
      }}
    >
      {tokens.map((tok, i) => (
        <span
          key={i}
          style={{
            color: i === current ? COL.terracotta : COL.ink,
            opacity: lt >= times[i] - 0.05 ? 1 : 0.22,
            marginRight: 12,
            display: "inline-block",
          }}
        >
          {tok}
        </span>
      ))}
    </div>
  );
};

export const Curiosite: React.FC<CuriositeProps> = ({ audioFile, durationSeconds, title, sentences, cta }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const s = sentences.find((x) => t >= x.sceneStart && t < x.sceneEnd) ?? sentences[sentences.length - 1];
  const lt = t - s.sceneStart;
  const offset = s.start - s.sceneStart;
  const w = (prefix: string, fallback = 1) => {
    const hit = s.words.find((x) => x.w.toLowerCase().replace(/[^\p{L}']/gu, "").startsWith(prefix.toLowerCase()));
    return hit ? hit.t + offset : fallback;
  };
  const ctx: SceneCtx = { lt, dur: s.sceneEnd - s.sceneStart, fps, w };
  const Scene = SCENES[s.scene] ?? SceneTitle;
  const enter = spring({ frame: lt * fps, fps, config: { damping: 18, mass: 0.8 } });
  const ctaK = interpolate(t, [cta.start, cta.start + 0.6], [0, 1], clamp);
  const fadeAll = interpolate(t, [0, 0.5, durationSeconds - 0.6, durationSeconds], [0, 1, 1, 0], clamp);
  const progress = Math.min(1, t / cta.start);

  return (
    <AbsoluteFill style={{ background: COL.cream, opacity: fadeAll }}>
      {audioFile ? <Audio src={staticFile(audioFile)} /> : null}
      {/* header */}
      <div style={{ position: "absolute", top: 90, left: 0, right: 0, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 30, letterSpacing: 9, color: COL.navy }}>
        {title.toUpperCase()}
      </div>
      <div style={{ position: "absolute", top: 150, left: 120, right: 120, height: 6, borderRadius: 3, background: "rgba(31,42,68,0.1)" }}>
        <div style={{ width: `${progress * 100}%`, height: "100%", borderRadius: 3, background: COL.terracotta }} />
      </div>
      {/* illustration card */}
      <div
        style={{
          position: "absolute",
          left: 60,
          top: 220,
          width: 960,
          height: 1200,
          borderRadius: 56,
          overflow: "hidden",
          background: TINT[s.scene] ?? "#EEE",
          boxShadow: "0 30px 80px rgba(31,42,68,0.12)",
          transform: `scale(${0.96 + enter * 0.04})`,
          opacity: Math.min(1, enter * 1.6) * (1 - ctaK * 0.85),
        }}
      >
        <svg viewBox="60 0 960 1200" width={960} height={1200}>
          <Scene c={ctx} />
        </svg>
      </div>
      {t < cta.start ? <Captions s={s} t={t} /> : null}
      {/* end card */}
      <AbsoluteFill style={{ opacity: ctaK, justifyContent: "center", alignItems: "center", flexDirection: "column", padding: 120 }}>
        <svg width={200} height={180} viewBox="-80 -90 160 140">
          <path d={HEART} fill="#E0475E" transform={`scale(${0.9 + Math.sin(t * 4) * 0.04})`} />
        </svg>
        <div style={{ fontFamily: SERIF, fontStyle: "italic", fontSize: 96, color: COL.ink, textAlign: "center", lineHeight: 1.15, marginTop: 30 }}>
          Pose une question de plus.
        </div>
        <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 44, color: COL.terracotta, textAlign: "center", marginTop: 50, lineHeight: 1.3 }}>
          {cta.text}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

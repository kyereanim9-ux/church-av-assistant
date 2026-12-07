import { interpolate, spring } from "remotion";
import { COL, Person } from "../curiosite/People";

/* One illustrated scene per role with Léa and Sam (panel 960 × 700,
   floor at y = 640). `beat(i)` is the time (in the section) when sentence i
   starts, so the scenes move with the voice. */

export type SceneCtx = { lt: number; fps: number; beat: (i: number) => number };
type SP = { c: SceneCtx };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => x * x * (3 - 2 * x);
const FLOOR = 640;
const S = 0.72;
const SANS = "Inter, sans-serif";
const HEART = "M0 30 C -30 5 -60 -12 -60 -38 C -60 -62 -32 -74 0 -48 C 32 -74 60 -62 60 -38 C 60 -12 30 5 0 30 Z";

const pop = (c: SceneCtx, at: number, damping = 12) => (c.lt < at ? 0 : spring({ frame: (c.lt - at) * c.fps, fps: c.fps, config: { damping, mass: 0.7 } }));
const ramp = (c: SceneCtx, a: number, b: number) => ease(interpolate(c.lt, [a, b], [0, 1], clamp));

const Heart: React.FC<{ x: number; y: number; s?: number; color?: string; op?: number }> = ({ x, y, s = 1, color = "#e0475e", op = 1 }) => (
  <path d={HEART} transform={`translate(${x} ${y}) scale(${s})`} fill={color} opacity={op} />
);

const Bubble: React.FC<{ x: number; y: number; text: string; k: number; dark?: boolean; size?: number }> = ({ x, y, text, k, dark, size = 30 }) => {
  if (k <= 0.01) return null;
  const w = text.length * size * 0.55 + 56;
  const h = size * 2;
  return (
    <g transform={`translate(${x} ${y}) scale(${k})`} opacity={Math.min(1, k * 1.5)}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={dark ? COL.ink : "#fff"} />
      <path d={`M-12 ${h / 2 - 2} L 0 ${h / 2 + 20} L 12 ${h / 2 - 2} Z`} fill={dark ? COL.ink : "#fff"} />
      <text x={0} y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={size} fill={dark ? "#fff" : COL.ink}>
        {text}
      </text>
    </g>
  );
};

/** Mirror a character horizontally around x (so the reaching hand faces the other way). */
const Flip: React.FC<{ x: number; children: React.ReactNode }> = ({ x, children }) => (
  <g transform={`translate(${x} 0) scale(-1 1) translate(${-x} 0)`}>{children}</g>
);

const Floor: React.FC<{ color?: string }> = ({ color = "rgba(31,42,68,0.07)" }) => <rect x={0} y={FLOOR} width={960} height={60} fill={color} />;

/* ---------------------------------------------------------------- scenes */

const Intro: React.FC<SP> = ({ c }) => {
  const open = ramp(c, 0.3, 1.4);
  const glow = 0.5 + Math.sin(c.lt * 2) * 0.15;
  return (
    <g>
      <Floor />
      <circle cx={480} cy={300} r={150} fill="#ffd27a" opacity={0.25 * open * glow} />
      <g transform={`translate(480 ${320 - open * 20})`}>
        <path d={`M0 0 Q ${-70 * open} -26 ${-140 * open} -10 L ${-140 * open} 80 Q ${-70 * open} 64 0 90 Z`} fill="#fbf4e6" stroke="#b08a4a" strokeWidth={4} />
        <path d={`M0 0 Q ${70 * open} -26 ${140 * open} -10 L ${140 * open} 80 Q ${70 * open} 64 0 90 Z`} fill="#fbf4e6" stroke="#b08a4a" strokeWidth={4} />
        <line x1={0} y1={0} x2={0} y2={90} stroke="#b08a4a" strokeWidth={4} />
      </g>
      <Person who="sam" x={210} y={FLOOR} scale={S} pose={c.lt > c.beat(2) ? "ask" : "stand"} expr="neutral" look={1} t={c.lt} />
      <Person who="lea" x={750} y={FLOOR} scale={S} pose={c.lt > c.beat(2) ? "ask" : "stand"} expr="neutral" look={-1} t={c.lt + 1} />
      {[[300, 150, 0.5], [660, 130, 1.0], [480, 110, 1.6]].map(([x, y, at], i) => (
        <text key={i} x={x} y={y + Math.sin(c.lt * 2 + i) * 8} textAnchor="middle" fontSize={70} fontFamily="serif" fill={i === 2 ? "#b08a4a" : COL.navy} opacity={pop(c, at)}>
          ?
        </text>
      ))}
    </g>
  );
};

const Provide: React.FC<SP> = ({ c }) => {
  const walk = ramp(c, 0.2, 2.0);
  const table = pop(c, c.beat(1) + 0.5);
  const time = pop(c, c.beat(2) + 0.6);
  return (
    <g>
      <Floor />
      <rect x={60} y={170} width={180} height={300} rx={8} fill="#dfe8ee" stroke="#c5d2db" strokeWidth={6} />
      {/* table with bread and cups */}
      <g transform={`translate(480 ${FLOOR}) scale(${table})`}>
        <rect x={-130} y={-180} width={260} height={24} rx={8} fill="#a8703f" />
        <rect x={-110} y={-156} width={18} height={156} fill="#8a5a33" />
        <rect x={92} y={-156} width={18} height={156} fill="#8a5a33" />
        <ellipse cx={-40} cy={-200} rx={50} ry={22} fill="#d9a05b" />
        <path d="M-70 -206 q 10 -8 20 0 M-45 -208 q 10 -8 20 0 M-20 -206 q 10 -8 20 0" stroke="#b07a3b" strokeWidth={4} fill="none" />
        <rect x={40} y={-226} width={34} height={40} rx={6} fill="#fff" stroke={COL.ink} strokeWidth={3} />
        <rect x={86} y={-226} width={34} height={40} rx={6} fill="#fff" stroke={COL.ink} strokeWidth={3} />
      </g>
      <Person who="sam" x={150 + walk * 130} y={FLOOR} scale={S} pose="hold" expr="happy" look={1} t={c.lt} />
      {/* grocery bag in his arms */}
      {c.lt < c.beat(1) + 0.4 ? (
        <g transform={`translate(${150 + walk * 130} ${FLOOR - 250})`}>
          <path d="M-40 0 L 40 0 L 32 90 L -32 90 Z" fill="#c9a06a" />
          <circle cx={-12} cy={-6} r={14} fill="#e0475e" />
          <path d="M8 -4 l 8 -40" stroke="#4f8a46" strokeWidth={8} strokeLinecap="round" />
        </g>
      ) : null}
      <Person who="lea" x={760} y={FLOOR} scale={S} pose={walk > 0.9 ? "open" : "stand"} expr="happy" look={-1} t={c.lt + 1} />
      {/* time & presence */}
      <g transform={`translate(480 150) scale(${time})`} opacity={Math.min(1, time * 1.5)}>
        <circle r={58} fill="#fff" stroke={COL.ink} strokeWidth={6} />
        <line x1={0} y1={0} x2={0} y2={-38} stroke={COL.ink} strokeWidth={6} strokeLinecap="round" transform={`rotate(${c.lt * 60})`} />
        <line x1={0} y1={0} x2={26} y2={0} stroke={COL.ink} strokeWidth={6} strokeLinecap="round" />
        <Heart x={70} y={-50} s={0.45} />
      </g>
    </g>
  );
};

const Protect: React.FC<SP> = ({ c }) => {
  const umb = pop(c, 0.8, 14);
  const flash = (c.lt > 1.2 && c.lt < 1.35) || (c.lt > 5.2 && c.lt < 5.3) ? 1 : 0;
  const ux = 480;
  const uy = 105;
  return (
    <g>
      <rect x={0} y={0} width={960} height={700} fill="#5b6b82" opacity={0.25 + flash * 0.3} />
      <Floor color="rgba(31,42,68,0.15)" />
      <g fill="#8d98ab">
        <circle cx={200} cy={60} r={70} />
        <circle cx={300} cy={40} r={80} />
        <circle cx={700} cy={50} r={80} />
        <circle cx={800} cy={70} r={60} />
      </g>
      {Array.from({ length: 46 }, (_, i) => {
        const x = 20 + ((i * 67) % 920);
        const y = ((c.lt * 520 + i * 113) % 640) + 60;
        const under = umb > 0.6 && Math.abs(x - ux) < 230 && y > uy - 10;
        return under ? null : <line key={i} x1={x} y1={y} x2={x - 8} y2={y + 30} stroke="#9fc3e0" strokeWidth={4} strokeLinecap="round" />;
      })}
      <Person who="lea" x={560} y={FLOOR} scale={S} pose="hug" expr={umb > 0.6 ? "smile" : "worried"} look={-0.5} t={c.lt + 1} />
      <Person who="sam" x={360} y={FLOOR} scale={S} pose="reach" expr="neutral" look={0.6} t={c.lt} />
      <g transform={`translate(${ux} ${uy}) scale(${umb})`}>
        <path d="M-240 40 Q -230 -150 0 -160 Q 230 -150 240 40 Q 190 10 120 40 Q 60 10 0 40 Q -60 10 -120 40 Q -190 10 -240 40 Z" fill={COL.teal} />
        <line x1={0} y1={-160} x2={0} y2={260} stroke={COL.ink} strokeWidth={8} />
      </g>
      {c.lt > c.beat(2) ? <Heart x={480} y={90} s={0.6 * pop(c, c.beat(2) + 0.3)} /> : null}
    </g>
  );
};

const Lead: React.FC<SP> = ({ c }) => {
  const sun = ramp(c, 0, c.beat(2) + 2);
  const gave = c.lt > c.beat(2) + 0.4;
  return (
    <g>
      <rect x={0} y={0} width={960} height={700} fill="#ffd9a6" opacity={0.35 * sun} />
      <circle cx={480} cy={360 - sun * 80} r={90} fill="#ffd27a" opacity={0.9} />
      {gave ? (
        <g opacity={pop(c, c.beat(2) + 0.4)}>
          <rect x={472} y={150 - sun * 80} width={16} height={110} fill="#fff7e0" />
          <rect x={440} y={180 - sun * 80} width={80} height={16} fill="#fff7e0" />
        </g>
      ) : null}
      <path d="M380 700 C 420 600, 520 560, 480 420 L 500 420 C 560 560, 600 600, 640 700 Z" fill="#e8d6b0" />
      <rect x={0} y={420} width={960} height={14} fill="#a9c49a" opacity={0.6} />
      <Person who="sam" x={400} y={FLOOR - 10} scale={S * 0.95} pose="reach" expr="smile" look={1} t={c.lt} />
      <Flip x={640}>
        <Person who="lea" x={640} y={FLOOR + 30} scale={S} pose="reach" expr="happy" look={1} t={c.lt + 1} />
      </Flip>
    </g>
  );
};

const Nurture: React.FC<SP> = ({ c }) => {
  const grow = ramp(c, c.beat(1), c.beat(3) + 1);
  const water = c.lt > c.beat(1) - 0.2 && c.lt < c.beat(3);
  const kid = pop(c, c.beat(2) + 1.2);
  return (
    <g>
      <Floor />
      <Person who="lea" x={300} y={FLOOR} scale={S} pose="hold" expr="smile" look={1} t={c.lt} />
      {/* watering can */}
      <g transform={`translate(400 ${FLOOR - 290}) rotate(${water ? 25 : 0})`}>
        <path d="M-40 -30 L 40 -30 L 36 40 L -36 40 Z" fill={COL.sage} />
        <path d="M40 -10 L 100 -40" stroke={COL.sage} strokeWidth={12} strokeLinecap="round" />
        <path d="M-40 -30 q -26 30 0 60" stroke={COL.sage} strokeWidth={8} fill="none" />
      </g>
      {water
        ? Array.from({ length: 6 }, (_, i) => {
            const y = ((c.lt * 300 + i * 40) % 160) + FLOOR - 300;
            return <circle key={i} cx={510 + i * 6} cy={y} r={5} fill="#7fb3d5" />;
          })
        : null}
      {/* the plant grows into a flower */}
      <g transform={`translate(540 ${FLOOR})`}>
        <path d="M-50 0 L 50 0 L 40 -60 L -40 -60 Z" fill={COL.terracotta} />
        <path d={`M0 -60 L 0 ${-60 - grow * 170}`} stroke="#4f8a46" strokeWidth={9} />
        <ellipse cx={-30} cy={-60 - grow * 80} rx={30 * grow} ry={13 * grow} fill="#6fa95f" transform={`rotate(-30 -30 ${-60 - grow * 80})`} />
        <ellipse cx={30} cy={-60 - grow * 120} rx={30 * grow} ry={13 * grow} fill="#6fa95f" transform={`rotate(30 30 ${-60 - grow * 120})`} />
        {[0, 72, 144, 216, 288].map((a) => (
          <ellipse key={a} cx={0} cy={-60 - grow * 170 - 26 * grow} rx={16 * grow} ry={28 * grow} fill="#f2a6b8" transform={`rotate(${a} 0 ${-60 - grow * 170})`} />
        ))}
        <circle cx={0} cy={-60 - grow * 170} r={14 * grow} fill={COL.mustard} />
      </g>
      {/* a child at her side */}
      <g opacity={Math.min(1, kid * 1.5)}>
        <Person who="sam" x={760} y={FLOOR} scale={S * 0.55 * (0.9 + 0.1 * kid)} pose="open" expr="happy" look={-1} t={c.lt + 2} />
      </g>
      {c.lt > c.beat(3) ? <Heart x={760} y={260} s={0.5 * pop(c, c.beat(3) + 0.3)} /> : null}
    </g>
  );
};

const Build: React.FC<SP> = ({ c }) => {
  const warm = ramp(c, c.beat(2), c.beat(2) + 1.5);
  const chips = ["la paix", "la culture", "l'atmosphère"];
  const fragile = c.lt > c.beat(3) && c.lt < c.beat(4);
  return (
    <g>
      <rect x={0} y={0} width={960} height={700} fill={warm > 0.5 ? "#ffe6b8" : "#dfe6ee"} opacity={0.6} />
      <circle cx={700} cy={300} r={260} fill="#ffd27a" opacity={0.35 * warm} />
      <Floor />
      <rect x={90} y={150} width={160} height={120} rx={6} fill="#fff" stroke="#c9b48a" strokeWidth={8} />
      <path d="M110 250 L 150 200 L 180 230 L 205 205 L 230 250 Z" fill={COL.sage} />
      {/* sofa */}
      <g transform={`translate(420 ${FLOOR})`}>
        <rect x={-170} y={-170} width={340} height={110} rx={30} fill={warm > 0.5 ? "#e2a33e" : "#b9c2cc"} />
        <rect x={-150} y={-90} width={300} height={70} rx={20} fill={warm > 0.5 ? COL.mustard : "#c9d1da"} />
        <ellipse cx={-90} cy={-130} rx={40} ry={30} fill={COL.terracotta} opacity={warm} />
      </g>
      {/* lamp she turns on */}
      <g transform={`translate(700 ${FLOOR})`}>
        <circle cx={0} cy={-330} r={110} fill="#ffe3a3" opacity={0.6 * warm} />
        <rect x={-4} y={-300} width={8} height={300} fill={COL.ink} />
        <path d="M-60 -300 L 60 -300 L 40 -380 L -40 -380 Z" fill={warm > 0.3 ? "#ffd27a" : "#e6dcc8"} />
      </g>
      <Person who="lea" x={790} y={FLOOR} scale={S} pose={c.lt < c.beat(2) + 0.6 && c.lt > c.beat(2) - 0.4 ? "reach" : "stand"} expr="happy" look={-0.6} t={c.lt} />
      {chips.map((ch, i) => {
        const k = pop(c, c.beat(2) + 0.6 + i * 0.7);
        return (
          <g key={ch} transform={`translate(${250 + i * 200} ${120 - i * 10}) scale(${k})`} opacity={Math.min(1, k)}>
            <rect x={-ch.length * 9 - 20} y={-28} width={ch.length * 18 + 40} height={56} rx={28} fill="#fff" />
            <text x={0} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={28} fill={COL.ink}>
              {ch}
            </text>
          </g>
        );
      })}
      {fragile ? <text x={480} y={420} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={44} fill="#b33" opacity={0.85}>bâtir · ou · détruire</text> : null}
    </g>
  );
};

const Respect: React.FC<SP> = ({ c }) => {
  const away = c.lt > c.beat(3) && c.lt < c.beat(4) + 6;
  const disagree = c.lt >= c.beat(4) + 3.2;
  if (c.lt < c.beat(3)) {
    // a man who is not respected stops leading: his compass fades
    const dim = ramp(c, c.beat(1) + 1, c.beat(2) + 2);
    return (
      <g>
        <Floor />
        <Person who="sam" x={480} y={FLOOR} scale={S} pose="sad" expr={dim > 0.5 ? "sad" : "neutral"} look={0} t={c.lt} />
        <g transform="translate(480 120)" opacity={1 - dim * 0.8}>
          <circle r={70} fill="#fff" stroke={COL.teal} strokeWidth={8} />
          <path d="M0 -50 L 14 0 L 0 50 L -14 0 Z" fill={COL.teal} transform={`rotate(${Math.sin(c.lt * 3) * 25 * dim})`} />
        </g>
      </g>
    );
  }
  return (
    <g>
      <Floor />
      {/* window with Sam outside, at work */}
      <rect x={640} y={110} width={250} height={220} rx={10} fill="#dfe8ee" stroke="#c5d2db" strokeWidth={8} />
      {!disagree ? (
        <g transform="translate(765 330) scale(0.32)">
          <Person who="sam" x={0} y={0} pose="hold" expr="neutral" look={-0.5} t={c.lt} />
        </g>
      ) : null}
      {disagree ? (
        <>
          <Person who="sam" x={680} y={FLOOR} scale={S} pose="talk" expr="talk" look={-1} t={c.lt} />
          <Person who="lea" x={300} y={FLOOR} scale={S} pose="ask" expr="smile" look={1} t={c.lt + 1} />
          <Bubble x={300} y={180} text="Je ne suis pas d'accord…" k={pop(c, c.beat(4) + 3.3)} />
          <Bubble x={330} y={80} text="…mais je suis avec toi." k={pop(c, c.beat(4) + 4.6)} />
        </>
      ) : (
        <>
          <Person who="lea" x={300} y={FLOOR} sitting={false} scale={S} pose={away ? "talk" : "stand"} expr={away ? "talk" : "neutral"} look={1} t={c.lt} />
          {/* a friend (simple silhouette) */}
          <g transform={`translate(520 ${FLOOR})`}>
            <rect x={-40} y={-300} width={80} height={300} rx={36} fill="#c7b8d9" />
            <circle cx={0} cy={-340} r={44} fill="#c7b8d9" />
          </g>
          <Bubble x={520} y={160} text="Et ton mari ?" k={pop(c, c.beat(3) + 0.2)} dark />
          <Bubble x={300} y={250} text="Je suis fière de lui." k={pop(c, c.beat(4) + 0.6)} />
        </>
      )}
    </g>
  );
};

const Submit: React.FC<SP> = ({ c }) => {
  const carry = c.lt > c.beat(3) - 0.3 && c.lt < c.beat(4);
  const hand = c.lt >= c.beat(4);
  const check = pop(c, c.beat(5));
  return (
    <g>
      <Floor />
      <Flip x={hand ? 580 : 640}>
        <Person who="sam" x={hand ? 580 : 640} y={FLOOR} scale={S} pose={hand ? "reach" : carry ? "hold" : "stand"} expr={carry ? "worried" : "smile"} look={1} t={c.lt} />
      </Flip>
      {carry ? (
        <g transform={`translate(640 ${FLOOR - 300 + Math.sin(c.lt * 6) * 4})`}>
          <rect x={-70} y={-60} width={140} height={110} rx={8} fill="#c9a06a" stroke="#8a6a48" strokeWidth={5} />
          <line x1={-70} y1={-10} x2={70} y2={-10} stroke="#8a6a48" strokeWidth={5} />
        </g>
      ) : null}
      <Person who="lea" x={300} y={FLOOR} scale={S} pose={hand ? "reach" : "stand"} expr={hand ? "happy" : "neutral"} look={1} t={c.lt + 1} />
      {hand ? <Heart x={430} y={260} s={0.5 * pop(c, c.beat(4) + 0.6)} /> : null}
      {/* "not a blank check" */}
      <g transform={`translate(480 130) scale(${check}) rotate(-4)`} opacity={Math.min(1, check * 1.4)}>
        <rect x={-190} y={-60} width={380} height={120} rx={10} fill="#fff" stroke="#9aa3b5" strokeWidth={4} />
        <text x={-170} y={-22} fontFamily={SANS} fontWeight={800} fontSize={22} fill="#9aa3b5">
          CHÈQUE EN BLANC
        </text>
        <line x1={-150} y1={20} x2={150} y2={20} stroke="#cfd5df" strokeWidth={4} />
        <path d="M-150 -50 L 150 50 M150 -50 L -150 50" stroke="#e0475e" strokeWidth={10} strokeLinecap="round" opacity={ramp(c, c.beat(5) + 0.6, c.beat(5) + 1.1)} />
      </g>
    </g>
  );
};

const End: React.FC<SP> = ({ c }) => {
  const hug = c.lt > c.beat(2);
  const tilt = Math.sin(c.lt * 1.4) * 4 * (1 - ramp(c, 0.5, 2.5));
  return (
    <g>
      <Floor />
      {!hug ? (
        <g transform="translate(480 0)">
          <rect x={-8} y={180} width={16} height={460} fill="#b08a4a" />
          <rect x={-90} y={630} width={180} height={18} rx={6} fill="#b08a4a" />
          <g transform={`rotate(${tilt} 0 200)`}>
            <rect x={-300} y={192} width={600} height={14} rx={6} fill="#b08a4a" />
            {[-280, 280].map((x, i) => (
              <g key={x}>
                <line x1={x} y1={200} x2={x - 70} y2={330} stroke="#b08a4a" strokeWidth={4} />
                <line x1={x} y1={200} x2={x + 70} y2={330} stroke="#b08a4a" strokeWidth={4} />
                <path d={`M${x - 90} 330 Q ${x} 380 ${x + 90} 330 Z`} fill="#d9b26a" />
                <g transform={`translate(${x} 330) scale(0.24)`}>
                  <Person who={i ? "lea" : "sam"} x={0} y={0} pose="stand" expr="smile" look={0} t={c.lt + i} />
                </g>
              </g>
            ))}
          </g>
        </g>
      ) : (
        <>
          <Person who="sam" x={410} y={FLOOR} scale={S} pose="hug" expr="closed" look={1} t={c.lt} />
          <Person who="lea" x={550} y={FLOOR} scale={S} pose="hug" expr="closed" look={-1} t={c.lt + 1} />
          <Heart x={480} y={110} s={0.9 * pop(c, c.beat(2) + 0.3, 9)} />
        </>
      )}
    </g>
  );
};

export const ROLE_SCENES: Record<string, React.FC<SP>> = {
  intro: Intro,
  pourvoir: Provide,
  proteger: Protect,
  diriger: Lead,
  nourrir: Nurture,
  batir: Build,
  respecter: Respect,
  soumettre: Submit,
  fin: End,
};

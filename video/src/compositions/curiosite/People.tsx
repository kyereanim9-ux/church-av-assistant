/* Two original characters, Léa and Sam, in a flat editorial illustration
   style. Drawn around their feet (0,0); a standing figure is ~600 units tall. */

export const COL = {
  cream: "#F6F0E8",
  ink: "#1F2A44",
  terracotta: "#D9734E",
  teal: "#2F6F73",
  mustard: "#E9B44C",
  blush: "#F2C4B5",
  sage: "#9DB89A",
  navy: "#23395B",
  lilac: "#B9A7D6",
  sky: "#A9C9E3",
};

export type Expr = "happy" | "neutral" | "sad" | "talk" | "worried" | "closed" | "smile";
export type PoseName =
  | "stand" | "talk" | "listen" | "ask" | "phone" | "sad" | "cross" | "reach" | "open" | "zip" | "hold" | "hug" | "stop";

type Arm = [number, number]; // [shoulder angle, elbow bend] in degrees, 0 = hanging down
const POSES: Record<PoseName, { l: Arm; r: Arm; head?: number }> = {
  stand: { l: [6, 0], r: [-6, 0] },
  talk: { l: [8, 0], r: [-35, -70] },
  listen: { l: [10, 0], r: [-20, 150], head: 6 },
  ask: { l: [8, 0], r: [-55, -40] },
  phone: { l: [12, -100], r: [-12, 100], head: 16 },
  sad: { l: [3, 0], r: [-3, 0], head: 14 },
  cross: { l: [14, -112], r: [-14, 112] },
  reach: { l: [8, 0], r: [-80, -10] },
  open: { l: [70, 25], r: [-70, -25] },
  zip: { l: [8, 0], r: [-18, 158], head: 4 },
  hold: { l: [16, -82], r: [-16, 82] },
  hug: { l: [40, -100], r: [-40, 100], head: -6 },
  stop: { l: [8, 0], r: [-95, -40] },
};

export type PersonProps = {
  who: "lea" | "sam";
  x: number;
  y: number;
  scale?: number;
  pose?: PoseName;
  expr?: Expr;
  look?: number; // -1 left … 1 right
  sitting?: boolean;
  t?: number; // seconds, for idle motion
  opacity?: number;
  zipped?: boolean;
};

const LOOKS = {
  lea: { skin: "#B97A57", skinShade: "#A2664A", hair: "#2B1D17", top: COL.terracotta, topShade: "#BF5F3D", pants: "#2F3A56", shoe: "#1C2233" },
  sam: { skin: "#F0C7A4", skinShade: "#DDAE8A", hair: "#3A2A20", top: COL.teal, topShade: "#245A5D", pants: "#3B3B48", shoe: "#22222B" },
};

const ArmShape: React.FC<{ x: number; y: number; arm: Arm; side: 1 | -1; sleeve: string; skin: string }> = ({ x, y, arm, side, sleeve, skin }) => (
  <g transform={`translate(${x} ${y}) rotate(${arm[0]})`}>
    <rect x={-16} y={-6} width={32} height={118} rx={16} fill={sleeve} />
    <g transform={`translate(0 106) rotate(${arm[1]})`}>
      <rect x={-14} y={-8} width={28} height={104} rx={14} fill={sleeve} />
      <rect x={-13} y={70} width={26} height={22} rx={8} fill={skin} />
      <circle cx={0} cy={100} r={17} fill={skin} />
    </g>
    {side ? null : null}
  </g>
);

const Face: React.FC<{ expr: Expr; look: number; t: number; dark: string; zipped?: boolean }> = ({ expr, look, t, dark, zipped }) => {
  const ex = look * 9;
  const blink = Math.floor(t * 30) % 110 < 4;
  const eyeY = -572;
  const eyes =
    expr === "closed" || blink ? (
      <g stroke={COL.ink} strokeWidth={4} strokeLinecap="round" fill="none">
        <path d={`M${-30 + ex} ${eyeY} q 10 7 20 0`} />
        <path d={`M${10 + ex} ${eyeY} q 10 7 20 0`} />
      </g>
    ) : expr === "happy" || expr === "smile" ? (
      <g stroke={COL.ink} strokeWidth={4.5} strokeLinecap="round" fill="none">
        <path d={`M${-30 + ex} ${eyeY + 2} q 10 -9 20 0`} />
        <path d={`M${10 + ex} ${eyeY + 2} q 10 -9 20 0`} />
      </g>
    ) : (
      <g fill={COL.ink}>
        <ellipse cx={-20 + ex} cy={eyeY} rx={5.5} ry={7} />
        <ellipse cx={20 + ex} cy={eyeY} rx={5.5} ry={7} />
      </g>
    );
  const brows =
    expr === "sad" || expr === "worried" ? (
      <g stroke={dark} strokeWidth={5} strokeLinecap="round">
        <line x1={-32 + ex} y1={eyeY - 16} x2={-12 + ex} y2={eyeY - 22} />
        <line x1={32 + ex} y1={eyeY - 16} x2={12 + ex} y2={eyeY - 22} />
      </g>
    ) : (
      <g stroke={dark} strokeWidth={5} strokeLinecap="round">
        <line x1={-31 + ex} y1={eyeY - 20} x2={-11 + ex} y2={eyeY - 21} />
        <line x1={11 + ex} y1={eyeY - 21} x2={31 + ex} y2={eyeY - 20} />
      </g>
    );
  const my = -535;
  const mx = ex * 0.8;
  let mouth: React.ReactNode;
  if (zipped) {
    mouth = (
      <g>
        <line x1={-18 + mx} y1={my} x2={18 + mx} y2={my} stroke={COL.ink} strokeWidth={4} />
        {[-12, -4, 4, 12].map((d) => (
          <line key={d} x1={d + mx} y1={my - 5} x2={d + mx} y2={my + 5} stroke={COL.ink} strokeWidth={2.5} />
        ))}
      </g>
    );
  } else if (expr === "talk") {
    const o = 4 + Math.abs(Math.sin(t * 13)) * 9;
    mouth = <ellipse cx={mx} cy={my} rx={11} ry={o} fill="#5A2430" />;
  } else if (expr === "sad") {
    mouth = <path d={`M${-12 + mx} ${my + 4} q 12 -9 24 0`} stroke={COL.ink} strokeWidth={4} fill="none" strokeLinecap="round" />;
  } else if (expr === "worried" || expr === "neutral") {
    mouth = <line x1={-10 + mx} y1={my} x2={10 + mx} y2={my} stroke={COL.ink} strokeWidth={4} strokeLinecap="round" />;
  } else if (expr === "happy") {
    mouth = <path d={`M${-16 + mx} ${my - 4} q 16 18 32 0 z`} fill="#5A2430" />;
  } else {
    mouth = <path d={`M${-13 + mx} ${my - 2} q 13 11 26 0`} stroke={COL.ink} strokeWidth={4} fill="none" strokeLinecap="round" />;
  }
  return (
    <g>
      {brows}
      {eyes}
      <path d={`M${2 + ex * 1.1} ${-560} q -6 14 2 16`} stroke="rgba(0,0,0,0.25)" strokeWidth={3} fill="none" strokeLinecap="round" />
      <circle cx={-34 + ex} cy={-545} r={9} fill={COL.blush} opacity={0.55} />
      <circle cx={34 + ex} cy={-545} r={9} fill={COL.blush} opacity={0.55} />
      {mouth}
    </g>
  );
};

export const Person: React.FC<PersonProps> = ({
  who,
  x,
  y,
  scale = 1,
  pose = "stand",
  expr = "neutral",
  look = 0,
  sitting = false,
  t = 0,
  opacity = 1,
  zipped,
}) => {
  const L = LOOKS[who];
  const P = POSES[pose];
  const breathe = Math.sin(t * 1.8) * 2.5;
  const sway = pose === "talk" ? Math.sin(t * 2.4) * 6 : 0;
  const drop = sitting ? 150 : 0;
  const headTilt = (P.head ?? 0) + Math.sin(t * 0.9) * 1.5;
  const rArm: Arm = pose === "talk" ? [P.r[0] + Math.sin(t * 3) * 10, P.r[1] + Math.sin(t * 3.3) * 12] : P.r;
  return (
    <g transform={`translate(${x} ${y}) scale(${scale})`} opacity={opacity}>
      {/* ground shadow */}
      <ellipse cx={0} cy={4} rx={sitting ? 120 : 95} ry={14} fill="rgba(31,42,68,0.12)" />
      {/* legs */}
      {sitting ? (
        <g>
          <rect x={-58} y={-150} width={52} height={70} rx={24} fill={L.pants} />
          <rect x={6} y={-150} width={52} height={70} rx={24} fill={L.pants} />
          <rect x={-56} y={-110} width={46} height={110} rx={20} fill={L.pants} />
          <rect x={10} y={-110} width={46} height={110} rx={20} fill={L.pants} />
          <ellipse cx={-38} cy={-4} rx={34} ry={14} fill={L.shoe} />
          <ellipse cx={38} cy={-4} rx={34} ry={14} fill={L.shoe} />
        </g>
      ) : (
        <g>
          <rect x={-56} y={-270} width={50} height={262} rx={22} fill={L.pants} />
          <rect x={6} y={-270} width={50} height={262} rx={22} fill={L.pants} />
          <ellipse cx={-36} cy={-6} rx={36} ry={14} fill={L.shoe} />
          <ellipse cx={36} cy={-6} rx={36} ry={14} fill={L.shoe} />
        </g>
      )}
      <g transform={`translate(${sway} ${drop + breathe})`}>
        {/* torso */}
        <path d="M-78 -470 Q -92 -330 -70 -250 L 70 -250 Q 92 -330 78 -470 Q 0 -492 -78 -470 Z" fill={L.top} />
        <path d="M30 -480 Q 86 -420 72 -250 L 70 -250 Q 92 -330 78 -470 Z" fill={L.topShade} opacity={0.6} />
        {who === "lea" ? (
          <path d="M-26 -486 L 0 -440 L 26 -486 Z" fill={L.skin} />
        ) : (
          <path d="M-30 -486 Q 0 -468 30 -486" stroke={L.topShade} strokeWidth={8} fill="none" strokeLinecap="round" />
        )}
        {/* neck */}
        <rect x={-17} y={-512} width={34} height={36} rx={10} fill={L.skinShade} />
        {/* arms */}
        <ArmShape x={-80} y={-458} arm={P.l} side={-1} sleeve={L.top} skin={L.skin} />
        <ArmShape x={80} y={-458} arm={rArm} side={1} sleeve={L.top} skin={L.skin} />
        {pose === "phone" ? (
          <g>
            <rect x={-30} y={-372} width={60} height={92} rx={10} fill={COL.ink} />
            <rect x={-24} y={-366} width={48} height={78} rx={6} fill="#7FB3D5" opacity={0.85} />
          </g>
        ) : null}
        {/* head */}
        <g transform={`rotate(${headTilt} 0 -520)`}>
          {who === "lea" ? (
            <g fill={L.hair}>
              {[[-60, -600, 42], [-30, -640, 46], [15, -648, 46], [55, -615, 42], [70, -570, 32], [-72, -560, 30], [-10, -690, 30], [30, -690, 26]].map(
                ([cx, cy, r], i) => (
                  <circle key={i} cx={cx} cy={cy} r={r} />
                ),
              )}
            </g>
          ) : null}
          <ellipse cx={0} cy={-560} rx={62} ry={70} fill={L.skin} />
          <ellipse cx={-62} cy={-556} rx={11} ry={17} fill={L.skinShade} />
          <ellipse cx={62} cy={-556} rx={11} ry={17} fill={L.skinShade} />
          {who === "lea" ? (
            <path d="M-62 -585 Q -50 -640 0 -638 Q 50 -640 62 -585 Q 30 -610 -8 -606 Q -40 -604 -62 -585 Z" fill={L.hair} />
          ) : (
            <path d="M-66 -560 Q -72 -640 -10 -648 Q 60 -652 68 -575 Q 62 -598 30 -606 Q 0 -592 -36 -604 Q -58 -596 -66 -560 Z" fill={L.hair} />
          )}
          <Face expr={expr} look={look} t={t} dark={L.hair} zipped={zipped} />
        </g>
      </g>
    </g>
  );
};

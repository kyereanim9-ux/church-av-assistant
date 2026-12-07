import { loadFont } from "@remotion/fonts";
import { AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { COL, Person } from "../curiosite/People";
import timeline from "./maison.timeline.json";

/* "La maison qu'on bâtit à deux": a house is built step by step while the
   words of each role appear; the ladder of the twist becomes two pillars.
   No voice-over: on-screen text and soft music. */

const BOOK = "EB Garamond Local";
const HAND = "Caveat Local";
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-400.woff2"), weight: "400" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-600.woff2"), weight: "600" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-italic-400.woff2"), weight: "400", style: "italic" });
loadFont({ family: HAND, url: staticFile("fonts/caveat-700.woff2"), weight: "700" });
const SANS = "Inter, sans-serif";

type Step = { who: "lea" | "sam"; word: string; line: string; part: string };
export type MaisonProps = { audioFile: string; durationSeconds: number; t: Record<string, number>; stepStarts: number[]; steps: Step[] };
export const maisonDefaults = timeline as unknown as MaisonProps;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => x * x * (3 - 2 * x);
const mix = (a: string, b: string, k: number) => {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  return "#" + pa.map((v, i) => Math.round(v + (pb[i] - v) * k).toString(16).padStart(2, "0")).join("");
};

// house geometry (canvas space 1080 × 1920)
const GROUND = 1640;
const HX0 = 300;
const HX1 = 780;
const WALL_TOP = 1290;
const APEX = 1060;

export const Maison: React.FC<MaisonProps> = ({ audioFile, durationSeconds, t: T, stepStarts, steps }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const sp = (at: number, damping = 13) => (t < at ? 0 : spring({ frame: (t - at) * fps, fps, config: { damping, mass: 0.8 } }));
  const ramp = (a: number, b: number) => ease(interpolate(t, [a, b], [0, 1], clamp));
  const stepStart = (part: string) => stepStarts[steps.findIndex((s) => s.part === part)];
  const build = (part: string) => sp(stepStart(part) + 0.9, 15);
  const si = Math.max(0, stepStarts.filter((x) => x <= t).length - 1);
  const cur = t >= T.steps && t < T.twist1 ? steps[si] : null;
  const curLt = cur ? t - stepStarts[si] : 0;
  const STEP = (si + 1 < stepStarts.length ? stepStarts[si + 1] : T.twist1) - stepStarts[si];

  // sky: blueprint → morning → golden → dusk → night
  const blueprint = 1 - ramp(T.foundation - 0.3, T.foundation + 1.6);
  const golden = ramp(T.twist1 - 2, T.twist1 + 2);
  const night = ramp(T.verse - 1, T.verse + 2.5);
  const skyTop = mix(mix("#a9cbe6", "#f2b27a", golden), "#0d1838", night);
  const skyBottom = mix(mix("#f7ecdc", "#ffd9a6", golden), "#2c3f72", night);

  const walls = build("walls");
  const roof = build("roof");
  const path = build("path");
  const garden = build("garden");
  const lights = Math.max(build("lights"), night);
  const door = build("door");
  const keyK = ramp(stepStart("key") + 1.0, stepStart("key") + 3.2);
  const ladder = sp(T.twist1 + 0.4) * (1 - ramp(T.twist2 - 0.2, T.twist2 + 0.9));
  const pillars = ramp(T.twist2 + 0.2, T.twist2 + 1.4);
  const together = ramp(T.twist2 + 0.4, T.twist2 + 2.4);
  const rain = cur?.part === "roof" ? interpolate(curLt, [0.2, 1.0, STEP - 1.2, STEP - 0.4], [0, 1, 1, 0], clamp) : 0;
  const fadeAll = interpolate(t, [0, 0.6, durationSeconds - 0.8, durationSeconds], [0, 1, 1, 0], clamp);

  const samX = 150 + together * 230;
  const leaX = 930 - together * 230;
  const samActive = cur?.who === "sam";
  const leaActive = cur?.who === "lea";

  // text blocks
  const textWin = (a: number, b: number) => interpolate(t, [a, a + 0.5, b - 0.4, b], [0, 1, 1, 0], clamp);
  const introLines: [number, number, React.ReactNode][] = [
    [T.intro1, T.intro2, <>On dit souvent : l'homme <b>pourvoit</b>, <b>protège</b> et <b>guide</b>.</>],
    [T.intro2, T.intro3, <>Et la femme <b>nourrit</b>, <b>bâtit</b>, <b>respecte</b> et <b>fait confiance</b>.</>],
    [T.intro3, T.foundation, <>Mais voici ce que ça veut <i>vraiment</i> dire.</>],
  ];

  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${skyTop} 0%, ${skyBottom} 70%)`, opacity: fadeAll, overflow: "hidden" }}>
      {audioFile ? <Audio src={staticFile(audioFile)} /> : null}

      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {/* stars */}
        {Array.from({ length: 60 }, (_, i) => (
          <circle key={i} cx={(i * 173) % 1080} cy={(i * 97) % 900} r={1.5 + (i % 3)} fill="#fff" opacity={night * (0.4 + 0.6 * Math.abs(Math.sin(t * 1.3 + i)))} />
        ))}
        {/* sun / moon */}
        <circle cx={860} cy={900 - golden * 120 + night * 400} r={70} fill={night > 0.5 ? "#f3f0e4" : "#ffd27a"} opacity={0.9} />
        {/* hills and ground */}
        <path d={`M0 ${GROUND - 120} C 300 ${GROUND - 220}, 700 ${GROUND - 60}, 1080 ${GROUND - 160} L 1080 1920 L 0 1920 Z`} fill={mix(mix("#b9d3a8", "#c8b27a", golden), "#1f2c48", night)} />
        <rect x={0} y={GROUND} width={1080} height={280} fill={mix(mix("#8fb57f", "#a98f5a", golden), "#18223a", night)} />

        {/* blueprint */}
        <g opacity={blueprint}>
          <rect x={0} y={0} width={1080} height={1920} fill="#1f4e86" />
          {Array.from({ length: 28 }, (_, i) => (
            <line key={`h${i}`} x1={0} y1={i * 70} x2={1080} y2={i * 70} stroke="#ffffff" strokeOpacity={0.08} />
          ))}
          {Array.from({ length: 16 }, (_, i) => (
            <line key={`v${i}`} x1={i * 70} y1={0} x2={i * 70} y2={1920} stroke="#ffffff" strokeOpacity={0.08} />
          ))}
          <path
            d={`M${HX0} ${GROUND} L ${HX0} ${WALL_TOP} L 540 ${APEX} L ${HX1} ${WALL_TOP} L ${HX1} ${GROUND} Z M 485 ${GROUND} L 485 ${GROUND - 200} L 595 ${GROUND - 200} L 595 ${GROUND} M 350 1350 h 110 v 110 h -110 Z M 620 1350 h 110 v 110 h -110 Z`}
            fill="none"
            stroke="#e8f1ff"
            strokeWidth={4}
            strokeDasharray={3200}
            strokeDashoffset={3200 * (1 - ramp(0.6, 3.6))}
          />
          <text x={540} y={GROUND + 80} textAnchor="middle" fontFamily={HAND} fontSize={48} fill="#e8f1ff" opacity={ramp(2.5, 3.5)}>
            plan n°1 — notre maison
          </text>
        </g>

        {/* foundation */}
        <g transform={`translate(0 ${(1 - sp(T.foundation + 0.4)) * 80})`} opacity={Math.min(1, sp(T.foundation + 0.4) * 2)}>
          <rect x={HX0 - 40} y={GROUND - 10} width={HX1 - HX0 + 80} height={70} rx={10} fill="#a59d92" />
          <rect x={HX0 - 40} y={GROUND - 10} width={HX1 - HX0 + 80} height={16} fill="#bdb6ab" />
          <text x={540} y={GROUND + 42} textAnchor="middle" fontFamily={BOOK} fontWeight={600} fontSize={40} letterSpacing={14} fill="#fff7e6">
            CHRIST
          </text>
        </g>

        {/* walls rising */}
        <defs>
          <clipPath id="wallClip">
            <rect x={HX0} y={GROUND - 10 - walls * (GROUND - 10 - WALL_TOP)} width={HX1 - HX0} height={walls * (GROUND - 10 - WALL_TOP)} />
          </clipPath>
        </defs>
        <g clipPath="url(#wallClip)">
          <rect x={HX0} y={WALL_TOP} width={HX1 - HX0} height={GROUND - 10 - WALL_TOP} fill={mix("#f2e3cc", "#3a3550", night * 0.6)} />
          {Array.from({ length: 8 }, (_, r) => (
            <line key={r} x1={HX0} x2={HX1} y1={WALL_TOP + 40 * (r + 1)} y2={WALL_TOP + 40 * (r + 1)} stroke="rgba(120,90,60,0.12)" strokeWidth={3} />
          ))}
          {/* windows */}
          {[350, 620].map((x) => (
            <g key={x}>
              <rect x={x} y={1350} width={110} height={110} rx={8} fill={mix("#9cc3dc", "#ffcf6e", lights)} />
              <line x1={x + 55} y1={1350} x2={x + 55} y2={1460} stroke="#fff" strokeWidth={6} />
              <line x1={x} y1={1405} x2={x + 110} y2={1405} stroke="#fff" strokeWidth={6} />
            </g>
          ))}
        </g>
        {/* light spill */}
        <defs>
          <radialGradient id="spill">
            <stop offset="0" stopColor="#ffd27a" stopOpacity="0.55" />
            <stop offset="1" stopColor="#ffd27a" stopOpacity="0" />
          </radialGradient>
        </defs>
        <circle cx={540} cy={1420} r={360} fill="url(#spill)" opacity={lights * 0.6} />

        {/* door */}
        <g opacity={door}>
          <rect x={485} y={GROUND - 210} width={110} height={200} rx={50} fill="#8a5a33" transform={`translate(0 ${(1 - door) * 20})`} />
          <circle cx={575} cy={GROUND - 105} r={7} fill={COL.mustard} />
          <path d="M540 1475 c -12 -14 -32 -2 -20 14 l 20 18 l 20 -18 c 12 -16 -8 -28 -20 -14 z" fill="#e0475e" transform={`scale(${0.6 + door * 0.4})`} style={{ transformOrigin: "540px 1490px" }} />
        </g>

        {/* roof dropping in */}
        <g transform={`translate(0 ${(1 - roof) * -500})`} opacity={Math.min(1, roof * 3)}>
          <path d={`M${HX0 - 60} ${WALL_TOP + 10} L 540 ${APEX} L ${HX1 + 60} ${WALL_TOP + 10} Z`} fill="#b24f33" />
          <path d={`M540 ${APEX} L ${HX1 + 60} ${WALL_TOP + 10} L 540 ${WALL_TOP + 10} Z`} fill="#9a4229" />
          <rect x={660} y={1090} width={50} height={110} fill="#8a3a24" />
        </g>
        {/* rain stops at the roof */}
        {rain > 0
          ? Array.from({ length: 40 }, (_, i) => {
              const x = 120 + ((i * 97) % 840);
              const stop = x > HX0 - 60 && x < HX1 + 60 && roof > 0.8 ? APEX + (Math.abs(x - 540) / 300) * (WALL_TOP - APEX) : GROUND;
              const y = ((t * 900 + i * 131) % 1200) + 200;
              return y < stop ? <line key={i} x1={x} y1={y} x2={x - 6} y2={y + 34} stroke="#9fc3e0" strokeWidth={4} opacity={rain * 0.8} /> : null;
            })
          : null}

        {/* path and lantern */}
        <path d={`M540 ${GROUND + 110} C 520 1750, 600 1800, 560 1920`} stroke="#e8d6b0" strokeWidth={90 * path} fill="none" strokeLinecap="round" opacity={path} />
        <g opacity={path} transform={`translate(800 ${GROUND + 20})`}>
          <rect x={-5} y={-210} width={10} height={210} fill="#3a3550" />
          <rect x={-26} y={-260} width={52} height={60} rx={8} fill={mix("#fff3c4", "#ffd27a", 0.5)} />
          <circle cx={0} cy={-230} r={70} fill="#ffd27a" opacity={0.25 + 0.15 * Math.sin(t * 3)} />
        </g>

        {/* garden */}
        {[[240, 1.0], [205, 0.7], [835, 0.9], [870, 0.6], [350, 0.5], [730, 0.5]].map(([x, s], i) => {
          const g = garden * s;
          return (
            <g key={i} transform={`translate(${x} ${GROUND}) scale(${g})`}>
              <path d="M0 0 C -10 -60, 10 -90, 0 -130" stroke="#4f8a46" strokeWidth={8} fill="none" />
              <ellipse cx={-22} cy={-70} rx={22} ry={11} fill="#6fa95f" transform="rotate(-30 -22 -70)" />
              <ellipse cx={22} cy={-95} rx={22} ry={11} fill="#6fa95f" transform="rotate(30 22 -95)" />
              <circle cx={0} cy={-138} r={16} fill={["#f2a6b8", "#ffd27a", "#f08f6c"][i % 3]} />
            </g>
          );
        })}
        {/* young tree */}
        <g transform={`translate(960 ${GROUND}) scale(${garden})`}>
          <rect x={-10} y={-180} width={20} height={180} fill="#7a5a3a" />
          <circle cx={0} cy={-220} r={80} fill="#7fb06f" />
          <circle cx={-50} cy={-180} r={50} fill="#6fa95f" />
        </g>

        {/* ladder → two pillars */}
        <g opacity={ladder} transform={`translate(540 ${APEX - 60 - (1 - ladder) * 60}) rotate(${pillars * 90})`}>
          <rect x={-70} y={-420} width={14} height={440} fill="#8a6a48" />
          <rect x={56} y={-420} width={14} height={440} fill="#8a6a48" />
          {Array.from({ length: 6 }, (_, i) => (
            <rect key={i} x={-60} y={-400 + i * 72} width={120} height={10} fill="#8a6a48" />
          ))}
          <circle cx={0} cy={-430} r={22} fill={COL.teal} />
          <circle cx={0} cy={-80} r={22} fill={COL.terracotta} />
        </g>
        <g opacity={pillars}>
          {[HX0 + 30, HX1 - 50].map((x, i) => (
            <g key={x} transform={`translate(0 ${(1 - pillars) * 40})`}>
              <rect x={x} y={WALL_TOP + 10} width={20} height={GROUND - WALL_TOP - 20} fill={i ? COL.terracotta : COL.teal} opacity={0.9} />
              <rect x={x - 10} y={WALL_TOP + 4} width={40} height={14} rx={4} fill="#efe6d4" />
              <rect x={x - 10} y={GROUND - 24} width={40} height={14} rx={4} fill="#efe6d4" />
            </g>
          ))}
        </g>

        {/* the couple */}
        <Person who="sam" x={samX} y={GROUND + 40} scale={0.55} pose={samActive ? "reach" : together > 0.5 ? "hold" : "stand"} expr={samActive || together > 0.5 ? "happy" : "smile"} look={1} t={t} />
        <Person who="lea" x={leaX} y={GROUND + 40} scale={0.55} pose={leaActive ? "open" : together > 0.5 ? "hold" : "stand"} expr={leaActive || together > 0.5 ? "happy" : "smile"} look={-1} t={t + 1} />

        {/* the key travels from him to her */}
        {keyK > 0 && keyK < 1.2 ? (
          <g transform={`translate(${200 + keyK * 640} ${1400 - Math.sin(keyK * Math.PI) * 180}) rotate(${keyK * 360})`} opacity={keyK < 1 ? 1 : 0}>
            <circle cx={0} cy={0} r={22} fill="none" stroke={COL.mustard} strokeWidth={10} />
            <rect x={18} y={-5} width={60} height={10} fill={COL.mustard} />
            <rect x={60} y={5} width={8} height={16} fill={COL.mustard} />
          </g>
        ) : null}
        {/* heart over the house at the end */}
        <path
          d="M0 30 C -30 5 -60 -12 -60 -38 C -60 -62 -32 -74 0 -48 C 32 -74 60 -62 60 -38 C 60 -12 30 5 0 30 Z"
          transform={`translate(540 ${APEX - 120}) scale(${sp(T.final + 0.3, 9) * 1.3})`}
          fill="#e0475e"
        />
      </svg>

      {/* header */}
      <div style={{ position: "absolute", top: 90, left: 0, right: 0, textAlign: "center", fontFamily: BOOK, fontWeight: 600, fontSize: 34, letterSpacing: 10, color: night > 0.5 || blueprint > 0.5 ? "#f3ead8" : COL.navy }}>
        LA MAISON QU'ON BÂTIT À DEUX
      </div>

      {/* title */}
      {t < T.intro1 ? (
        <div style={{ position: "absolute", top: 520, left: 80, right: 80, textAlign: "center", opacity: ramp(0.3, 1.2) * (1 - ramp(T.intro1 - 0.5, T.intro1)) }}>
          <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 110, color: "#f3ead8", lineHeight: 1.1 }}>La maison qu'on bâtit à deux</div>
          <div style={{ fontFamily: SANS, fontSize: 32, letterSpacing: 4, color: "#bcd3ee", marginTop: 30 }}>PROVERBES 14:1 · ÉPHÉSIENS 5</div>
        </div>
      ) : null}

      {/* intro lines */}
      {introLines.map(([a, b, node], i) => (
        <div key={i} style={{ position: "absolute", top: 520, left: 90, right: 90, textAlign: "center", fontFamily: BOOK, fontSize: 66, lineHeight: 1.25, color: "#f3ead8", opacity: textWin(a, b) }}>
          {node}
        </div>
      ))}

      {/* foundation */}
      <div style={{ position: "absolute", top: 330, left: 90, right: 90, textAlign: "center", opacity: textWin(T.foundation, T.steps) }}>
        <div style={{ fontFamily: BOOK, fontSize: 70, color: COL.ink }}>Tout commence par la fondation.</div>
        <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 40, color: COL.navy, marginTop: 24, lineHeight: 1.3 }}>
          « Personne ne peut poser un autre fondement que celui qui a été posé, savoir Jésus-Christ. »
        </div>
        <div style={{ fontFamily: SANS, fontSize: 26, letterSpacing: 4, color: COL.navy, marginTop: 14 }}>1 CORINTHIENS 3:11</div>
      </div>

      {/* step word + line */}
      {cur ? (
        <div style={{ position: "absolute", top: 250, left: 80, right: 80, textAlign: "center", opacity: interpolate(curLt, [0, 0.4, STEP - 0.4, STEP], [0, 1, 1, 0], clamp) }}>
          <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 30, letterSpacing: 8, color: cur.who === "sam" ? COL.teal : COL.terracotta }}>
            {cur.who === "sam" ? "LUI" : "ELLE"}
          </div>
          <div
            style={{
              fontFamily: BOOK,
              fontWeight: 600,
              fontSize: cur.word.length > 10 ? 96 : 120,
              letterSpacing: 6,
              color: cur.who === "sam" ? COL.teal : COL.terracotta,
              transform: `scale(${0.9 + 0.1 * sp(stepStarts[si])})`,
              marginTop: 6,
            }}
          >
            {cur.word}
          </div>
          <div style={{ fontFamily: BOOK, fontSize: 54, lineHeight: 1.28, color: COL.ink, marginTop: 18, opacity: interpolate(curLt, [0.5, 1.1], [0, 1], clamp) }}>
            {cur.line}
          </div>
        </div>
      ) : null}

      {/* twist */}
      <div style={{ position: "absolute", top: 300, left: 90, right: 90, textAlign: "center", fontFamily: BOOK, fontSize: 70, lineHeight: 1.25, color: COL.ink, opacity: textWin(T.twist1, T.twist2) }}>
        Ce n'est pas une échelle, où l'un serait au-dessus de l'autre.
      </div>
      <div style={{ position: "absolute", top: 300, left: 90, right: 90, textAlign: "center", fontFamily: BOOK, fontSize: 70, lineHeight: 1.25, color: COL.ink, opacity: textWin(T.twist2, T.verse) }}>
        C'est une maison, où <span style={{ fontFamily: HAND, fontSize: 96, color: COL.terracotta }}>chacun porte un mur.</span>
      </div>

      {/* verse */}
      <div style={{ position: "absolute", top: 330, left: 90, right: 90, textAlign: "center", opacity: textWin(T.verse, T.cta) }}>
        <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 64, lineHeight: 1.25, color: "#f8f1e2" }}>
          « Soumettez-vous les uns aux autres dans la crainte de Christ.{"\u00a0"}»
        </div>
        <div style={{ fontFamily: SANS, fontSize: 30, letterSpacing: 6, color: "#d9c9a6", marginTop: 26 }}>ÉPHÉSIENS 5:21</div>
        <div style={{ fontFamily: HAND, fontSize: 64, color: "#ffd27a", marginTop: 40, opacity: ramp(T.final, T.final + 0.8) }}>Deux rôles. Une même dignité. Un seul amour.</div>
      </div>

      {/* CTA */}
      <div style={{ position: "absolute", top: 380, left: 90, right: 90, textAlign: "center", opacity: textWin(T.cta, durationSeconds + 1) }}>
        <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 76, color: "#f8f1e2", lineHeight: 1.2 }}>Bâtissez-la ensemble.</div>
        <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 42, color: "#ffd27a", marginTop: 30 }}>Partage-la à celui ou celle avec qui tu construis.</div>
      </div>
    </AbsoluteFill>
  );
};

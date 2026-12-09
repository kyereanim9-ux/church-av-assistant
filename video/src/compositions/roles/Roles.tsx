import { loadFont } from "@remotion/fonts";
import { AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ROLE_SCENES } from "./RoleScenes";
import shortTimeline from "./roles-short.timeline.json";
import timeline from "./roles.timeline.json";

/* "Ce que la Bible dit vraiment": the roles of husband and wife, each with
   the verse it comes from (Louis Segond 1910). Editorial design: dark
   background, gold line icons drawing themselves, verse cards. */

const BOOK = "EB Garamond Local";
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-400.woff2"), weight: "400" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-600.woff2"), weight: "600" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-italic-400.woff2"), weight: "400", style: "italic" });
const SANS = "Inter, sans-serif";

type Verse = { ref: string; text: string };
type Sentence = { text: string; start: number; end: number; verse?: Verse; i?: number };
type Section = { id: string; who: string; title: string; icon: string; start: number; end: number; sentences: Sentence[] };
export type RolesProps = { audioFile: string; durationSeconds: number; title: string; sections: Section[] };
export const rolesDefaults = timeline as RolesProps;
export const rolesShortDefaults = shortTimeline as RolesProps;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => x * x * (3 - 2 * x);
const GOLD = "#d9b26a";

const BG: Record<string, [string, string]> = {
  LUI: ["#0d1e30", "#164049"],
  ELLE: ["#26131d", "#4b2620"],
  "": ["#17140f", "#2c2419"],
};
const ACCENT: Record<string, string> = { LUI: "#7fc4c0", ELLE: "#eba486", "": GOLD };

const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mixHex = (a: string, b: string, k: number) =>
  "#" + hex(a).map((v, i) => Math.round(v + (hex(b)[i] - v) * k).toString(16).padStart(2, "0")).join("");

const ICONS: Record<string, string[]> = {
  book: ["M20 50 Q 60 35 100 55 Q 140 35 180 50 L 180 160 Q 140 145 100 165 Q 60 145 20 160 Z", "M100 55 L100 165", "M40 75 Q 65 68 88 78", "M112 78 Q 135 68 160 75"],
  wheat: [
    "M100 190 L100 30",
    "M100 60 q -28 -8 -32 -34 q 26 4 32 34",
    "M100 60 q 28 -8 32 -34 q -26 4 -32 34",
    "M100 95 q -30 -8 -34 -36 q 28 4 34 36",
    "M100 95 q 30 -8 34 -36 q -28 4 -34 36",
    "M100 130 q -30 -8 -34 -36 q 28 4 34 36",
    "M100 130 q 30 -8 34 -36 q -28 4 -34 36",
  ],
  shield: ["M100 20 L 170 45 L 165 110 Q 150 160 100 185 Q 50 160 35 110 L 30 45 Z", "M100 62 L100 140", "M68 96 L132 96"],
  compass: ["M100 20 A 80 80 0 1 1 99.9 20", "M100 38 L116 100 L100 162 L84 100 Z", "M38 100 L58 100", "M142 100 L162 100"],
  sprout: ["M100 180 L100 95", "M100 115 C 60 115 45 85 50 58 C 80 58 100 78 100 115", "M100 98 C 140 98 155 68 150 42 C 120 42 100 62 100 98", "M45 182 Q 100 160 155 182"],
  house: ["M28 100 L100 34 L172 100", "M50 86 L50 176 L150 176 L150 86", "M86 176 L86 126 L114 126 L114 176", "M128 58 L128 34 L146 34 L146 74"],
  laurel: [
    "M78 175 C 36 145 28 88 58 38",
    "M122 175 C 164 145 172 88 142 38",
    "M52 150 q -22 -2 -30 -20 q 22 0 30 20",
    "M42 115 q -22 -6 -26 -26 q 22 4 26 26",
    "M46 78 q -18 -10 -18 -30 q 18 8 18 30",
    "M148 150 q 22 -2 30 -20 q -22 0 -30 20",
    "M158 115 q 22 -6 26 -26 q -22 4 -26 26",
    "M154 78 q 18 -10 18 -30 q -18 8 -18 30",
  ],
  rings: ["M80 65 A 45 45 0 1 1 79.9 65", "M120 65 A 45 45 0 1 1 119.9 65", "M112 52 L120 40 L128 52"],
  scales: [
    "M100 30 L100 172",
    "M62 172 L138 172",
    "M38 58 L162 58",
    "M38 58 L18 112 M38 58 L58 112 M18 112 Q 38 132 58 112",
    "M162 58 L142 112 M162 58 L182 112 M142 112 Q 162 132 182 112",
  ],
};

const Icon: React.FC<{ name: string; draw: number; color: string }> = ({ name, draw, color }) => (
  <svg viewBox="0 0 200 200" width={260} height={260}>
    <circle cx={100} cy={105} r={98} fill={color} opacity={0.06 * draw} />
    {(ICONS[name] ?? []).map((d, i) => {
      const k = Math.min(1, Math.max(0, draw * 1.25 - i * 0.08));
      return (
        <path key={i} d={d} pathLength={1} fill="none" stroke={color} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={1} strokeDashoffset={1 - k} />
      );
    })}
  </svg>
);

export const Roles: React.FC<RolesProps> = ({ audioFile, durationSeconds, title, sections }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const si = Math.max(0, sections.filter((s) => s.start <= t).length - 1);
  const sec = sections[si];
  const lt = t - sec.start;
  const prev = sections[Math.max(0, si - 1)];
  const k = si === 0 ? 1 : ease(interpolate(lt, [0, 1.0], [0, 1], clamp));
  const top = mixHex(BG[prev.who][0], BG[sec.who][0], k);
  const bottom = mixHex(BG[prev.who][1], BG[sec.who][1], k);
  const accent = ACCENT[sec.who];
  const secIn = spring({ frame: lt * fps, fps, config: { damping: 18 } });
  const secOut = interpolate(t, [sec.end - 0.5, sec.end], [1, 0], clamp);
  const draw = ease(interpolate(lt, [0.1, 2.0], [0, 1], clamp));
  const Scene = ROLE_SCENES[sec.id] ?? ROLE_SCENES.intro;

  // current caption (skip the one-word title sentence) and current verse card
  const sentence = sec.sentences.find((s, i) => t >= s.start - 0.1 && t < (sec.sentences[i + 1]?.start ?? sec.end) - 0.15);
  const showCaption = sentence && !(sec.title && sentence === sec.sentences[0]);
  const verses = sec.sentences.filter((s) => s.verse && s.start - 0.2 <= t);
  const vs = verses[verses.length - 1];
  const vk = vs ? spring({ frame: (t - vs.start + 0.2) * fps, fps, config: { damping: 16 } }) : 0;

  const roles = sections.filter((s) => s.title);
  const fade = interpolate(t, [0, 0.8, durationSeconds - 1, durationSeconds], [0, 1, 1, 0], clamp);
  const lastEnd = sections[sections.length - 1].sentences.slice(-1)[0].end;
  const cta = interpolate(t, [lastEnd + 0.4, lastEnd + 1.2], [0, 1], clamp);

  return (
    <AbsoluteFill style={{ background: `linear-gradient(170deg, ${top} 0%, ${bottom} 100%)`, opacity: fade, overflow: "hidden" }}>
      {audioFile ? <Audio src={staticFile(audioFile)} /> : null}
      {/* editorial frame */}
      <div style={{ position: "absolute", inset: 40, border: `1px solid ${GOLD}`, opacity: 0.3, borderRadius: 6 }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 25%, rgba(255,230,180,0.10), transparent 60%)" }} />

      {/* header + progress */}
      <div style={{ position: "absolute", top: 100, left: 0, right: 0, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 28, letterSpacing: 10, color: GOLD }}>
        {title.toUpperCase()}
      </div>
      <div style={{ position: "absolute", top: 160, left: 0, right: 0, display: "flex", justifyContent: "center", gap: 22 }}>
        {roles.map((r) => {
          const done = t >= r.start;
          const active = r.id === sec.id;
          return (
            <div
              key={r.id}
              style={{
                width: active ? 22 : 14,
                height: active ? 22 : 14,
                transform: "rotate(45deg)",
                background: done ? ACCENT[r.who] : "transparent",
                border: `2px solid ${ACCENT[r.who]}`,
                opacity: done ? 1 : 0.4,
                marginTop: active ? 0 : 4,
              }}
            />
          );
        })}
      </div>

      {/* icon + role + title in one row */}
      <div style={{ position: "absolute", top: 220, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 26, opacity: secOut, transform: `translateY(${(1 - secIn) * 20}px)` }}>
        <div style={{ width: 130, height: 130 }}>
          <div style={{ transform: "scale(0.5)", transformOrigin: "0 0" }}>
            <Icon name={sec.icon} draw={draw} color={accent} />
          </div>
        </div>
        <div>
          {sec.who ? <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 26, letterSpacing: 10, color: accent }}>{sec.who}</div> : null}
          <div style={{ fontFamily: BOOK, fontWeight: sec.title ? 600 : 400, fontStyle: sec.title ? "normal" : "italic", fontSize: sec.title ? 84 : 66, letterSpacing: sec.title ? 6 : 0, color: "#fbf4e6", lineHeight: 1.05 }}>
            {sec.title || (sec.id === "intro" ? "Ce que la Bible dit vraiment" : "Deux rôles. Une même valeur.")}
          </div>
        </div>
      </div>

      {/* illustrated scene with Léa and Sam */}
      <div
        style={{
          position: "absolute",
          left: 60,
          top: 390,
          width: 960,
          height: 700,
          borderRadius: 40,
          overflow: "hidden",
          background: sec.who === "LUI" ? "#e4eef0" : sec.who === "ELLE" ? "#f6e6de" : "#f3ead8",
          boxShadow: "0 30px 80px rgba(0,0,0,0.35)",
          opacity: Math.min(1, secIn * 1.5) * secOut,
          transform: `scale(${0.97 + 0.03 * secIn})`,
        }}
      >
        <svg viewBox="0 0 960 700" width={960} height={700}>
          <Scene c={{ lt, fps, beat: (i: number) => (sec.sentences.find((x, j) => (x.i ?? j) >= i)?.start ?? sec.end) - sec.start }} />
        </svg>
      </div>

      {/* caption */}
      {showCaption && sentence ? (
        <div
          key={sentence.start}
          style={{
            position: "absolute",
            top: 1120,
            left: 90,
            right: 90,
            textAlign: "center",
            fontFamily: SANS,
            fontWeight: 600,
            fontSize: sentence.text.length > 110 ? 38 : 44,
            lineHeight: 1.32,
            color: "rgba(255,250,240,0.95)",
            opacity: interpolate(t, [sentence.start - 0.1, sentence.start + 0.25, sentence.end + 0.2, sentence.end + 0.45], [0, 1, 1, 0.0], clamp),
          }}
        >
          {sentence.text}
        </div>
      ) : null}

      {/* verse card */}
      {vs?.verse ? (
        <div
          style={{
            position: "absolute",
            left: 80,
            right: 80,
            bottom: 290,
            background: "#f6efe2",
            borderRadius: 28,
            padding: "50px 44px 30px",
            boxShadow: "0 30px 80px rgba(0,0,0,0.45)",
            opacity: Math.min(1, vk * 1.4) * secOut,
            transform: `translateY(${(1 - vk) * 80}px)`,
          }}
        >
          <div
            style={{
              position: "absolute",
              top: -24,
              left: 40,
              background: accent,
              color: "#13100b",
              fontFamily: SANS,
              fontWeight: 800,
              fontSize: 26,
              letterSpacing: 4,
              padding: "10px 22px",
              borderRadius: 999,
            }}
          >
            {vs.verse.ref.toUpperCase()}
          </div>
          <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: vs.verse.text.length > 120 ? 38 : 44, lineHeight: 1.28, color: "#2a241c" }}>{vs.verse.text}</div>
          <div style={{ fontFamily: SANS, fontSize: 20, letterSpacing: 3, color: "#8a7d68", marginTop: 14, textAlign: "right" }}>LOUIS SEGOND 1910</div>
        </div>
      ) : null}

      {/* end card */}
      {cta > 0 ? (
        <AbsoluteFill style={{ background: `rgba(15,12,8,${0.85 * cta})`, justifyContent: "center", alignItems: "center", flexDirection: "column", padding: 120, opacity: cta }}>
          <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 92, color: "#fbf4e6", textAlign: "center", lineHeight: 1.15 }}>Deux rôles. Une même valeur. Un seul amour.</div>
          <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 42, color: GOLD, marginTop: 50, textAlign: "center" }}>Partage-la à quelqu'un qui bâtit un foyer.</div>
          <div style={{ fontFamily: SANS, fontSize: 24, letterSpacing: 4, color: "#9d8f76", marginTop: 40 }}>VERSETS : LOUIS SEGOND 1910</div>
        </AbsoluteFill>
      ) : null}
    </AbsoluteFill>
  );
};

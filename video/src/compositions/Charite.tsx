import { loadFont } from "@remotion/fonts";
import { AbsoluteFill, Audio, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import timeline from "./charite.timeline.json";

/* "Le test de 1 Corinthiens 13": an animated Bible page (Louis Segond 1910).
   Replace "la charité" with your name and read… then replace it with Jésus. */

// fonts are bundled in public/fonts (Caveat and EB Garamond, SIL Open Font License)
const HAND = "Caveat Local";
const BOOK = "EB Garamond Local";
loadFont({ family: HAND, url: staticFile("fonts/caveat-700.woff2"), weight: "700" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-400.woff2"), weight: "400" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-600.woff2"), weight: "600" });
loadFont({ family: BOOK, url: staticFile("fonts/ebgaramond-italic-400.woff2"), weight: "400", style: "italic" });

type T = Record<string, number>;
export type ChariteProps = {
  audioFile: string;
  durationSeconds: number;
  t: T;
  readStep: number;
  gloryStep: number;
  clauses: string[];
};
export const chariteDefaults = timeline as unknown as ChariteProps;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => x * x * (3 - 2 * x);
const GREEN = "#3f8f4e";
const HL_GREEN = "rgba(150, 214, 120, 0.55)";
const HL_GOLD = "rgba(255, 200, 70, 0.62)";
const GOLD = "#b8860b";
const NAMES = ["Marie", "Kofi", "Lucas", "Aïcha", "Sarah", "David", "Grâce", "Yann"];

/* Verses 4-7, split into clauses. Each clause: slot(s) + text, with the
   original feminine form (charité), an inclusive form (your name) and the
   masculine form (Jésus). */
type Part = { slot: string } | { text: [string, string, string] };
const V4_7: { verse?: number; parts: Part[] }[] = [
  { verse: 4, parts: [{ slot: "La charité" }, { text: [" est patiente, ", " est patient(e), ", " est patient, "] }] },
  { parts: [{ slot: "elle" }, { text: [" est pleine de bonté ; ", " est plein(e) de bonté ; ", " est plein de bonté ; "] }] },
  { parts: [{ slot: "la charité" }, { text: [" n'est point envieuse ; ", " n'est point envieux(se) ; ", " n'est point envieux ; "] }] },
  { parts: [{ slot: "la charité" }, { text: [" ne se vante point, ", " ne se vante point, ", " ne se vante point, "] }] },
  { parts: [{ slot: "elle" }, { text: [" ne s'enfle point d'orgueil, ", " ne s'enfle point d'orgueil, ", " ne s'enfle point d'orgueil, "] }] },
  { verse: 5, parts: [{ slot: "elle" }, { text: [" ne fait rien de malhonnête, ", " ne fait rien de malhonnête, ", " ne fait rien de malhonnête, "] }] },
  { parts: [{ slot: "elle" }, { text: [" ne cherche point son intérêt, ", " ne cherche point son intérêt, ", " ne cherche point son intérêt, "] }] },
  { parts: [{ slot: "elle" }, { text: [" ne s'irrite point, ", " ne s'irrite point, ", " ne s'irrite point, "] }] },
  { parts: [{ slot: "elle" }, { text: [" ne soupçonne point le mal, ", " ne soupçonne point le mal, ", " ne soupçonne point le mal, "] }] },
  {
    verse: 6,
    parts: [
      { slot: "elle" },
      { text: [" ne se réjouit point de l'injustice, mais ", " ne se réjouit point de l'injustice, mais ", " ne se réjouit point de l'injustice, mais "] },
      { slot: "elle" },
      { text: [" se réjouit de la vérité ; ", " se réjouit de la vérité ; ", " se réjouit de la vérité ; "] },
    ],
  },
  {
    verse: 7,
    parts: [
      { slot: "elle" },
      { text: [" excuse tout, ", " excuse tout, ", " excuse tout, "] },
      { slot: "elle" },
      { text: [" croit tout, ", " croit tout, ", " croit tout, "] },
      { slot: "elle" },
      { text: [" espère tout, ", " espère tout, ", " espère tout, "] },
      { slot: "elle" },
      { text: [" supporte tout.", " supporte tout.", " supporte tout."] },
    ],
  },
];

const BEFORE = [
  [1, "Quand je parlerais les langues des hommes et des anges, si je n'ai pas la charité, je suis un airain qui résonne, ou une cymbale qui retentit."],
  [2, "Et quand j'aurais le don de prophétie, la science de tous les mystères et toute la connaissance, quand j'aurais même toute la foi jusqu'à transporter des montagnes, si je n'ai pas la charité, je ne suis rien."],
  [3, "Et quand je distribuerais tous mes biens pour la nourriture des pauvres, quand je livrerais même mon corps pour être brûlé, si je n'ai pas la charité, cela ne me sert de rien."],
] as const;
const AFTER = [
  [8, "La charité ne périt jamais. Les prophéties prendront fin, les langues cesseront, la connaissance disparaîtra."],
  [9, "Car nous connaissons en partie, et nous prophétisons en partie,"],
  [10, "mais quand ce qui est parfait sera venu, ce qui est partiel disparaîtra."],
  [12, "Aujourd'hui nous voyons au moyen d'un miroir, d'une manière obscure, mais alors nous verrons face à face ; aujourd'hui je connais en partie, mais alors je connaîtrai comme j'ai été connu."],
  [13, "Maintenant donc ces trois choses demeurent : la foi, l'espérance, la charité ; mais la plus grande de ces choses, c'est la charité."],
] as const;

const Sup: React.FC<{ n: number }> = ({ n }) => (
  <sup style={{ fontSize: "0.6em", color: "#9a2b2b", fontWeight: 600, marginRight: 3 }}>{n}</sup>
);

/* A boxed word that becomes a name, then "ton prénom", then Jésus */
const Slot: React.FC<{ original: string; t: number; T: T; index: number; fps: number }> = ({ original, t, T, index, fps }) => {
  const box = t < T.boxes ? 0 : spring({ frame: (t - T.boxes - index * 0.04) * fps, fps, config: { damping: 12 } });
  const cap = original[0] === original[0].toUpperCase();
  let content: React.ReactNode = original;
  let hand = false;
  let color = "#2a2520";
  if (t >= T.names && t < T.moi) {
    const k = Math.floor((t - T.names) / 0.42 + index * 0.37) % NAMES.length;
    content = NAMES[k];
    hand = true;
    color = GREEN;
  } else if (t >= T.moi && t < T.jesus) {
    content = cap ? "Ton prénom" : "ton prénom";
    hand = true;
    color = GREEN;
  } else if (t >= T.jesus) {
    content = "Jésus";
    hand = true;
    color = GOLD;
  }
  const strike = t >= T.twist && t < T.jesus ? ease(interpolate(t, [T.twist + 0.4 + index * 0.03, T.twist + 1.2 + index * 0.03], [0, 1], clamp)) : 0;
  const pop = t >= T.jesus ? spring({ frame: (t - T.jesus - index * 0.05) * fps, fps, config: { damping: 9 } }) : 1;
  return (
    <span
      style={{
        position: "relative",
        display: "inline-block",
        padding: "0 6px",
        margin: "0 1px",
        border: `${3 * box}px solid ${t >= T.jesus ? GOLD : GREEN}`,
        borderRadius: 6,
        fontFamily: hand ? HAND : BOOK,
        fontWeight: hand ? 700 : 400,
        fontSize: hand ? "1.12em" : "1em",
        lineHeight: 1,
        color,
        transform: `scale(${0.9 + 0.1 * pop})`,
        background: t >= T.jesus ? "rgba(255, 220, 120, 0.25)" : "transparent",
      }}
    >
      {content}
      {strike > 0 ? (
        <span style={{ position: "absolute", left: 2, top: "52%", height: 4, width: `${strike * 100}%`, background: "#b33", borderRadius: 2, transform: "rotate(-4deg)" }} />
      ) : null}
    </span>
  );
};

const Highlight: React.FC<{ children: React.ReactNode; green: number; gold: number }> = ({ children, green, gold }) => (
  <span
    style={{
      backgroundImage: `linear-gradient(${gold > 0 ? HL_GOLD : HL_GREEN}, ${gold > 0 ? HL_GOLD : HL_GREEN})`,
      backgroundRepeat: "no-repeat",
      backgroundSize: `${Math.max(green, gold) * 100}% 78%`,
      backgroundPosition: "0 60%",
      WebkitBoxDecorationBreak: "clone",
      boxDecorationBreak: "clone",
    }}
  >
    {children}
  </span>
);

const Page: React.FC<{ t: number; T: T; readStep: number; gloryStep: number; fps: number }> = ({ t, T, readStep, gloryStep, fps }) => {
  const form = t >= T.jesus ? 2 : t >= T.moi ? 1 : 0;
  let slotIndex = 0;
  const note = ease(interpolate(t, [T.note, T.note + 2.6], [0, 1], clamp));
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        background: "linear-gradient(90deg, #e9dfcb 0%, #f6efe0 6%, #faf5ea 50%, #f4ecdc 100%)",
        padding: "70px 70px 70px 90px",
        fontFamily: BOOK,
        color: "#2a2520",
        overflow: "hidden",
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", fontSize: 24, letterSpacing: 4, color: "#7a6f60" }}>
        <span>1 CORINTHIENS 13</span>
        <span>1146</span>
      </div>
      <div style={{ textAlign: "center", fontSize: 34, fontVariant: "small-caps", letterSpacing: 3, margin: "34px 0 18px", fontWeight: 600 }}>
        La charité
      </div>
      <div style={{ fontSize: 31, lineHeight: 1.55, textAlign: "justify", hyphens: "auto" }}>
        <span style={{ float: "left", fontSize: 120, lineHeight: 0.85, marginRight: 14, color: "#9a2b2b", fontWeight: 600 }}>13</span>
        {BEFORE.map(([n, txt]) => (
          <span key={n}>
            {n > 1 ? <Sup n={n} /> : null}
            {txt}{" "}
          </span>
        ))}
        {V4_7.map((cl, ci) => {
          const green = t < T.read ? 0 : ease(interpolate(t, [T.read + ci * readStep, T.read + ci * readStep + readStep * 0.55], [0, 1], clamp));
          const gold = t < T.glory ? 0 : ease(interpolate(t, [T.glory + ci * gloryStep, T.glory + ci * gloryStep + 0.4], [0, 1], clamp));
          return (
            <span key={ci}>
              {cl.verse ? <Sup n={cl.verse} /> : null}
              <Highlight green={green} gold={gold}>
                {cl.parts.map((p, pi) =>
                  "slot" in p ? (
                    <Slot key={pi} original={p.slot} t={t} T={T} index={slotIndex++} fps={fps} />
                  ) : (
                    <span key={pi}>{p.text[form]}</span>
                  ),
                )}
              </Highlight>
            </span>
          );
        })}{" "}
        {AFTER.map(([n, txt]) => (
          <span key={n}>
            <Sup n={n} />
            {txt}{" "}
          </span>
        ))}
      </div>
      {/* sticky note */}
      <div
        style={{
          position: "absolute",
          right: 46,
          bottom: 90,
          width: 380,
          padding: "34px 30px 30px",
          background: "linear-gradient(160deg, #fff59a, #f7e46a)",
          boxShadow: "0 14px 28px rgba(60,45,10,0.28)",
          transform: `rotate(3deg) translateY(${(1 - Math.min(1, note * 2.5)) * 60}px)`,
          opacity: Math.min(1, note * 3),
        }}
      >
        <div style={{ position: "absolute", top: -14, left: 130, width: 120, height: 30, background: "rgba(255,255,255,0.55)", transform: "rotate(-3deg)" }} />
        <div style={{ fontFamily: HAND, fontWeight: 700, fontSize: 46, lineHeight: 1.05, color: "#2f6b3a", clipPath: `inset(0 ${100 - Math.min(1, note * 1.15) * 100}% 0 0)` }}>
          Remplace « la charité » par ton prénom… puis lis. ↑
        </div>
      </div>
      {/* gutter shadow */}
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 70, background: "linear-gradient(90deg, rgba(80,60,30,0.28), transparent)" }} />
    </div>
  );
};

/* ------------------------------------------------------------------ */

const Card: React.FC<{ t: number; T: T; clauses: string[]; readStep: number; gloryStep: number; fps: number }> = ({
  t,
  T,
  clauses,
  readStep,
  gloryStep,
  fps,
}) => {
  const read = t >= T.read && t < T.pause;
  const glory = t >= T.glory && t < T.final;
  if (!read && !glory) return null;
  const step = read ? readStep : gloryStep;
  const t0 = read ? T.read : T.glory;
  const i = Math.min(clauses.length - 1, Math.floor((t - t0) / step));
  const lt = t - t0 - i * step;
  const k = spring({ frame: lt * fps, fps, config: { damping: 16 } });
  const out = read ? interpolate(lt, [step - 0.2, step], [1, 0], clamp) : 1;
  const inclusive = clauses[i].replace("patient", "patient(e)").replace("plein de", "plein(e) de").replace("envieux", "envieux(se)");
  return (
    <div
      style={{
        position: "absolute",
        left: 70,
        right: 70,
        top: 1450,
        minHeight: 260,
        borderRadius: 34,
        background: glory ? "rgba(48,36,10,0.82)" : "rgba(20,26,22,0.8)",
        boxShadow: "0 20px 60px rgba(0,0,0,0.35)",
        padding: "36px 44px",
        textAlign: "center",
        opacity: Math.min(1, k * 1.5) * out,
        transform: `translateY(${(1 - k) * 30}px)`,
      }}
    >
      <span
        style={{
          fontFamily: HAND,
          fontWeight: 700,
          fontSize: 76,
          color: glory ? "#ffd36b" : "#a7e08b",
          border: `3px solid ${glory ? "#ffd36b" : "#a7e08b"}`,
          borderRadius: 10,
          padding: "0 14px",
        }}
      >
        {glory ? "Jésus" : "Ton prénom"}
      </span>
      <div style={{ fontFamily: BOOK, fontSize: 58, color: "#fbf6ea", marginTop: 18, lineHeight: 1.2 }}>
        {glory ? clauses[i] : inclusive}
        {glory ? <span style={{ color: "#ffd36b", marginLeft: 16 }}>✓</span> : "."}
      </div>
    </div>
  );
};

const Overlay: React.FC<{ show: number; children: React.ReactNode; top?: number }> = ({ show, children, top = 760 }) =>
  show > 0.01 ? (
    <div style={{ position: "absolute", left: 80, right: 80, top, textAlign: "center", opacity: show, transform: `translateY(${(1 - show) * 20}px)` }}>
      {children}
    </div>
  ) : null;

export const Charite: React.FC<ChariteProps> = ({ audioFile, durationSeconds, t: T, readStep, gloryStep, clauses }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const win = (a: number, b: number, fi = 0.5, fo = 0.5) =>
    interpolate(t, [a, a + fi, b - fo, b], [0, 1, 1, 0], clamp);

  // camera on the page: full page → zoom into verses 4-7 → follow the reading → back out
  const zoomIn = ease(interpolate(t, [T.boxes - 0.6, T.boxes + 1.2], [0, 1], clamp));
  const zoomOut = ease(interpolate(t, [T.final - 0.6, T.final + 1.6], [0, 1], clamp));
  const dim = Math.max(win(T.pause, T.glory, 0.6, 0.8), 0);
  const readP = interpolate(t, [T.read, T.pause], [0, 1], clamp);
  const gloryP = interpolate(t, [T.glory, T.final], [0, 1], clamp);
  const follow = t < T.glory ? readP : gloryP;
  const scale = 1 + (1.12 - 1) * zoomIn * (1 - zoomOut);
  const ty = (-60 - follow * 140) * zoomIn * (1 - zoomOut);
  const shake = (random(`s${Math.floor(frame / 3)}`) - 0.5) * 2;
  const glow = interpolate(t, [T.jesus, T.jesus + 1, T.cta, T.cta + 1], [0, 1, 1, 0.6], clamp);
  const fade = interpolate(t, [0, 0.8, durationSeconds - 1, durationSeconds], [0, 1, 1, 0], clamp);

  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, #4a3b2e 0%, #251c15 75%)", opacity: fade, overflow: "hidden" }}>
      {audioFile ? <Audio src={staticFile(audioFile)} /> : null}
      <div style={{ position: "absolute", top: 90, left: 0, right: 0, textAlign: "center", fontFamily: BOOK, fontSize: 34, letterSpacing: 10, color: "#e9dcc4", opacity: 0.9 }}>
        LE TEST DE 1 CORINTHIENS 13
      </div>
      <div
        style={{
          position: "absolute",
          left: 70,
          top: 190,
          width: 940,
          height: 1560,
          borderRadius: 10,
          boxShadow: `0 40px 90px rgba(0,0,0,0.5), 0 0 ${120 * glow}px rgba(255,210,110,${0.55 * glow})`,
          transform: `translateY(${ty + shake * 0.4}px) scale(${scale}) rotate(${-0.6 + zoomIn * 0.6}deg)`,
          transformOrigin: "50% 45%",
          overflow: "hidden",
        }}
      >
        <Page t={t} T={T} readStep={readStep} gloryStep={gloryStep} fps={fps} />
        <div style={{ position: "absolute", inset: 0, background: "rgba(20,15,10,0.55)", opacity: dim * 0.9 }} />
      </div>
      <Card t={t} T={T} clauses={clauses} readStep={readStep} gloryStep={gloryStep} fps={fps} />

      <Overlay show={win(T.pause + 0.2, T.twist, 0.6, 0.4)} top={640}>
        <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 80, color: "#fbf6ea", lineHeight: 1.2 }}>C'est là que ça coince…</div>
      </Overlay>
      <Overlay show={win(T.meToo, T.twist, 0.4, 0.4)} top={860}>
        <div style={{ fontFamily: HAND, fontWeight: 700, fontSize: 110, color: "#a7e08b", transform: "rotate(-5deg)" }}>Moi aussi.</div>
      </Overlay>
      <Overlay show={win(T.twist, T.jesus + 1.4, 0.5, 0.5)} top={600}>
        <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 72, color: "#fbf6ea" }}>Maintenant… remplace par</div>
      </Overlay>
      <Overlay show={win(T.jesus, T.glory + 0.4, 0.3, 0.5)} top={760}>
        <div style={{ fontFamily: HAND, fontWeight: 700, fontSize: 210, color: "#ffd36b", textShadow: "0 0 50px rgba(255,200,80,0.7)" }}>Jésus</div>
      </Overlay>
      <Overlay show={win(T.final + 0.4, T.cta, 0.7, 0.5)} top={1450}>
        <div style={{ fontFamily: BOOK, fontStyle: "italic", fontSize: 60, color: "#fbf6ea", lineHeight: 1.25, background: "rgba(20,15,10,0.82)", borderRadius: 30, padding: "26px 20px" }}>
          Là où je manque d'amour,
          <br />
          Lui n'en manque jamais.
        </div>
      </Overlay>
      <Overlay show={win(T.final2, T.cta, 0.7, 0.5)} top={1720}>
        <div style={{ fontFamily: HAND, fontWeight: 700, fontSize: 64, color: "#ffd36b", background: "rgba(20,15,10,0.82)", borderRadius: 30, padding: "14px 20px" }}>
          Et Il m'apprend à aimer comme Lui.
        </div>
      </Overlay>
      <Overlay show={win(T.cta, durationSeconds, 0.6, 0.8)} top={1500}>
        <div style={{ background: "rgba(20,15,10,0.8)", borderRadius: 30, padding: "40px 30px" }}>
          <div style={{ fontFamily: HAND, fontWeight: 700, fontSize: 84, color: "#ffd36b" }}>Fais le test.</div>
          <div style={{ fontFamily: BOOK, fontSize: 46, color: "#fbf6ea", marginTop: 10 }}>Partage-le à quelqu'un qui en a besoin.</div>
          <div style={{ fontFamily: BOOK, fontSize: 30, letterSpacing: 4, color: "#cdbd9f", marginTop: 26 }}>1 CORINTHIENS 13:4-7 · LOUIS SEGOND</div>
        </div>
      </Overlay>
    </AbsoluteFill>
  );
};

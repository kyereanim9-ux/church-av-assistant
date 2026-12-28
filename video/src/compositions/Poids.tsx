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
import { poidsData } from "./poidsData";
import { CLAMP, GOLD, SANS, SERIF } from "./Story";

/**
 * « Le poids de ta bénédiction » — un homme fatigué parle à son propre reflet.
 * La nuit, dans sa chambre, il porte un sac lourd et gris. Son reflet, dans un
 * grand miroir doré, lui répond avec la voix de la foi. Au fil du dialogue le
 * sac se change en or et l'aube se lève à la fenêtre.
 */

export type PoidsLine = {
  who: "A" | "B";
  audio: string;
  from: number;
  seconds: number;
  words: [string, number][];
};

export type PoidsData = {
  durationInFrames: number;
  lines: PoidsLine[];
  verses: { ref: string; text: string; from: number; dur: number }[];
};

export type PoidsProps = { data: PoidsData; music: string };

export const poidsDefaults: PoidsProps = {
  data: poidsData,
  music: "poids_musique.wav",
};

const TIRED: Look = {
  skin: "#8d5524",
  hair: "#141414",
  hairStyle: "long",
  shirt: "#2a2a33",
  pants: "#1c1c24",
};
const FAITH: Look = { ...TIRED, shirt: "#efe6d2", pants: "#3a3226" };

const mix = (a: string, b: string, t: number) => {
  const pa = parseInt(a.slice(1), 16);
  const pb = parseInt(b.slice(1), 16);
  const c = [16, 8, 0].map((s) =>
    Math.round(((pa >> s) & 255) * (1 - t) + ((pb >> s) & 255) * t),
  );
  return `rgb(${c[0]},${c[1]},${c[2]})`;
};

/** Which line is playing (or was last heard) at frame f. */
const lineAt = (lines: PoidsLine[], f: number, fps: number) => {
  let last = -1;
  lines.forEach((l, i) => {
    if (f >= l.from) last = i;
  });
  const cur = last >= 0 ? lines[last] : null;
  const playing = cur ? f < cur.from + cur.seconds * fps : false;
  return { index: last, cur, playing };
};

/* ---------- Décor ---------- */

const Room: React.FC<{ dawn: number }> = ({ dawn }) => {
  const f = useCurrentFrame();
  const sky = [
    mix("#0b1026", "#f6a35c", dawn),
    mix("#1d2550", "#ffe3a3", dawn),
  ];
  return (
    <AbsoluteFill>
      {/* wall */}
      <AbsoluteFill
        style={{
          background: `linear-gradient(180deg, ${mix("#15132a", "#4a3a3a", dawn)} 0%, ${mix("#0c0b18", "#2c2224", dawn)} 100%)`,
        }}
      />
      {/* window */}
      <div
        style={{
          position: "absolute",
          left: 90,
          top: 150,
          width: 360,
          height: 440,
          borderRadius: "180px 180px 12px 12px",
          overflow: "hidden",
          border: `14px solid ${mix("#2a2540", "#7a5a40", dawn)}`,
          background: `linear-gradient(180deg, ${sky[0]}, ${sky[1]})`,
          boxShadow: `0 0 ${80 + dawn * 160}px ${mix("#1d2550", "#ffb35c", dawn)}`,
        }}
      >
        {/* stars fade at dawn */}
        {new Array(22).fill(0).map((_, i) => (
          <div
            key={i}
            style={{
              position: "absolute",
              left: random(`sx${i}`) * 330,
              top: random(`sy${i}`) * 300,
              width: 4,
              height: 4,
              borderRadius: 2,
              background: "white",
              opacity:
                (1 - dawn) * (0.4 + 0.6 * Math.abs(Math.sin(f / 25 + i))),
            }}
          />
        ))}
        {/* moon going down, sun coming up */}
        <div
          style={{
            position: "absolute",
            left: 210,
            top: 70 + dawn * 340,
            width: 80,
            height: 80,
            borderRadius: 40,
            background: "#f3f0dc",
            boxShadow: "0 0 40px #f3f0dc",
            opacity: 1 - dawn,
          }}
        />
        <div
          style={{
            position: "absolute",
            left: 110,
            top: 460 - dawn * 230,
            width: 130,
            height: 130,
            borderRadius: 65,
            background: "#fff1b8",
            boxShadow: "0 0 90px 30px #ffd36b",
            opacity: dawn,
          }}
        />
        {/* window bars */}
        <div
          style={{
            position: "absolute",
            left: 158,
            top: 0,
            width: 14,
            height: "100%",
            background: mix("#2a2540", "#7a5a40", dawn),
          }}
        />
        <div
          style={{
            position: "absolute",
            top: 250,
            left: 0,
            height: 14,
            width: "100%",
            background: mix("#2a2540", "#7a5a40", dawn),
          }}
        />
      </div>
      {/* light beam on the floor at dawn */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 520,
          width: 900,
          height: 1100,
          background:
            "linear-gradient(160deg, rgba(255,210,130,0.35), rgba(255,210,130,0) 70%)",
          clipPath: "polygon(10% 0, 40% 0, 95% 100%, 0 100%)",
          opacity: dawn,
        }}
      />
      {/* floor */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 1430,
          bottom: 0,
          background: `linear-gradient(180deg, ${mix("#1a1626", "#5a4030", dawn)}, ${mix("#0a0910", "#2a1c16", dawn)})`,
        }}
      />
    </AbsoluteFill>
  );
};

/** The heavy sack: grey stone that slowly turns to glowing gold. */
const Sack: React.FC<{ gold: number; glow: number }> = ({ gold, glow }) => {
  const f = useCurrentFrame();
  const body = mix("#55535c", "#e8b84a", gold);
  const dark = mix("#3a3940", "#b07d22", gold);
  return (
    <svg
      width={300}
      height={300}
      viewBox="0 0 200 200"
      style={{
        position: "absolute",
        left: 380,
        top: 1150,
        overflow: "visible",
        filter: `drop-shadow(0 0 ${glow * 50}px rgba(255,200,90,${glow}))`,
      }}
    >
      <ellipse cx="100" cy="188" rx="86" ry="12" fill="rgba(0,0,0,0.35)" />
      <path
        d="M30 180 Q10 110 55 70 L70 45 Q100 30 130 45 L145 70 Q190 110 170 180 Z"
        fill={body}
        stroke={dark}
        strokeWidth="5"
      />
      <path
        d="M70 48 Q100 62 130 48"
        stroke={dark}
        strokeWidth="8"
        fill="none"
      />
      {/* stone cracks fade away, gold sparkles appear */}
      <g opacity={1 - gold} stroke="#2c2b31" strokeWidth="3" fill="none">
        <path d="M60 110 L80 125 L72 150" />
        <path d="M130 100 L120 130 L140 150" />
      </g>
      {gold > 0.3
        ? new Array(7).fill(0).map((_, i) => {
            const a = (f / 40 + i) * 0.9;
            return (
              <path
                key={i}
                transform={`translate(${100 + Math.cos(a * 1.7 + i) * 70}, ${100 + Math.sin(a + i * 2) * 70}) scale(${0.6 + 0.4 * Math.sin(f / 8 + i)})`}
                d="M0 -9 L2 -2 L9 0 L2 2 L0 9 L-2 2 L-9 0 L-2 -2 Z"
                fill="#fff6c8"
                opacity={(gold - 0.3) * 1.4}
              />
            );
          })
        : null}
      {/* "+" of blessing */}
      <g opacity={glow} fill="#fff8e0">
        <rect x="94" y="95" width="12" height="50" rx="3" />
        <rect x="80" y="108" width="40" height="12" rx="3" />
      </g>
    </svg>
  );
};

/** Tall oval mirror with the "faith" reflection inside. */
const Mirror: React.FC<{
  speaking: boolean;
  glow: number;
  mood: "neutral" | "happy";
  dawn: number;
}> = ({ speaking, glow, mood, dawn }) => {
  const f = useCurrentFrame();
  const w = 470;
  const h = 1000;
  return (
    <div
      style={{
        position: "absolute",
        left: 570,
        top: 470,
        width: w,
        height: h,
      }}
    >
      {/* halo */}
      <div
        style={{
          position: "absolute",
          inset: -60,
          borderRadius: "50%",
          background: `radial-gradient(ellipse, rgba(255,200,110,${0.12 + glow * 0.35}) 0%, rgba(255,200,110,0) 70%)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          borderRadius: "50%",
          overflow: "hidden",
          border: "18px solid #c99a3c",
          boxShadow: `0 0 0 6px #7a5718, inset 0 0 60px rgba(0,0,0,0.6), 0 0 ${30 + glow * 90}px rgba(255,190,90,${0.3 + glow * 0.5})`,
          background: `radial-gradient(ellipse at 50% 35%, ${mix("#3a2f4a", "#ffe6b0", 0.35 + dawn * 0.4)} 0%, ${mix("#15122a", "#8a5a3a", 0.3 + dawn * 0.5)} 80%)`,
        }}
      >
        {/* reflected person (mirrored) */}
        <div
          style={{
            position: "absolute",
            left: (w - 36 - 0.588 * 860) / 2,
            top: 170,
            transform: "scaleX(-1)",
          }}
        >
          <Person
            look={FAITH}
            pose={speaking ? "point" : "idle"}
            height={860}
            offset={37}
            talking={speaking}
            mood={mood}
          />
        </div>
        {/* glass sheen */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            background:
              "linear-gradient(115deg, rgba(255,255,255,0) 30%, rgba(255,255,255,0.13) 42%, rgba(255,255,255,0) 52%)",
            transform: `translateX(${Math.sin(f / 90) * 30}px)`,
          }}
        />
      </div>
      {/* top ornament */}
      <svg
        width={120}
        height={70}
        viewBox="0 0 120 70"
        style={{ position: "absolute", left: w / 2 - 60, top: -48 }}
      >
        <path
          d="M60 5 Q75 30 110 40 Q75 48 60 68 Q45 48 10 40 Q45 30 60 5 Z"
          fill="#d6a849"
          stroke="#7a5718"
          strokeWidth="3"
        />
      </svg>
    </div>
  );
};

/* ---------- Textes ---------- */

const Captions: React.FC<{ data: PoidsData }> = ({ data }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { cur, playing } = lineAt(data.lines, f, fps);
  if (!cur || !playing) return null;
  const t = (f - cur.from) / fps;
  let wi = 0;
  cur.words.forEach(([, s], i) => {
    if (t >= s) wi = i;
  });
  // chunks of words that break on punctuation or after 6 words
  const chunks: number[][] = [];
  let c: number[] = [];
  cur.words.forEach(([w], i) => {
    c.push(i);
    if (c.length >= 6 || /[.,?!…]$/.test(w)) {
      chunks.push(c);
      c = [];
    }
  });
  if (c.length) chunks.push(c);
  const chunk = chunks.find((ch) => ch.includes(wi)) ?? chunks[0];
  const isB = cur.who === "B";
  return (
    <div
      style={{
        position: "absolute",
        left: 60,
        right: 60,
        top: 1560,
        textAlign: "center",
      }}
    >
      <div
        style={{
          display: "inline-block",
          fontFamily: SANS,
          fontSize: 30,
          letterSpacing: 6,
          fontWeight: 700,
          color: isB ? GOLD : "#a5b4fc",
          marginBottom: 14,
          textTransform: "uppercase",
        }}
      >
        {isB ? "Mon reflet" : "Moi"}
      </div>
      <div>
        <span
          style={{
            display: "inline-block",
            padding: "16px 30px",
            borderRadius: 30,
            background: "rgba(10,8,22,0.62)",
            fontFamily: SANS,
            fontSize: 60,
            fontWeight: 800,
            lineHeight: 1.25,
          }}
        >
          {chunk.map((i) => (
            <span
              key={i}
              style={{
                color:
                  i === wi
                    ? isB
                      ? GOLD
                      : "#c7d2fe"
                    : i < wi
                      ? "white"
                      : "rgba(255,255,255,0.55)",
              }}
            >
              {cur.words[i][0]}{" "}
            </span>
          ))}
        </span>
      </div>
    </div>
  );
};

const VerseCard: React.FC<{ refText: string; text: string; dur: number }> = ({
  refText,
  text,
  dur,
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inS = spring({ frame: f, fps, config: { damping: 200 } });
  const out = interpolate(f, [dur - 15, dur], [1, 0], CLAMP);
  return (
    <AbsoluteFill
      style={{
        background: `rgba(6,5,14,${0.72 * Math.min(inS, out)})`,
        justifyContent: "center",
        alignItems: "center",
        opacity: out,
      }}
    >
      <div
        style={{
          width: 880,
          padding: "70px 60px",
          borderRadius: 40,
          border: `3px solid ${GOLD}`,
          background:
            "linear-gradient(180deg, rgba(40,30,20,0.92), rgba(20,14,10,0.92))",
          boxShadow: "0 0 80px rgba(252,211,77,0.35)",
          textAlign: "center",
          transform: `translateY(${(1 - inS) * 60}px) scale(${0.94 + inS * 0.06})`,
          opacity: inS,
        }}
      >
        <div style={{ fontSize: 70, marginBottom: 10 }}>📖</div>
        <div
          style={{
            fontFamily: SERIF,
            fontSize: 58,
            lineHeight: 1.35,
            color: "white",
            fontStyle: "italic",
          }}
        >
          « {text} »
        </div>
        <div
          style={{
            marginTop: 34,
            fontFamily: SANS,
            fontSize: 38,
            fontWeight: 700,
            letterSpacing: 4,
            color: GOLD,
          }}
        >
          {refText.toUpperCase()}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Title: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 200 } });
  const out = interpolate(f, [len - 18, len], [1, 0], CLAMP);
  return (
    <AbsoluteFill
      style={{
        background: `rgba(5,4,12,${0.8 * out})`,
        justifyContent: "center",
        alignItems: "center",
        opacity: out,
      }}
    >
      <div
        style={{
          textAlign: "center",
          transform: `scale(${0.9 + s * 0.1})`,
          opacity: s,
        }}
      >
        <div
          style={{
            fontFamily: SANS,
            fontSize: 34,
            letterSpacing: 10,
            color: "#a5b4fc",
            marginBottom: 24,
          }}
        >
          UNE CONVERSATION AVEC MOI-MÊME
        </div>
        <div
          style={{
            fontFamily: SERIF,
            fontSize: 110,
            lineHeight: 1.1,
            color: "white",
          }}
        >
          Le poids de
          <br />
          <span style={{ color: GOLD }}>ta bénédiction</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Outro: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 200 } });
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div
        style={{
          position: "absolute",
          top: 1540,
          left: 70,
          right: 70,
          textAlign: "center",
          opacity: s,
          transform: `translateY(${(1 - s) * 40}px)`,
        }}
      >
        <span
          style={{
            display: "inline-block",
            padding: "26px 36px",
            borderRadius: 30,
            background: "rgba(10,8,22,0.62)",
            fontFamily: SERIF,
            fontSize: 60,
            lineHeight: 1.25,
            color: "white",
          }}
        >
          Ne confonds pas le poids de ta bénédiction{" "}
          <span style={{ color: GOLD }}>avec son absence.</span>
        </span>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- Composition ---------- */

export const Poids: React.FC<PoidsProps> = ({ data, music }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { lines, verses } = data;
  const { index, cur, playing } = lineAt(lines, f, fps);
  const n = lines.length;

  // progress of the story: the sack turns to gold as the reflection speaks
  const lastB = lines.map((l) => l.who).lastIndexOf("B");
  const goldStart = lines[3].from;
  const goldEnd = lines[lastB].from + lines[lastB].seconds * fps;
  const gold = interpolate(f, [goldStart, goldEnd], [0, 1], CLAMP);
  const glow = interpolate(
    f,
    [lines[lastB].from + 2.5 * fps, lines[lastB].from + 4 * fps],
    [0, 1],
    CLAMP,
  );
  const dawn = interpolate(
    f,
    [lines[8].from, lines[n - 1].from + 2 * fps],
    [0, 1],
    CLAMP,
  );

  const aTalking = playing && cur?.who === "A";
  const bTalking = playing && cur?.who === "B";
  const mood = index >= n - 1 ? "happy" : index >= 8 ? "neutral" : "sad";
  // the tired man slowly straightens up
  const slump = interpolate(
    f,
    [lines[8].from, lines[n - 1].from],
    [7, 0],
    CLAMP,
  );
  const mirrorGlow = (bTalking ? 0.7 : 0.2) + glow * 0.3;

  return (
    <AbsoluteFill style={{ background: "#0b0a16" }}>
      <Audio src={staticFile(music)} volume={0.22} />
      <Room dawn={dawn} />
      <Mirror
        speaking={bTalking}
        glow={Math.min(1, mirrorGlow)}
        mood={index >= 8 ? "happy" : "neutral"}
        dawn={dawn}
      />
      {/* the tired man, seen from the side of the mirror */}
      <div
        style={{
          position: "absolute",
          left: 20,
          top: 560,
          transform: `rotate(${slump}deg)`,
          transformOrigin: "50% 100%",
          filter: `brightness(${0.75 + dawn * 0.3})`,
        }}
      >
        <Person
          look={TIRED}
          pose={index === n - 1 ? "cheer" : "idle"}
          height={900}
          talking={aTalking}
          mood={mood}
        />
      </div>
      <Sack gold={gold} glow={glow} />
      {lines.map((l, i) => (
        <Sequence
          key={i}
          from={l.from}
          durationInFrames={Math.ceil(l.seconds * fps) + 5}
        >
          <Audio src={staticFile(l.audio)} />
        </Sequence>
      ))}
      <Captions data={data} />
      {verses.map((v, i) => (
        <Sequence key={i} from={v.from} durationInFrames={v.dur}>
          <VerseCard refText={v.ref} text={v.text} dur={v.dur} />
        </Sequence>
      ))}
      <Sequence durationInFrames={lines[0].from}>
        <Title len={lines[0].from} />
      </Sequence>
      <Sequence
        from={lines[n - 1].from + Math.ceil(lines[n - 1].seconds * fps) + 6}
      >
        <Outro />
      </Sequence>
    </AbsoluteFill>
  );
};

# Vidéos spéciales courtes (même moteur que la saison 2).
# python3 build_audio.py 51   (EP_MODULE=speciaux)

N, M, G = "N", "M", "G"
VL = "LUMIÈRE POUR TON CŒUR"


def hdr(big):
    return {"label": "LUMIÈRE POUR TON CŒUR", "big": big, "accent": ""}


EPISODES = [
  # ---------- « Pardon, ne te fâche pas » ----------
  {
    "num": 51, "title": "Pour ton couple", "header": hdr("CONSOLER"), "verseLabel": VL,
    "hook": "Tu sais pourquoi il ne sait dire que « Pardon, ne te fâche pas » ?",
    "coverLines": [["POURQUOI IL NE SAIT DIRE", "#fff", 64], ["QUE « PARDON,", "#f0a540", 84], ["NE TE FÂCHE PAS » ?", "#f0a540", 84]],
    "cover": {"scene": "room", "chars": [{"who": "M", "expr": "worried", "look": 0.8}, {"who": "G", "expr": "angry", "look": -0.6, "arms": "cross"}]},
    "shots": [
      {"scene": "room", "chars": [{"who": "M", "expr": "worried", "look": 0.8, "arms": "gesture"}, {"who": "G", "expr": "angry", "look": -0.6, "arms": "cross"}], "tension": True,
       "lines": [{"who": G, "text": "Tu ne comprends jamais rien !"}, {"who": M, "text": "Pardon… Ne te fâche pas."}], "post": 0.7, "nosplit": True},
      {"scene": "black", "label": "Quand il était petit", "min": 3,
       "lines": [{"who": N, "text": "Quand il pleurait, on lui disait : un garçon, ça ne pleure pas."}], "post": 0.4, "stampEnd": "« Sois fort. »"},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "neutral", "look": 0.2, "prop": "phone"}], "label": "Puis il a grandi",
       "lines": [{"who": N, "text": "Puis il a grandi. Trouve un travail. Paie les factures. Débrouille-toi."}], "post": 0.3},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "sad", "arms": "face"}],
       "lines": [{"who": N, "text": "Personne ne lui a jamais demandé : est-ce que tu es fatigué ?"}], "post": 0.6},
      {"scene": "black",
       "lines": [{"who": N, "text": "Alors comment consoler…"}, {"who": N, "text": "quand on n'a jamais été consolé ?"}], "post": 0.5},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "cry", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": G, "text": "Viens là. Toi aussi, tu as le droit d'être fatigué."}], "post": 1.2},
      {"scene": "end", "q": "Envoie-la à ton mari.\nSans rien dire.", "c": "Et écris OUI si c'est lui", "next": "Abonne-toi pour ton couple",
       "say": "Envoie-la à ton mari. Sans rien dire."},
    ],
  },
  # ---------- « Je ne ressens plus rien » ----------
  {
    "num": 52, "title": "Pour ton couple", "header": hdr("LE CHOIX"), "verseLabel": VL,
    "hook": "Elle lui a dit : «\u00a0Je ne ressens plus rien.\u00a0» Voici ce qu'il a fait.",
    "coverLines": [["« JE NE RESSENS", "#fff", 80], ["PLUS RIEN. »", "#fff", 90], ["CE QU'IL A FAIT ENSUITE", "#f0a540", 64]],
    "cover": {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "shocked", "look": 0.8}, {"who": "G", "expr": "sad", "look": -1}]},
    "shots": [
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "shocked", "look": 0.8}, {"who": "G", "expr": "sad", "look": -1, "arms": "cross"}], "tension": True,
       "lines": [{"who": G, "text": "Je crois que je ne ressens plus rien pour toi."}], "post": 1.4, "stampEnd": "Silence."},
      {"scene": "black",
       "lines": [{"who": N, "text": "Il aurait pu partir. Beaucoup partent."}], "post": 0.4},
      {"scene": "room", "warm": True, "label": "Le lendemain", "chars": [{"who": "M", "expr": "soft", "look": 0.8, "pose": "stand", "arms": "gesture", "enter": "left"}, {"who": "G", "expr": "shocked", "look": -0.6}],
       "lines": [{"who": N, "text": "Le lendemain, il lui a apporté son café. Sans un mot."}], "post": 0.3},
      {"scene": "room", "night": True, "label": "Jour 12", "chars": [{"who": "M", "expr": "pray", "arms": "pray"}, {"who": "G", "expr": "worried", "look": -0.6}],
       "lines": [{"who": M, "text": "Seigneur, je te confie ma femme. Garde son cœur."}], "post": 0.4},
      {"scene": "black", "min": 2.4,
       "lines": [{"who": N, "text": "Un feu ne s'éteint pas parce qu'il fait froid."}, {"who": N, "text": "Il s'éteint quand plus personne n'ajoute de bois."}], "post": 0.5},
      {"scene": "room", "warm": True, "label": "Jour 40", "chars": [{"who": "M", "expr": "soft", "look": 0.8}, {"who": "G", "expr": "cry", "look": -0.8, "arms": "face"}],
       "lines": [{"who": G, "text": "Je ne sais pas quand c'est revenu…"}], "post": 0.3},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "cry", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": M, "text": "Moi, je n'ai jamais arrêté de te choisir."}], "post": 1.3, "stampEnd": "L'amour est un choix."},
      {"scene": "end", "q": "Envoie-la à ton conjoint.\nSans rien dire.", "c": "Et écris JE CHOISIS", "next": "Abonne-toi pour ton couple",
       "say": "Envoie-la à ton conjoint. Et écris : je choisis."},
    ],
  },
]

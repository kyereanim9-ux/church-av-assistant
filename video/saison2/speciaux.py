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
]

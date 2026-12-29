# Semaine 1, version courte (15-25 s) : même histoire, coupée au cœur.
# Accroche dès la 1re image, une seule chute, puis un appel au partage et une question
# à laquelle on répond en un mot. Le verset passe dans la légende.
# python3 build_audio.py 41 ...   (EP_MODULE=semaine1_court)

N, M, G = "N", "M", "G"
VL = "LUMIÈRE POUR TON CŒUR"
SUB = "Pour ton couple"
SHARE = "Envoie-la à ton conjoint"


def hdr(big):
    return {"label": "LUMIÈRE POUR TON CŒUR", "big": big, "accent": ""}


EPISODES = [
  # ---------- Jour 1 : le silence ----------
  {
    "num": 41, "title": SUB, "header": hdr("LE SILENCE"), "verseLabel": VL,
    "hook": "Mariés depuis 7 ans. Ce soir, ils ont dîné comme deux étrangers.",
    "coverLines": [["MARIÉS DEPUIS 7 ANS.", "#fff", 70], ["CE SOIR, ILS ONT DÎNÉ", "#fff", 70], ["COMME DEUX ÉTRANGERS", "#f0a540", 76]],
    "cover": {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "neutral", "prop": "phone"}, {"who": "G", "expr": "sad", "prop": "phone"}]},
    "shots": [
      {"scene": "room", "night": True, "table": True, "chars": [{"who": "M", "expr": "cold", "look": 0.3}, {"who": "G", "expr": "neutral", "look": -0.3, "arms": "gesture"}],
       "lines": [{"who": G, "text": "Ça s'est bien passé, le travail ?"}, {"who": M, "text": "Comme d'habitude."}], "post": 0.3, "nosplit": True},
      {"scene": "room", "night": True, "table": True, "chars": [{"who": "M", "expr": "neutral", "prop": "phone"}, {"who": "G", "expr": "sad", "prop": "phone"}], "glow": True, "tension": True,
       "lines": [{"who": N, "text": "Puis chacun est retourné sur son téléphone."}], "post": 0.6, "stampEnd": "Le silence."},
      {"scene": "black",
       "lines": [{"who": N, "text": "Un couple ne meurt pas d'une dispute."}, {"who": N, "text": "Il s'éteint dans le silence."}], "post": 0.3},
      {"scene": "room", "warm": True, "table": True, "chars": [{"who": "M", "expr": "soft", "look": 0.9, "arms": "gesture"}, {"who": "G", "expr": "cry", "look": -0.6, "arms": "face"}],
       "lines": [{"who": M, "text": "Qu'est-ce qui t'a fait du bien, aujourd'hui ?"}], "post": 1.0},
      {"scene": "end", "q": "Envoie-la à ton conjoint.\nSans rien dire.", "c": "Et écris 1 si ça vous arrive aussi", "next": "Abonne-toi pour ton couple",
       "say": "Envoie-la à ton conjoint. Sans rien dire."},
    ],
  },
  # ---------- Jour 2 : prière ----------
  {
    "num": 42, "title": SUB, "header": hdr("PRIONS"), "verseLabel": VL,
    "hook": "Donne-moi 20 secondes. On prie pour ton couple. Maintenant.",
    "coverLines": [["DONNE-MOI", "#fff", 80], ["20 SECONDES.", "#f0a540", 100], ["ON PRIE POUR TON COUPLE", "#fff", 62]],
    "cover": {"scene": "room", "night": True, "chars": [{"who": "G", "expr": "pray"}]},
    "shots": [
      {"scene": "black", "min": 2.4,
       "lines": [{"who": N, "text": "Ferme les yeux. Pense à ton couple."}], "post": 0.5},
      {"scene": "room", "night": True, "chars": [{"who": "G", "expr": "pray", "arms": "pray"}],
       "lines": [{"who": N, "text": "Seigneur, dans la fatigue, mets ton repos."}]},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "angry", "look": 0.5, "arms": "gesture"}, {"who": "G", "expr": "sad", "look": -0.5, "arms": "cross"}],
       "lines": [{"who": N, "text": "Dans les mots durs, mets ta douceur."}]},
      {"scene": "room", "chars": [{"who": "M", "expr": "neutral", "look": 1, "lookTo": -0.6, "lookAt": 0.8}, {"who": "G", "expr": "neutral", "look": -1, "lookTo": 0.6, "lookAt": 1.0}],
       "lines": [{"who": N, "text": "Dans le silence, rouvre le dialogue."}]},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "pray", "arms": "pray"}, {"who": "G", "expr": "pray", "arms": "pray"}],
       "lines": [{"who": N, "text": "Et rallume la flamme. Au nom de Jésus."}], "post": 1.2},
      {"scene": "end", "q": "Écris AMEN\nsi tu y crois.", "c": "Et envoie-la à ton conjoint", "next": "Abonne-toi pour ton couple",
       "say": "Écris amen si tu y crois. Et envoie-la à ton conjoint."},
    ],
  },
  # ---------- Jour 3 : l'écoute ----------
  {
    "num": 43, "title": SUB, "header": hdr("L'ÉCOUTE"), "verseLabel": VL,
    "hook": "«\u00a0Tu m'écoutes, là\u00a0?\u00a0» «\u00a0Oui, oui.\u00a0»",
    "coverLines": [["« TU M'ÉCOUTES, LÀ ? »", "#fff", 74], ["« OUI, OUI. »", "#f0a540", 96]],
    "cover": {"scene": "room", "chars": [{"who": "M", "expr": "neutral", "prop": "phone"}, {"who": "G", "expr": "sad", "look": -0.5}]},
    "shots": [
      {"scene": "room", "chars": [{"who": "M", "expr": "neutral", "prop": "phone"}, {"who": "G", "expr": "soft", "look": -0.5, "arms": "gesture"}], "glow": True,
       "lines": [{"who": G, "text": "Ma cheffe m'a convoquée… Tu m'écoutes, là ?"}, {"who": M, "text": "Oui, oui."}], "post": 0.6, "nosplit": True},
      {"scene": "room", "night": True, "chars": [{"who": "G", "expr": "sad", "look": -0.8, "pose": "stand"}], "label": "Un mois plus tard", "tension": True,
       "lines": [{"who": N, "text": "Un mois plus tard, elle ne racontait plus rien."}], "post": 0.8, "stampEnd": "Elle a arrêté de parler."},
      {"scene": "black",
       "lines": [{"who": N, "text": "Écouter, c'est poser le téléphone. Et regarder l'autre."}], "post": 0.3},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "look": 0.9, "arms": "gesture"}, {"who": "G", "expr": "worried", "look": -0.6}],
       "lines": [{"who": M, "text": "Raconte-moi. Ta cheffe, elle t'a dit quoi ?"}], "post": 1.0},
      {"scene": "end", "q": "Qui écoute le moins\nchez vous ?", "c": "Réponds juste LUI ou ELLE", "next": SHARE,
       "say": "Qui écoute le moins chez vous ? Réponds juste : lui, ou elle."},
    ],
  },
  # ---------- Jour 4 : « fais comme tu veux » ----------
  {
    "num": 44, "title": SUB, "header": hdr("UNE PHRASE"), "verseLabel": VL,
    "hook": "Cette phrase détruit un couple en silence.",
    "coverLines": [["LA PHRASE QUI DÉTRUIT", "#fff", 70], ["UN COUPLE EN SILENCE", "#fff", 70], ["« FAIS COMME TU VEUX »", "#f0a540", 74]],
    "cover": {"scene": "room", "chars": [{"who": "M", "expr": "cold", "look": 1}, {"who": "G", "expr": "worried", "look": -0.6}]},
    "shots": [
      {"scene": "room", "chars": [{"who": "M", "expr": "cold", "look": 0.8, "arms": "cross"}, {"who": "G", "expr": "soft", "look": -0.5, "arms": "gesture"}],
       "lines": [{"who": G, "text": "On part chez ma mère ce week-end ?"}, {"who": M, "text": "Fais comme tu veux."}], "post": 0.9, "nosplit": True,
       "stampEnd": "« Fais comme tu veux. »"},
      {"scene": "room", "chars": [{"who": "G", "expr": "cry", "arms": "face"}],
       "lines": [{"who": N, "text": "Elle, elle entend : tu ne comptes pas assez pour que je donne mon avis."}], "post": 0.6},
      {"scene": "black", "min": 2.6,
       "lines": [{"who": N, "text": "Remplace-la par une phrase simple."}], "post": 0.2, "stamp": "« Voilà ce que je pense. Et toi ? »"},
      {"scene": "end", "q": "Et toi, tu la dis\nsouvent, cette phrase ?", "c": "Réponds juste OUI ou NON", "next": SHARE,
       "say": "Et toi, tu la dis souvent ? Réponds juste : oui, ou non."},
    ],
  },
  # ---------- Jour 6 : lui ou elle ----------
  {
    "num": 46, "title": SUB, "header": hdr("LUI OU ELLE ?"), "verseLabel": VL,
    "hook": "Il a oublié son anniversaire. Elle ne lui a plus parlé pendant 3 jours. Qui a tort ?",
    "coverLines": [["IL A OUBLIÉ", "#fff", 86], ["SON ANNIVERSAIRE.", "#fff", 80], ["QUI A TORT ?", "#f0a540", 104]],
    "cover": {"scene": "room", "chars": [{"who": "M", "expr": "worried"}, {"who": "G", "expr": "cold", "look": 1}]},
    "shots": [
      {"scene": "room", "chars": [{"who": "M", "expr": "soft", "look": 0.5, "pose": "stand", "enter": "left"}, {"who": "G", "expr": "sad", "look": -0.8}], "label": "14 mars",
       "lines": [{"who": M, "text": "Bonsoir chérie ! Il reste des pâtes ?"}, {"who": G, "think": True, "text": "Il a oublié."}], "post": 0.6, "nosplit": True},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "angry", "look": 0.8, "pose": "stand", "arms": "gesture"}, {"who": "G", "expr": "cold", "look": 1, "arms": "cross"}], "label": "Jour 3", "tension": True,
       "lines": [{"who": M, "text": "Tu vas me dire ce que j'ai fait ?"}, {"who": G, "text": "Tu devrais le savoir."}], "post": 0.6, "nosplit": True},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "cry", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": N, "text": "Lui a oublié. Elle a puni en silence."}, {"who": N, "text": "Mais les deux voulaient être aimés."}], "post": 0.8},
      {"scene": "end", "q": "Qui a le plus tort ?\nLUI ou ELLE ?", "c": "Vote en un seul mot", "next": SHARE,
       "say": "Qui a le plus tort ? Lui, ou elle ? Vote en un seul mot."},
    ],
  },
  # ---------- Jour 7 : ce n'est pas fini ----------
  {
    "num": 47, "title": SUB, "header": hdr("CE N'EST PAS FINI"), "verseLabel": VL,
    "hook": "Si tu lis ceci, ce n'est pas la fin de ton couple.",
    "coverLines": [["SI TU LIS CECI,", "#fff", 84], ["CE N'EST PAS LA FIN", "#fff", 76], ["DE TON COUPLE", "#f0a540", 94]],
    "cover": {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "hands": "join"}, {"who": "G", "expr": "soft", "hands": "join"}]},
    "shots": [
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "sad", "look": -1, "arms": "cross"}, {"who": "G", "expr": "cry", "arms": "face"}], "tension": True,
       "lines": [{"who": N, "text": "Les disputes se répètent."}, {"who": N, "text": "Les silences s'allongent."}], "post": 0.4},
      {"scene": "black", "min": 2.2,
       "lines": [{"who": N, "text": "Alors écoute bien."}], "post": 0.3, "stamp": "Ce n'est pas la fin."},
      {"scene": "room", "chars": [{"who": "M", "expr": "worried", "look": -0.8, "lookTo": 0.8, "lookAt": 0.5}, {"who": "G", "expr": "worried", "look": 0.8, "lookTo": -0.7, "lookAt": 0.9}],
       "lines": [{"who": N, "text": "Dieu travaille encore là où tu ne vois rien."}]},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": N, "text": "Ne décide rien un soir de fatigue. Prie. Et demain, fais un pas."}], "post": 1.0},
      {"scene": "end", "q": "Si tu le reçois,\nécris « Je reçois ».", "c": "Et envoie-la à quelqu'un qui en a besoin", "next": "Abonne-toi pour ton couple",
       "say": "Si tu le reçois, écris : je reçois."},
    ],
  },
]

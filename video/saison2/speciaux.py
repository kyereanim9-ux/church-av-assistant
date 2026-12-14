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
    "hook": "Dans la Bible, l'amour n'est pas un sentiment. Regarde.",
    "coverLines": [["DANS LA BIBLE,", "#fff", 84], ["L'AMOUR N'EST PAS", "#fff", 80], ["UN SENTIMENT", "#f0a540", 96]],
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
  # ---------- Éphésiens 4:26 : l'heure limite ----------
  {
    "num": 53, "title": "Pour ton couple", "header": hdr("L'HEURE LIMITE"), "verseLabel": VL,
    "hook": "La Bible donne une heure limite aux disputes. Mais pourquoi la nuit ?",
    "coverLines": [["LA BIBLE DONNE", "#fff", 84], ["UNE HEURE LIMITE", "#f0a540", 90], ["AUX DISPUTES", "#fff", 90]],
    "cover": {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "angry", "look": 0.8, "arms": "gesture"}, {"who": "G", "expr": "cold", "look": -1, "arms": "cross"}]},
    "shots": [
      {"scene": "room", "night": True, "label": "23 h", "chars": [{"who": "M", "expr": "angry", "look": 0.8, "arms": "gesture"}, {"who": "G", "expr": "cold", "look": -1, "arms": "cross"}], "tension": True,
       "lines": [{"who": M, "text": "Tu exagères toujours !"}, {"who": G, "text": "Laisse tomber. Je vais me coucher."}], "post": 0.6, "nosplit": True},
      {"scene": "black", "min": 2.6,
       "lines": [{"who": N, "text": "La Bible dit : que le soleil ne se couche pas sur votre colère."}], "post": 1.3, "stampEnd": "Éphésiens 4:26"},
      {"scene": "black",
       "lines": [{"who": N, "text": "Mais pourquoi le soir ?"}, {"who": N, "text": "Est-ce vraiment une question d'heure… ou d'autre chose ?"}], "post": 1.9, "stampEnd": "Qu'est-ce qui entre, la nuit ?"},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "soft", "look": 0.8, "pose": "stand", "arms": "gesture"}, {"who": "G", "expr": "worried", "look": -0.6}],
       "lines": [{"who": M, "text": "Attends. Je ne veux pas qu'on dorme fâchés."}], "post": 0.4},
      {"scene": "room", "night": True, "chars": [{"who": "G", "expr": "cry", "arms": "face"}],
       "lines": [{"who": G, "text": "Moi non plus… J'avais juste besoin que tu m'écoutes."}], "post": 0.4},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": N, "text": "Pas besoin d'avoir tout réglé. Juste de rester du même côté."}], "post": 1.2, "stampEnd": "Du même côté."},
      {"scene": "end", "q": "Pourquoi la nuit,\nd'après toi ?", "c": "Indice : lis le verset suivant", "next": "Envoie-la à ton conjoint",
       "say": "Pourquoi la nuit, d'après toi ? Réponds en commentaire. Indice : lis le verset suivant."},
    ],
  },
  # ---------- Cana : le meilleur vin à la fin ----------
  {
    "num": 54, "title": "Pour ton couple", "header": hdr("LE MEILLEUR VIN"), "verseLabel": VL,
    "hook": "Le premier miracle de Jésus ? C'était à un mariage.",
    "coverLines": [["LE 1er MIRACLE", "#fff", 86], ["DE JÉSUS ?", "#fff", 90], ["À UN MARIAGE", "#f0a540", 96]],
    "cover": {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "hands": "join"}, {"who": "G", "expr": "soft", "hands": "join"}]},
    "shots": [
      {"scene": "black", "min": 2.6,
       "lines": [{"who": N, "text": "À Cana, au milieu de la fête, le vin a manqué."}], "post": 0.3},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "neutral", "look": -1, "prop": "phone"}, {"who": "G", "expr": "sad", "look": 1}], "tension": True,
       "lines": [{"who": N, "text": "Dans beaucoup de couples aussi, quelque chose a manqué. La joie. Les rires. La tendresse."}], "post": 0.3},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "sad", "arms": "face"}],
       "lines": [{"who": N, "text": "Et on se dit : le meilleur est derrière nous."}], "post": 0.5},
      {"scene": "black", "min": 2.4,
       "lines": [{"who": N, "text": "Mais à Cana, Jésus a changé l'eau en vin."},
                 {"who": N, "text": "Et on a dit au marié : tu as gardé le bon vin jusqu'à maintenant."}], "post": 0.4, "stampEnd": "Le meilleur, à la fin."},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "pray", "arms": "pray"}, {"who": "G", "expr": "pray", "arms": "pray"}],
       "lines": [{"who": N, "text": "Invite-le dans ton couple. Il peut faire du neuf avec ce qui reste."}], "post": 0.4},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "cry", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": M, "text": "On recommence ?"}, {"who": G, "text": "Avec lui, oui."}], "post": 1.2, "nosplit": True},
      {"scene": "end", "q": "Envoie-la à ton conjoint.\nSans rien dire.", "c": "Et écris JE CROIS", "next": "Abonne-toi pour ton couple",
       "say": "Envoie-la à ton conjoint. Et écris : je crois."},
    ],
  },
  # ---------- Genèse 3:12 : la première dispute ----------
  {
    "num": 55, "title": "Pour ton couple", "header": hdr("LA 1re DISPUTE"), "verseLabel": VL,
    "hook": "La première dispute de couple de l'histoire ? Elle est dans la Bible.",
    "coverLines": [["LA 1re DISPUTE", "#fff", 90], ["DE COUPLE ?", "#fff", 90], ["ELLE EST DANS LA BIBLE", "#f0a540", 62]],
    "cover": {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "angry", "look": 0.8, "arms": "gesture"}, {"who": "G", "expr": "angry", "look": -0.8, "arms": "cross"}]},
    "shots": [
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "angry", "look": 0.8, "arms": "gesture"}, {"who": "G", "expr": "angry", "look": -0.8, "arms": "cross"}], "tension": True,
       "lines": [{"who": M, "text": "C'est toi qui as oublié de payer !"}, {"who": G, "text": "Non, c'est toi qui m'as dit d'attendre !"}], "post": 0.5, "nosplit": True},
      {"scene": "black", "min": 2.6,
       "lines": [{"who": N, "text": "Dieu demande à Adam : qu'as-tu fait ?"}, {"who": N, "text": "Et Adam répond : c'est la femme que tu m'as donnée."}], "post": 1.3, "stampEnd": "Genèse 3:12"},
      {"scene": "black",
       "lines": [{"who": N, "text": "Et Ève accuse le serpent."}, {"who": N, "text": "Le premier réflexe du couple ? Accuser l'autre."}], "post": 0.5},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "cold", "look": -1, "prop": "phone"}, {"who": "G", "expr": "sad", "look": 1, "arms": "cross"}],
       "lines": [{"who": N, "text": "Depuis, rien n'a changé. Quand on accuse, il y a un gagnant… et un couple qui perd."}], "post": 0.4},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "soft", "look": 0.8, "pose": "stand", "arms": "gesture"}, {"who": "G", "expr": "worried", "look": -0.6}],
       "lines": [{"who": M, "text": "Attends. Ce n'est pas toi contre moi."}, {"who": G, "text": "C'est nous… contre le problème."}], "post": 0.4, "nosplit": True},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": G, "text": "Pardon. Moi aussi, j'ai ma part."}], "post": 1.4, "stampEnd": "Du « tu » au « nous »."},
      {"scene": "end", "q": "Qui accuse le plus vite\nchez vous ?", "c": "Écris TOI ou MOI", "next": "Envoie-la à ton conjoint",
       "say": "Qui accuse le plus vite chez vous ? Écris toi, ou moi, en commentaire."},
    ],
  },
  # ---------- Proverbes 14:30 : la comparaison ----------
  {
    "num": 56, "title": "Pour ton couple", "header": hdr("APRÈS LA PHOTO"), "verseLabel": VL,
    "hook": "Le couple parfait d'Instagram ? Regarde après la photo.",
    "coverLines": [["LE COUPLE PARFAIT", "#fff", 80], ["D'INSTAGRAM ?", "#fff", 84], ["REGARDE APRÈS LA PHOTO", "#f0a540", 62]],
    "cover": {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "worried", "look": 0.8}, {"who": "G", "expr": "sad", "look": -1, "prop": "phone"}]},
    "shots": [
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "worried", "look": 0.8}, {"who": "G", "expr": "sad", "look": -1, "prop": "phone"}], "tension": True,
       "lines": [{"who": G, "text": "Regarde. Son mari lui offre des fleurs chaque semaine."}, {"who": M, "text": "Et moi, je ne fais rien, c'est ça ?"}], "post": 0.5, "nosplit": True},
      {"scene": "black", "label": "Après la photo",
       "lines": [{"who": N, "text": "Après la photo, ce couple ne s'est plus parlé de la soirée."}], "post": 0.5},
      {"scene": "room", "night": True, "chars": [{"who": "M", "expr": "cold", "look": -1, "prop": "phone"}],
       "lines": [{"who": N, "text": "Lui aussi compare. La femme de son collègue a l'air si douce…"}, {"who": N, "text": "Elle dort seule depuis des mois."}], "post": 0.4},
      {"scene": "black", "min": 2.4,
       "lines": [{"who": N, "text": "Comparer te cache ce que tu as déjà."}], "post": 0.4},
      {"scene": "room", "night": True, "label": "5 h du matin", "chars": [{"who": "M", "expr": "neutral", "pose": "stand", "look": 1}],
       "lines": [{"who": N, "text": "Pas de fleurs. Mais il se lève à cinq heures, pour vous."}], "post": 0.3},
      {"scene": "room", "night": True, "chars": [{"who": "G", "expr": "pray", "arms": "pray"}],
       "lines": [{"who": N, "text": "Pas parfaite. Mais chaque soir, elle prie pour lui."}], "post": 0.4},
      {"scene": "black", "min": 2.4,
       "lines": [{"who": N, "text": "La Bible compare l'envie à une carie… qui ronge de l'intérieur."}], "post": 1.3, "stampEnd": "Proverbes 14:30"},
      {"scene": "room", "warm": True, "chars": [{"who": "M", "expr": "soft", "pose": "stand", "arms": "hug", "hugDir": 1}, {"who": "G", "expr": "cry", "pose": "stand", "arms": "hug", "hugDir": -1}],
       "lines": [{"who": G, "text": "Merci… pour tout ce que je ne voyais pas."}, {"who": M, "text": "Et toi, pour tout ce que tu portes."}], "post": 1.4, "nosplit": True, "stampEnd": "Arrête de comparer. Remercie."},
      {"scene": "end", "q": "Écris MERCI\npour ton conjoint", "c": "Et dis-lui ce que tu ne voyais pas", "next": "Envoie-la à ton conjoint",
       "say": "Ne compare pas. Remercie. Écris merci."},
    ],
  },
]

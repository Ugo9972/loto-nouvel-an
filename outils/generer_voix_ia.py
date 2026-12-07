"""
Génère les 90 annonces du loto avec une voix neuronale gratuite (Microsoft Edge TTS).

Installation (une fois) :   pip install edge-tts
Lancement :                 python generer_voix_ia.py
Autre voix :                python generer_voix_ia.py fr-FR-DeniseNeural

Voix françaises conseillées : fr-FR-HenriNeural (homme), fr-FR-DeniseNeural (femme),
fr-FR-RemyMultilingualNeural, fr-FR-VivienneMultilingualNeural.
Les fichiers sont écrits dans ../voix-ia/<voix>/ : rien n'écrase tes enregistrements dans ../voix/.
"""
import asyncio
import pathlib
import sys

import edge_tts

EXPRESSIONS = {
    1: "Le petit, il est tout seul", 2: "Les amoureux", 3: "En Champagne", 4: "La chaise",
    5: "La pleine main", 6: "La queue en l'air", 7: "Le petit port de pêche", 8: "La cacahuète",
    9: "Le facteur revient de tournée", 10: "Disputez-vous !", 11: "Les jambes de Mistinguett",
    12: "Lève la blouse", 13: "Bonjour Thérèse", 14: "La Grande Guerre", 15: "Le fromage",
    16: "Les pois chiches", 17: "Le clou et le marteau", 18: "Les pompiers", 19: "Saint-Joseph",
    20: "Sans eau", 21: "La moutarde", 22: "Les deux petits canards", 23: "Comme ma tête, creuse",
    24: "Le réveillon", 25: "La Noël", 26: "Le pays du nougat", 27: "Un jet", 28: "Après l'heure",
    29: "Tête d'œuf", 30: "Ni toi, ni moi", 31: "Toulouse, la ville rose", 32: "Le dentier",
    33: "L'âge du Christ", 34: "L'Hérault", 35: "Elle est vilaine", 36: "Les congés payés",
    37: "La température du corps", 38: "Misère, misère", 39: "Le gardian", 40: "L'homme fort",
    41: "Saint Hubert", 42: "Les verts", 43: "La liqueur espagnole", 44: "Les deux chaises",
    45: "La moitié du fourbi", 46: "La culotte à Charlotte", 47: "Les pruneaux",
    48: "La truite et le champignon", 49: "Le pays angevin", 50: "Un trou dans la Manche",
    51: "Le pastis", 52: "À la une", 53: "La pointure à Gertrude", 54: "Louis de Funès",
    55: "La musique d'Alès", 56: "L'année des givrés", 57: "Les bergamotes",
    59: "Bienvenue chez les Ch'tis", 60: "La retraite", 61: "Il ne suffit pas de Calais",
    62: "Le Pas-de-Calais", 63: "Le Clermontois", 64: "Pas de Pau", 65: "Les miracles",
    66: "Les deux queues sont en l'air", 67: "Le Bas-Rhin", 68: "Le Haut-Rhin",
    69: "Sous la couette", 70: "L'année terrible", 71: "Le marteau et le clou",
    72: "Les rillettes", 73: "Les petits savoyards", 74: "La dame de Haute-Savoie",
    75: "Les Parigots", 76: "Tante Rose", 77: "Les deux pioches", 78: "Les Versaillais",
    79: "Le plus long", 80: "Il est puni, dans le coin", 81: "Le régiment", 82: "Dans le pneu",
    83: "Saint-Tropez", 84: "Le pont d'Avignon", 85: "Le Vendée Globe", 86: "Je sens que ça vient",
    87: "La porcelaine", 88: "Les Vosges", 89: "La mamé, elle n'est pas encore couchée",
    90: "Le papé, il n'est pas couché non plus",
}


async def main(voice):
    out = pathlib.Path(__file__).resolve().parent.parent / "voix-ia" / voice
    out.mkdir(parents=True, exist_ok=True)
    for n in range(1, 91):
        expr = EXPRESSIONS.get(n)
        text = f"{n}. {expr}" if expr else f"{n}"
        await edge_tts.Communicate(text, voice, rate="-5%").save(str(out / f"{n}.mp3"))
        print(f"{n}/90  {text}")
    print(f"\nTerminé : {out}")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "fr-FR-HenriNeural"))

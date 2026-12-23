"""
Nettoie et uniformise les enregistrements de voix du loto (nécessite ffmpeg).

    python nettoyer_voix.py DOSSIER_BRUT [DOSSIER_SORTIE]

Pour chaque fichier N.mp3 (1 à 90) : passage en mono, coupe des basses (souffle, pieds de micro),
réduction du bruit de fond, coupe des silences au début et à la fin (petite marge gardée),
volume uniformisé (-16 LUFS) et export mp3 128 kb/s. Sortie par défaut : ../voix/.
Les fichiers d'origine ne sont jamais modifiés.
"""
import pathlib
import re
import subprocess
import sys

FILTRES = ",".join([
    "highpass=f=80",
    "afftdn=nf=-25",
    # coupe le silence de tête, inverse, coupe le silence de fin, ré-inverse
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08",
    "areverse",
    "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15",
    "areverse",
    "loudnorm=I=-16:TP=-1.5:LRA=11",
])


def main():
    src = pathlib.Path(sys.argv[1])
    dst = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).resolve().parent.parent / "voix"
    dst.mkdir(parents=True, exist_ok=True)
    trouves = {}
    for f in src.iterdir():
        m = re.fullmatch(r"0*(\d{1,2})", f.stem.strip())
        if f.suffix.lower() in {".mp3", ".wav", ".m4a"} and m and 1 <= int(m.group(1)) <= 90:
            trouves[int(m.group(1))] = f
    for n in sorted(trouves):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(trouves[n]), "-ac", "1", "-ar", "44100",
                        "-af", FILTRES, "-b:a", "128k", str(dst / f"{n}.mp3")], check=True)
        print(f"{n}.mp3 ok")
    manquants = [n for n in range(1, 91) if n not in trouves]
    print(f"\n{len(trouves)}/90 traités." + (f" Manquants : {manquants}" if manquants else ""))


if __name__ == "__main__":
    main()

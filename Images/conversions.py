#!/usr/bin/env python3
"""
Script de conversion de devises simple (sans dépendances externes).
Usage : python conversions.py <montant> <devise_from> <devise_to>
Exemple : python conversions.py 100 euro usd
Devise supportées : euro, usd, xof, jpy
"""
import sys

RATES = {
    'euro': {'usd': 1.03, 'xof': 655.0, 'jpy': 160.5},
}
# Compléter les taux inverses automatiquement
RATES['usd'] = {k: (1 / RATES['euro'][k] if k in RATES['euro'] and k != 'usd' else (600.0 if k=='xof' else 146.5)) for k in ['euro','xof','jpy']}
RATES['xof'] = {k: (1 / RATES['euro'][k] if k in RATES['euro'] and k != 'xof' else (1/600.0 if k=='usd' else 0.245)) for k in ['euro','usd','jpy']}
RATES['jpy'] = {k: (1 / RATES['euro'][k] if k in RATES['euro'] and k != 'jpy' else (1/146.5 if k=='usd' else 1/0.245)) for k in ['euro','usd','xof']}

SUPPORTED = sorted(RATES.keys())


def convert(amount: float, frm: str, to: str) -> float:
    frm = frm.lower()
    to = to.lower()
    if frm == to:
        return amount
    if frm not in RATES:
        raise ValueError(f"Devise inconnue: {frm}")
    if to not in RATES[frm]:
        raise ValueError(f"Conversion non supportée: {frm} -> {to}")
    rate = RATES[frm][to]
    return amount * rate


def main(argv):
    if len(argv) != 4:
        print("Usage: python conversions.py <montant> <devise_from> <devise_to>")
        print(f"Devise supportées: {', '.join(SUPPORTED)}")
        return 1
    try:
        amount = float(argv[1])
    except ValueError:
        print("Le montant doit être un nombre.")
        return 1
    frm = argv[2].lower()
    to = argv[3].lower()
    try:
        res = convert(amount, frm, to)
        print(f"{amount:.2f} {frm} = {res:.2f} {to}")
        return 0
    except Exception as e:
        print("Erreur:", e)
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))

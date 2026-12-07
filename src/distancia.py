import argparse
import os
from pathlib import Path

os.environ.setdefault('QT_QPA_PLATFORM', 'xcb')

import cv2
import numpy as np


def mediana_janela(depth, x, y, r):
    h, w = depth.shape
    y0, y1 = max(0, y - r), min(h, y + r + 1)
    x0, x1 = max(0, x - r), min(w, x + r + 1)
    return float(np.median(depth[y0:y1, x0:x1]))


def escolher_ponto(foto):
    """Abre a foto e devolve o ponto clicado (x, y), ou None se fechar com a tecla q."""
    img = cv2.imread(str(foto))
    ponto = []

    def clique(evento, x, y, flags, param):
        if evento == cv2.EVENT_LBUTTONDOWN:
            ponto.append((x, y))

    nome_janela = f'Clique no objeto: {foto.name}'
    cv2.namedWindow(nome_janela, cv2.WINDOW_NORMAL)
    cv2.setMouseCallback(nome_janela, clique)
    cv2.imshow(nome_janela, img)
    while not ponto and cv2.waitKey(20) & 0xFF != ord('q'):
        pass
    cv2.destroyAllWindows()
    cv2.waitKey(1)
    return ponto[0] if ponto else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--imagens', required=True, help='pasta com as fotos')
    ap.add_argument('--resultado', required=True, help='pasta com os .npy gerados pelo run.py')
    ap.add_argument('--raio', type=int, default=15, help='raio da janela em pixels')
    args = ap.parse_args()

    fotos = sorted(p for p in Path(args.imagens).iterdir()
                   if p.suffix.lower() in {'.jpg', '.jpeg', '.png'})
    print(f'{len(fotos)} foto(s) encontrada(s)')

    for foto in fotos:
        npy = Path(args.resultado) / f'{foto.stem}_raw_depth_meter.npy'
        if not npy.exists():
            print(f'{foto.name}: sem arquivo .npy (rode o run.py antes)')
            continue

        print(f'Abrindo {foto.name}... clique no objeto (q pula a foto)')
        ponto = escolher_ponto(foto)
        if ponto is None:
            print(f'{foto.name}: ignorada')
            continue

        x, y = ponto
        depth = np.load(npy)
        print(f'{foto.name}: {mediana_janela(depth, x, y, args.raio):.2f} m')


if __name__ == '__main__':
    main()
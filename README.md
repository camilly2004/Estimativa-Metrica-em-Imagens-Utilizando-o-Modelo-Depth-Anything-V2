# Estimativa-de-Profundidade-Metrica-em-Imagens-Utilizando-o-Modelo-Depth-Anything-V2-Metric

# **Autora:** Camilly da Silva Lamon Sodré
# **Instituição:** Centro Universitário de Volta Redonda UniFOA

# OBJETIVO
Este repositório abriga um estudo em Phyton que visa utilizar o modelo Depth Anythig V2 para medir a distância entre a lente de uma câmera e o objeto fotografado.

# Metodologia:
É utilizado o script oficial run.py sem alterações que processa as imagens e cria o arquivo .npy com a profundidade em metros de cada pixel e uma imagem com o mapa colorido e o script distancia.py abre cada foto, o usuário clica no objeto que quer medir, e o script lê o .npy correspondente e imprime nome da foto: distância em metros.

# Experimento:

## O experimento foi realizado sob as seguintes condições

- Sistema operacional: Fedora Linux 43
- Versão do KDE Plasma: 6.7.5
- Processador: Ryzen 7 5700x
- Memória RAM: 32GB
- GPU: RX 7600
- Python: 3.14.7
- Depth Anything V2: Large

## Preparando o ambiente 1

*Foi criada uma pasta chamada Projeto IA onde foram clonados os repositórios do Git do Modelo.*

```bash
git clone https://github.com/DepthAnything/Depth-Anything-V2
cd Depth-Anything-V2/metric_depth
python -m venv .venv
source .venv/bin/activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu #Instalado antes para GPU não NVidea
pip install -r requirements.txt
```

## Fazendo os chekpoints

```bash
mkdir -p checkpoints
curl -L -o checkpoints/depth_anything_v2_metric_hypersim_vitl.pth "https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Large/resolve/main/depth_anything_v2_metric_hypersim_vitl.pth?download=true"
```

## Gerando os mapas de profundidade com o run.py

```bash
python run.py --encoder vitl --load-from "/home/projeto IA/checkpoints/depth_anything_v2_metric_hypersim_vitl.pth" --max-depth 20 --img-path "/home/camilly/projeto IA/imagens" --outdir "/home/camilly/projeto IA/resultado" --save-numpy
```

*Para cada foto são gerados nome_raw_depth_meter.npy (metros) e nome.extensão da imagem (com o mapa colorido atrelado)*

## Preparando o ambiente 2

*Ambiente apenas com numpy e opencv*

```bash
python3 -m venv ~/venv-medir
source ~/venv-medir/bin/activate
pip install numpy opencv-python
cd "/home/camilly/foa-eng-comp-01/projeto IA/Depth-Anything-V2/metric_depth"
python distancia.py --imagens "/home/camilly/projeto IA/imagens" --resultado "/home/camilly/projeto IA/resultado"
```

*Cada foto abre numa janela; um clique no objeto imprime a distância, e q pula a foto.*

- balanca.jpeg: 54 cm
- caixa.jpeg: 147cm
- cebola.jpeg: 87cm
- durex.jpeg: 47cm
- garrafa.jpeg: 73cm
- microfone.jpeg: 91cm
- palnta.jpeg: 138cm
- vasos.jpeg: 57cm
- xicara.jpeg: 49cm
- oleo.jpeg: 105cm

# Reproduzindo o experimento

*No terminal ou no Vs Code*

 1- Clonar este repositório na Home e, dentro dele, o repositório original do modelo

```bash
git clone https://github.com/[camilly2004]/[Estimativa-Metrica-em-Imagens-Utilizando-o-Modelo-Depth-Anything-V2].git
cd [Estimativa-Metrica-em-Imagens-Utilizando-o-Modelo-Depth-Anything-V2]
git clone https://github.com/DepthAnything/Depth-Anything-V2
```

2- Criar e ativar o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3- Instalar as dependências

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
```

4- Checkpoint do modelo

```bash
mkdir -p checkpoints
curl -L -o checkpoints/depth_anything_v2_metric_hypersim_vitl.pth "https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Large/resolve/main/depth_anything_v2_metric_hypersim_vitl.pth?download=true"
```

5- Gerar os mapas de profundidade

```bash
cd Depth-Anything-V2/metric_depth
python run.py --encoder vitl --load-from "/home/seu diretório/checkpoints/depth_anything_v2_metric_hypersim_vitl.pth" --max-depth 20 --img-path "/home/seu diretorio/imagens" --outdir "/home/seu diretorio/resultado" --save-numpy
```

6- Medir a distância

```bash
python src/distancia.py --imagens imagens --resultado resultado
```

*Cada foto abre numa janela. Clique no objeto (a tecla q pula a foto). O terminal imprime uma linha por foto.*

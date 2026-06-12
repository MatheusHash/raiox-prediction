# 🦴 Predição de Evolução de Displasia Femoral por Raio-X

Sistema baseado em Inteligência Artificial para análise de imagens de raio-X do quadril com displasia femoral, com o objetivo de:

- Identificar grau de desgaste ósseo e cartilaginoso
- Extrair parâmetros clínicos relevantes
- Prever a evolução do quadro ao longo de 10 anos
- Gerar imagens simuladas do raio-X para cada ano futuro

---

# 🎯 Objetivo do Projeto

Construir uma pipeline completa que:

1. Recebe um raio-X do quadril
2. Processa e segmenta estruturas anatômicas
3. Extrai parâmetros clínicos
4. Prediz a evolução temporal da doença
5. Gera imagens futuras simulando o progresso da displasia

---

# 🏗 Estrutura do Projeto


raiox-prediction/
│
├── src/
│ ├── main.py
│ ├── preprocessing/
│ ├── models/
│ ├── training/
│ ├── inference/
│ └── utils/
│
├── data/
│ ├── raw/
│ ├── processed/
│ └── annotations/
│
├── notebooks/
├── models/
├── docs/
│
├── requirements.txt
└── README.md


---

# 🚀 Roadmap de Desenvolvimento

## 📌 Fase 1 — Fundação
- [ ] Configurar ambiente Python
- [ ] Instalar dependências principais
- [ ] Criar estrutura do projeto
- [ ] Criar repositório Git
- [ ] Validar GPU (CUDA)

---

## 📌 Fase 2 — Manipulação de Imagens
- [ ] Carregar raio-X (PNG/DICOM)
- [ ] Exibir imagem
- [ ] Aplicar pré-processamento:
  - [ ] Normalização
  - [ ] CLAHE (contraste)
  - [ ] Remoção de ruído
- [ ] Implementar função `preprocess_image()`

---

## 📌 Fase 3 — Segmentação
- [ ] Testar Segment Anything (SAM)
- [ ] Testar MedSAM
- [ ] Gerar máscaras:
  - [ ] Fêmur
  - [ ] Acetábulo
- [ ] Implementar pipeline de segmentação

---

## 📌 Fase 4 — Extração de Parâmetros
- [ ] Calcular ângulo CE
- [ ] Calcular ângulo Tönnis
- [ ] Medir espaço articular
- [ ] Identificar irregularidades ósseas
- [ ] Salvar dados em CSV

---

## 📌 Fase 5 — Modelagem Temporal
- [ ] Organizar dados como série temporal
- [ ] Implementar modelo:
  - [ ] LSTM ou GRU
- [ ] Treinar modelo
- [ ] Gerar previsão para 10 anos

---

## 📌 Fase 6 — Geração de Imagens
- [ ] Estudar Diffusion Models
- [ ] Implementar modelo generativo
- [ ] Gerar imagens futuras:
  - [ ] Ano 1 → Ano 10

---

## 📌 Fase 7 — Pipeline Completa
- [ ] Integrar todas as etapas
- [ ] Criar função principal:
  - input: raio-X
  - output: 10 imagens futuras
- [ ] Testar fluxo completo

---

# 🧠 Tecnologias Utilizadas

## Linguagem
- Python

## Deep Learning
- PyTorch
- MONAI

## Visão Computacional
- OpenCV
- scikit-image
- SimpleITK

## Modelos Generativos
- Diffusers (HuggingFace)

## Dados
- NumPy
- Pandas

---

# 📊 Organização no GitHub

Este projeto utiliza:

## 🔹 Issues
Cada tarefa do roadmap deve ser criada como uma Issue.

Exemplo:
- "Implementar preprocessamento de imagem"
- "Treinar modelo LSTM inicial"

## 🔹 GitHub Projects (Kanban)
Colunas recomendadas:

- To Do
- In Progress
- Done

---

# 📌 Convenções

## Branches
- `feature/...` → novas funcionalidades
- `fix/...` → correções
- `experiment/...` → testes

## Commits
Formato recomendado:


feat: adiciona preprocessamento de imagem
fix: corrige erro na segmentação


---

# 📈 Próximos Passos

- Implementar primeiro pipeline de leitura de imagem
- Testar segmentação básica
- Validar funcionamento geral do projeto

---

# ⚠️ Observações Importantes

- Este projeto depende de dados médicos reais ou públicos
- A qualidade dos dados impacta diretamente o resultado
- Modelos devem ser validados com cuidado (contexto clínico)

---

# 👨‍💻 Autor

Projeto desenvolvido para estudo e aplicação de:
- Visão Computacional
- Deep Learning
- Inteligência Artificial aplicada à saúde

---

# 🧩 Status do Projeto

🚧 Em desenvolvimento inicial
# PROMPT — Construir o jogo "AI Factory Tycoon" no Roblox Studio

## 0. Seu papel e o ambiente

Você é um desenvolvedor sênior de Roblox. Vai construir, dentro do Roblox Studio aberto nesta máquina, o jogo completo **AI Factory Tycoon**. Use as ferramentas MCP do Roblox Studio (`list_roblox_skills`, `get_roblox_skill`, `get_best_practices`, `search_game_tree`, `inspect_instance`, `search_asset`, `insert_asset`, `generate_procedural_model`, `generate_mesh`, `generate_texture`, `multi_edit`, `execute_luau`, `start_stop_play`, `get_console_output`, `screen_capture`, `save_place`) e as ferramentas de arquivo para criar scripts quando for mais prático.

Antes de qualquer código Roblox:
1. Chame `list_roblox_skills` e carregue com `get_roblox_skill` as skills que se aplicarem (no mínimo `rbx-perf-profiling`, `rbx-unit-test`, `rbx-debug`, `rbx-ugc-validation`, `rbx-instrument-analytics`).
2. Chame `get_best_practices` e siga as APIs atuais recomendadas. Não confie na memória para APIs do Roblox.
3. Chame `get_studio_state` e `search_game_tree` para conhecer o lugar aberto antes de mudar algo.

Regras:
- Trabalhe por fases. Ao fim de cada fase, salve com `save_place` e rode um teste no modo Play.
- Nunca publique o lugar sem pedir antes.
- Toda lógica de economia roda no servidor. O cliente só envia intenções.
- Use `task.wait()` em lotes grandes e divida criações de muitas instâncias em pedaços para não travar o Studio.
- Código e comentários em português do Brasil. Nomes de instâncias e chaves de dados em inglês, em PascalCase para instâncias e camelCase para chaves.
- Se faltar permissão do MCP para alguma ação, pare e diga exatamente qual permissão ligar no Studio.

## 1. Conceito do jogo

- **Nome:** AI Factory Tycoon.
- **Gênero:** Tycoon + simulação com progressão idle e toques ativos.
- **Tema em alta:** inteligência artificial. O jogador comanda uma fábrica que coleta dados, treina modelos de IA e constrói uma cidade de robôs.
- **Público:** 9 a 16 anos, sessões curtas de 5 a 20 minutos, celular primeiro, também PC e controle.
- **Frase de venda:** "Colete dados, treine IAs e construa sua fábrica de robôs."
- **Estilo visual:** galpão futurista limpo, azul-escuro com neon ciano e detalhes em verde-limão. Formas simples e legíveis. Robôs fofos feitos de blocos arredondados. Sem violência.
- **Tom:** alegre, rápido, recompensas frequentes, números crescendo.

## 2. Laço de jogo (gameplay loop)

1. O jogador entra e cai no lobby. Um tutorial curto mostra o plot dele.
2. No plot, começa com uma **Mesa de Coleta** que gera **Dados** quando o jogador clica (20 dados por clique).
3. Compra a primeira **Esteira** e a primeira **GPU Básica**: os dados passam a ser coletados sozinhos.
4. Compra **Servidores** que transformam dados em **Tokens** por segundo.
5. Gasta tokens em **Modelos de IA** (Chatbot → Artista → Programador → Cientista → Robô → AGI). Cada modelo dá um bônus permanente e desbloqueia máquinas novas.
6. Constrói **Robôs Operários** que andam pelo galpão e coletam dados sozinhos.
7. Completa **missões**, ganha **conquistas**, sobe de **nível de fábrica**.
8. Faz **Renascimento** (rebirth) para ganhar **Núcleos de IA** e multiplicadores permanentes.
9. Repete mais rápido, desbloqueia salas novas e disputa os rankings.

## 3. Números e balanceamento

Guarde tudo em módulos de configuração (`GameConfig`, `MachineConfig`, `ModelConfig`, `QuestConfig`, `RebirthConfig`). Nunca espalhe números pelo código.

### 3.1 Recursos
- **Dados:** moeda primária. Coletados por clique, esteira e robôs.
- **Tokens:** moeda de compra. Produzidos por servidores: `tokensPorSegundo = soma(nivelServidor * 2.5) * (1 + bonusModelos) * multiplicadorRebirth * multiplicadorJogo`.
- **Núcleos de IA:** moeda de renascimento. Só gastos na loja de renascimento.
- **Gemas:** moeda rara de recompensas e códigos. Não vendida por dinheiro real para manter o jogo justo. (Opcional: produtos de desenvolvedor só com IDs que o dono configurar.)

### 3.2 Modelos de IA (comprados com Tokens)

| Nível | Modelo | Custo (Tokens) | Bônus | Desbloqueia |
|---|---|---|---|---|
| 1 | Chatbot | 0 (inicial) | +5% tokens | Loja básica |
| 2 | Artista | 1.500 | +15% tokens | Sala de criação, decorações neon |
| 3 | Programador | 12.000 | +30% tokens | Esteira rápida |
| 4 | Cientista | 90.000 | +60% tokens | Laboratório, GPU Avançada |
| 5 | Robô | 700.000 | +120% tokens | Robôs Operários |
| 6 | AGI | 6.000.000 | +250% tokens | Cidade de robôs, efeitos dourados |

Cada modelo deve aparecer no galpão como uma estátua ou holograma que muda quando é comprado.

### 3.3 Máquinas do plot (cada uma tem botão roxo com ProximityPrompt, nunca de graça à distância)

| Máquina | Custo base (Tokens) | Ganho | Escala de custo por nível |
|---|---|---|---|
| Mesa de Coleta | grátis | +20 dados/clique, +5 por nível | 1.15 |
| Esteira | 150 | +1 dado/s, +0.8 por nível | 1.18 |
| GPU Básica | 400 | +10% dados da esteira | 1.22 |
| Servidor | 1.000 | +2.5 tokens/s por nível | 1.25 |
| GPU Avançada | 15.000 | +25% tokens/s | 1.28 |
| Robô Operário | 50.000 | coleta automática de 1 dado/s | 1.30 |

Limite inicial: 25 níveis por máquina. Renascimentos aumentam o limite em +10 (máximo 200).

### 3.4 Renascimento
- Requisito: ter o modelo Chatbot comprado e pelo menos 100 mil tokens totais ganhos na sessão de progresso (mostre a barra).
- Ao renascer: zera dados, tokens, máquinas e modelo; mantém gemas, conquistas, missões diárias, códigos e núcleos.
- Ganho: `Núcleos = floor(3 * (tokensTotais / 100000)^0.6)` mínimo 1.
- Cada núcleo dá +10% em todos os ganhos. Loja de renascimento vende: +25% clique (5 núcleos), +25% esteira (10), +1 robô grátis (25), tema visual dourado (50), modelo inicial Programador (100).

### 3.5 Economia de tempo
- Meta: primeira compra em menos de 30 s; primeiro servidor em 2 min; primeiro renascimento em 10 a 15 min.
- Recompensa offline: até 4 horas de produção de tokens a 50% (100% com passe VIP).

## 4. Sistemas obrigatórios

### 4.1 Dados do jogador e salvamento
- `DataService` com DataStore (`PlayerData_v1`), retry com backoff, `UpdateAsync` com bloqueio de sessão, autosave a cada 60 s, salvar ao sair e em `game:BindToClose`.
- Estrutura: `{ version, data, tokens, tokensTotal, tokensPorSegundoCache, gems, cores, rebirths, modelLevel, machines = { mesa = 1, esteira = 0, gpuBasica = 0, servidor = 0, gpuAvancada = 0, robo = 0 }, quests, achievements, daily = { lastClaim, streak }, codesRedeemed, settings = { music, sfx, lowGraphics }, tutorialDone, playtime }`.
- Migração de versão e valores padrão para campos ausentes.
- Se o DataStore falhar (ex.: Studio sem acesso a API), use um modo de teste em memória e avise no Output, sem travar o jogo.

### 4.2 Plot do tycoon
- Template de plot em `ReplicatedStorage/PlotTemplate` com: piso, paredes baixas, letreiro com nome do dono, 8 pontos de compra, 2 salas bloqueadas por modelo, área de robôs e área de renascimento.
- Cada jogador recebe um plot próprio ao entrar. Plots numerados em `Workspace/Plots/Plot_1..N` (8 no início). Quem sai libera o plot; dados continuam salvos no jogador.
- Comprar máquina: o botão muda de "Comprar — 1.000" para "Nível 5 — 3.051" e fica verde quando há saldo. A máquina aparece na hora e faz uma animação de surgimento.
- Máquinas bloqueadas ficam com cadeado e "Requer Modelo X".
- Cada plot tem uma placa com o nome do dono e o total de tokens/s.

### 4.3 Esteira e geração visível
- Esteira com partes móveis simples (textura deslocada ou blocos que andam por `TweenService`/CFrame em um único `Heartbeat` compartilhado, nunca um loop por parte).
- Dados aparecem como cubos neon que andam da esteira até o processador e somem com partícula. Use pool de no máximo 30 cubos visíveis por plot; acima disso, só contadores para economizar.

### 4.4 Robôs operários
- Modelo de robô por `generate_procedural_model` ou montagem de partes. No máximo 12 robôs visíveis por plot.
- Comportamento: andar entre pontos fixos (waypoints), "coletar" na mesa, "entregar" no servidor. Animação simples por CFrame, sem física.
- Cada robô rende dados/s; o servidor calcula, não o cliente.

### 4.5 Missões
- `QuestService` com 3 missões diárias e 6 missões de história.
- Diárias (exemplo): colete 500 dados, compre 3 níveis de máquina, faça 1 renascimento. Recompensa: gemas e bônus de 10 min.
- História: "Primeiro Chatbot", "10 mil tokens", "Compre um robô", "Alcance o modelo Cientista", "Faça 3 renascimentos", "Chegue à AGI".
- Botão "Resgatar" só ativo quando completo; progresso com barra.

### 4.6 Conquistas
- Pelo menos 15 conquistas com nome, descrição, condição e recompensa em gemas. Exemplos: "Primeiro Clique", "Fábrica Ligada", "10 Robôs", "Milionário", "AGI", "Renascido 5 vezes".
- Notificação deslizante no canto com som.

### 4.7 Diária e códigos
- `DailyService`: 7 dias de recompensa crescente, mostra o dia atual, reseta após 24 h reais; quebrar a sequência volta ao dia 1.
- `CodeService`: códigos resgatáveis uma vez por jogador. Códigos iniciais: `IA2026` (500 gemas), `FABRICA` (bônus de 5 min de tokens), `ROBO` (1 robô grátis). Nunca grave códigos no cliente.

### 4.8 Renascimento
- `RebirthService` com interface própria, confirmação em duas etapas, animação de explosão de luz e cálculo exibido antes de confirmar.
- Após renascer, reconstrói o plot do zero, mantém visuais permanentes e aplica multiplicadores.

### 4.9 Rankings
- Placar global por `tokensPorSegundo` e por `rebirths`, com OrderedDataStore e atualização a cada 60 s, top 50, nome do jogador e valor.
- Placar do servidor atual no lobby (SurfaceGui) e destaque para o top 3.
- Se o DataStore não estiver disponível, mostre um placar local de teste.

### 4.10 Loja e monetização (opcional, sem bloquear o jogo)
- `ShopService` com IDs configuráveis em `MonetizationConfig` (vazios por padrão). Passes: VIP (+100% offline, +25% tokens), x2 Tokens, Auto-Coleta. Produtos: pacotes de gemas.
- Se os IDs estiverem vazios, a loja fica oculta e o jogo funciona 100%.
- Código pronto para `MarketplaceService:PromptGamePassPurchase` e `ProcessReceipt` idempotente com registro de recibo no DataStore.

### 4.11 Eventos sazonais
- `EventConfig` com `activeEvent = "none" | "natal" | "halloween"`. No Natal: neve no lobby, chapéu de Papai Noel nos robôs, modelo "IA do Papai Noel" por tempo limitado e moeda de evento.
- Trocar o evento é só mudar a configuração; nenhum código espalhado.

### 4.12 Tutorial e onboarding
- Tutorial em 4 passos com setas e destaque: clique na mesa, compre a esteira, compre a GPU, compre o servidor.
- Guarde `tutorialDone`. Permitir pular com botão "Pular".
- Dica flutuante para o primeiro renascimento quando o jogador tiver 100 mil tokens totais.

### 4.13 Interface (UI)
- HUD: Dados, Tokens, Tokens/s, Gemas, Núcleos; botões de Loja, Missões, Renascimento, Conquistas, Ranking, Configurações e Códigos.
- Usar `UIEditor`-style com `ScreenGui` própria, `UIScale` para celular, `UIPadding`/`UIListLayout`/`UIGridLayout`. Tema escuro azul com neon ciano. Fontes `Enum.Font.GothamBold`/`FredokaOne` (ou `BuilderSans`).
- Botões grandes para toque (mínimo 44 px), suporte a teclado e controle (gamepad) com seleção visível.
- Efeito de "+20" flutuante ao clicar, animação de saldo, som de compra e erro suave (shake vermelho) quando falta dinheiro.
- Notificações em fila no topo. Janela de recompensa offline com "Coletar".
- Tela de carregamento com dica e barra.

### 4.14 Áudio e efeitos
- Música ambiente calma e sintética no lobby; música eletrônica suave no plot (SoundGroup de Music e SFX separados).
- Sons: clique, compra, erro, conquista, renascimento, moeda. Use `rbxassetid://` de sons públicos (busque em `search_asset`); se não encontrar, crie sons curtos simples ou deixe o evento ligado sem asset e registre no relatório.
- Partículas de moeda ao coletar, brilho neon pulsando com `TweenService`, feixe de luz no renascimento.

### 4.15 Anti-exploit
- Toda compra é validada no servidor: preço atual, pré-requisito de modelo, saldo real, distância do jogador até o botão.
- Coleta por clique tem limite no servidor (máximo 12 cliques/s por jogador) e valida o estado.
- `RemoteEvent`s com validação de tipo, tamanho e taxa. Nenhum RemoteEvent devolve dados de outro jogador.
- Nada de `loadstring`, `HttpService` em runtime ou confiança no cliente.

### 4.16 Performance
- `Workspace.StreamingEnabled = true` quando o lugar permitir; plots distantes não animam.
- Um único loop de servidor para a economia (a cada 1 s) e um único loop de cliente para animações visuais.
- Pool de cubos e partículas; reutilizar conexões; desligar efeitos de plots fora da vista.
- Meta: menos de 2.000 partes por plot; menos de 30 conexões de evento por jogador; sem quedas de quadro no celular (medir com `Statistics`/Device Simulator).

### 4.17 Telemetria e depuração
- `AnalyticsService` com eventos: entrada, primeira compra, primeiro servidor, primeiro renascimento, modelo comprado, tempo de sessão. Use `rbx-instrument-analytics` se disponível.
- Logs claros no Output só em modo Studio. Nenhuma informação pessoal.

## 5. Arquitetura de código

```
ReplicatedStorage/
  Shared/
    Config/            (GameConfig, MachineConfig, ModelConfig, QuestConfig, RebirthConfig, EventConfig, MonetizationConfig, Strings)
    Modules/           (Format, Signal, RateLimiter, Util)
    Remotes/           (RemoteEvents e RemoteFunctions criados por Boot)
  Assets/              (modelos, ícones, sons, template de plot)
ServerScriptService/
  Boot.server.lua      (inicializa serviços na ordem)
  Services/
    DataService.lua
    PlotService.lua
    EconomyService.lua
    MachineService.lua
    RobotService.lua
    QuestService.lua
    AchievementService.lua
    DailyService.lua
    RebirthService.lua
    LeaderboardService.lua
    CodeService.lua
    ShopService.lua
    TutorialService.lua
    AnalyticsService.lua
StarterPlayer/StarterPlayerScripts/
  ClientMain.client.lua
  UI/                  (HUD, ShopUI, QuestUI, RebirthUI, SettingsUI, RankingUI, CodeUI, OfflineRewardUI, NotificationUI)
  Effects/             (FloatingText, Tween, Audio)
StarterGui/            (apenas ScreenGui de carregamento)
```

- `EconomyService` mantém em memória o estado autoritativo por jogador e publica mudanças ao cliente pelo RemoteEvent `StateChanged` (throttle de 4 Hz, nunca todo frame).
- Eventos remotos: `RequestBuy(maquinaOuModelo)`, `RequestClick()`, `RequestRebirth()`, `RequestClaimQuest(id)`, `RequestClaimDaily()`, `RequestRedeemCode(code)`, `RequestClaimOffline()`, `RequestBuyRebirthUpgrade(id)`, `RequestBuyGamePass(id)`. Servidor responde com `ActionResult(ok, motivo, estadoParcial)`.
- Atributos úteis em cada plot: `OwnerId`, `OwnerName`, `PlotIndex`; e em máquinas: `MachineType`, `Level`, `Occupied`.

## 6. Mapa e conteúdo visual

- **Lobby:** plataforma circular com logo "AI FACTORY TYCOON" em 3D, portal de códigos, três placares globais, NPC "Diretor" que explica o jogo, área de teleporte para "Visitar fábrica de amigo" (opcional na fase final).
- **8 plots** em fileira, cada um com 48x48 studs, separados por 8 studs, ligados por passarela iluminada. Use `generate_procedural_model` ou montagem de partes para o galpão, máquinas, servidores, mesas e robôs. Texturas com `generate_texture` (piso metálico azul, painéis neon).
- **Iluminação:** `Lighting.Technology = Future` se disponível, ambiente azul-escuro, `Atmosphere`, `Bloom` suave, `ColorCorrection` leve. Sem sombras pesadas em muitas luzes.
- **Cenário de fundo:** cidade de servidores em silhueta com luzes ciano, sem colisão.

## 7. Plano de construção por fases (execute em ordem, sem parar entre fases)

**Fase 0 — Preparação**
- Ler skills, `get_best_practices`, estado do Studio.
- Apagar apenas o Baseplate/Spawn padrão do lugar, mantendo Terrain se útil.
- Criar a estrutura de pastas e módulos vazios.

**Fase 1 — Mapa e plots**
- Construir lobby, 8 plots e template. Verificar com `screen_capture`.

**Fase 2 — Núcleo de dados e economia**
- `Boot`, `DataService`, `EconomyService`, remotes, HUD básico com Dados e Tokens.

**Fase 3 — Máquinas e compras**
- Mesa, esteira, GPU Básica, servidor com botões, níveis, animação de compra e validade no servidor.

**Fase 4 — Modelos e salas**
- Compra dos 6 modelos, bônus aplicados, estátuas/hologramas, salas bloqueadas.

**Fase 5 — Robôs e visual da esteira**
- Cubos da esteira, pool, robôs operários e waypoints.

**Fase 6 — Missões, conquistas, diária e códigos**
- Serviços e interfaces, notificações.

**Fase 7 — Renascimento, offline e rankings**
- Loja de renascimento, recompensa offline, placares.

**Fase 8 — Loja opcional, evento de Natal e tutorial**
- Configs, UI, tutorial.

**Fase 9 — Polimento**
- Sons, partículas, temas, ajustes de UI para celular, suporte a controle, textos em `Strings`.

**Fase 10 — Teste completo**
- Rodar Play com `start_stop_play`. Testar: clique dá dados; compra debita e aparece; modelo aplica bônus; robô coleta; missão resgata; renascer zera e dá núcleo; sair e entrar mantém dados (se DataStore ativo); recompensa offline aparece; códigos funcionam uma vez; celular via Device Simulator; sem erros no Output.
- Ler `get_console_output` e corrigir todos os erros e avisos.
- Medir performance básica (Statistics: memória, partes, tempo de script) e reduzir se necessário.

**Fase 11 — Entrega**
- Salvar com `save_place`. Não publicar.
- Relatar: o que foi criado, lista de arquivos, resultados dos testes, o que ficou pendente e capturas de tela do lobby e de um plot.

## 8. Critérios de pronto

- Um jogador novo entende o jogo sem ajuda externa e faz a primeira compra em menos de 30 s.
- Todas as máquinas, modelos, missões, conquistas, renascimento, diária, códigos, offline e rankings funcionam no Play.
- Nenhum erro no Output durante 3 minutos de jogo.
- UI legível em celular retrato e paisagem, e navegável por controle.
- Dados persistem entre sessões (quando API Services estiver ligado) e há fallback seguro quando não estiver.
- Economia validada no servidor; cliente não consegue duplicar dinheiro por RemoteEvent.
- Sem plugins de terceiros: use apenas ferramentas do Studio e MCP.

## 9. O que não fazer

- Não publicar nem gastar Robux.
- Não instalar plugins nem usar código de terceiros sem permissão do dono.
- Não usar imagens, músicas ou modelos com direitos autorais fora do catálogo Roblox.
- Não pedir dados pessoais nem criar sistemas de chat próprio.
- Não deixar números de balanceamento soltos no código.

## 10. Formato do relatório final

1. Resumo do jogo em 3 linhas.
2. Estrutura de scripts e objetos criados.
3. Resultados dos testes (o que passou, o que falhou, evidências do Output).
4. Capturas de tela do lobby e do plot.
5. Pendências que dependem do dono (ex.: ligar API Services, configurar IDs de passes, publicar).

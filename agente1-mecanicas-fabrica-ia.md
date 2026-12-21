# Parte 1 — Agente 1: mecânicas da fábrica, mais IA e upgrade vertical

Briefing de trabalho para um agente. Leia tudo antes de editar o jogo.
Este é o trabalho da Parte 1. O visual do mundo (Workspace, Lighting) é da Parte 2 (`agente2-visual-dentro-do-pc.md`). Não faça o trabalho da Parte 2.

## 0. Contexto rápido

- Jogo: **AI Factory Tycoon** no Roblox Studio (lugar aberto, placeId 103997380388950, não publicado, modo Edit). Versão salva mais recente: **46**.
- Documentos do projeto: `C:\Users\User\RobloxStudio\` — `PROMPT_AI_Factory_Tycoon.md` (conceito e regras), `RELATORIO_FINAL.md` (estado atual), `fase9-ledger.md` (mudanças por versão), `capturas/`.
- Código no Studio:
  - `ReplicatedStorage.Shared.Config.*`: `GameConfig`, `MachineConfig`, `ModelConfig`, `QuestConfig`, `RebirthConfig`, `EventConfig`, `MonetizationConfig`, `Strings`.
  - `ReplicatedStorage.Shared.Modules.*`: `Format`, `Signal`, `RateLimiter`, `Util`.
  - `ReplicatedStorage.Remotes/`: criada em runtime por `Boot` (os remotes são criados por código no servidor).
  - `ServerScriptService.Boot` (Script) e `ServerScriptService.Services.*` (16 ModuleScripts: `DataService`, `PlotService`, `EconomyService`, `MachineService`, `ModelService`, `RobotService`, `QuestService`, `AchievementService`, `DailyService`, `CodeService`, `RebirthService`, `LeaderboardService`, `ShopService`, `TutorialService`, `EventService`, `AnalyticsService`).
  - `StarterPlayer.StarterPlayerScripts.ClientMain` (LocalScript, HUD e painéis, 1.692 linhas).
  - `StarterGui.LoadingScreen` (LocalScript `LoadingController`).
- Dados do jogador: DataStore `PlayerData_v1` via `DataService` (defaults + merge + autosave 60 s + `UpdateAsync` com trava de sessão). `StateChanged` sincroniza o estado ao cliente; `ActionResult` devolve o resultado das ações.
- Recursos: Dados, Tokens, Núcleos de IA, Gemas. Máquinas atuais: `mesa`, `esteira`, `gpuBasica`, `servidor`, `gpuAvancada`, `robo` (limite 25 níveis, +10 por renascimento, máximo 200). Modelos atuais: `Chatbot` → `Artista` → `Programador` → `Cientista` → `Robô` → `AGI` (6 níveis). Já existem: robôs operários, renascimento + loja de núcleos, missões, conquistas, diária, códigos, ranking, recompensa offline, tutorial, evento, Loja (passes/produtos, IDs 0) e vitrine de GPUs com 4 tiers (Básica e Avançada compráveis; Neural e Singularidade aparecem como "conceito").
- Regras do projeto (obrigatórias): lógica de economia só no servidor (o cliente só envia intenções); números de balanceamento em configs (nunca espalhados); código e comentários em pt-BR; instâncias em PascalCase e chaves em camelCase; `task.wait()` em lotes grandes; sem plugins de terceiros; não publicar o lugar; não gastar Robux; `save_place` ao fim de cada etapa; testar em Play e conferir o Output; atualizar `fase9-ledger.md`, `RELATORIO_FINAL.md` e `capturas/`.
- Ferramentas: use as ferramentas MCP do Roblox Studio (`list_roblox_skills`, `get_roblox_skill`, `get_best_practices`, `search_game_tree`, `inspect_instance`, `execute_luau`, `multi_edit`, `start_stop_play`, `get_console_output`, `screen_capture`, `save_place`) e as ferramentas de arquivo para editar os documentos.
- Perfil real de teste (maybekn7, UserId 10482391990) já tem progresso no DataStore (mesa 5, esteira 1, gpuBasica 2, servidor 2, 35 gemas, códigos resgatados). Campos novos em `DataService.defaults` precisam de migração suave (o merge já cobre; teste com o perfil carregando sem erro).

## 1. Objetivo

Dar mais profundidade e mais tempo de jogo ao jogo, com foco em:
1. **Mecânicas novas dentro da fábrica** (máquinas e recursos novos, compras e melhorias com decisão).
2. **Upgrade vertical** (progressão em níveis cada vez mais altos: nível de fábrica, modelos 7–10, pesquisa de IA).
3. **Muito mais IA** (novos modelos, pesquisa / árvore de tecnologia, automação).
4. **Interface** (HUD e painéis novos, claros, responsivos em PC, celular e controle).

Não mexa no visual do mundo (geometria do cenário, Lighting, céu). Isso é da Parte 2.

## 2. O que construir (ordem sugerida; cada etapa tem save_place, Play e registro no ledger)

### Etapa 1A — Nível de Fábrica (o upgrade vertical principal)

- Novo config `ReplicatedStorage.Shared.Config.FactoryConfig`:
  - `MaxLevel = 30`.
  - XP de fábrica (`factoryXp`) por nível: função/tabela ajustável (sugestão: `xpNeed(n) = floor(500 * 1.35 ^ (n - 1))`, cresce rápido para dar semanas de jogo).
  - Títulos por faixa: 1–4 "Galpão", 5–9 "Oficina", 10–14 "Fábrica", 15–19 "Laboratório", 20–24 "Data Center", 25–29 "Campus de IA", 30 "Singularidade".
  - Bônus: +2% em tokens/s por nível (aplicado em `EconomyService.computeRates`).
  - Marcos de nível (desbloqueios): 5 = +1 robô grátis; 10 = libera GPU Neural; 15 = libera `dataLake`; 20 = libera GPU Singularidade; 25 = +1 slot de robô; 30 = título "Singularidade" + bônus extra (+25% tokens/s). Coloque todos os números no `FactoryConfig`.
- Ganho de XP: fração dos tokens ganhos (ex.: `xpPerToken`), mais bônus fixos por compra de nível de máquina, por modelo comprado e por renascimento (valores no config).
- Persistência: `factoryXp` (e nível derivado ou salvo) em `DataService.defaults`, incluído no `StateChanged`. O nível de fábrica é permanente (não zera no renascimento, como gemas e conquistas).
- `PlotService`: o letreiro `OwnerText` do plot pode mostrar "Nv N" do dono (sem mudar geometria).
- UI: barra de XP de fábrica no topo (compacta, com "FÁBRICA Nv N — Título") e painel "FÁBRICA" no MenuBar (nível, XP atual/próximo, bônus, lista de marcos). Textos em `Strings`.
- Novos remotes (criados no `Boot`) se precisar; toda validação no servidor; use o `RateLimiter` e o padrão de `ActionResult` existente.

### Etapa 1B — Mais IA: modelos de Nível 7 a 10

- Em `ModelConfig`, acrescente:
  - Nível 7: **Pesquisador** — 30.000.000 tokens, +400% tokens, desbloqueia o Laboratório de Pesquisa.
  - Nível 8: **Engenheiro** — 150.000.000 tokens, +700% tokens, desbloqueia o Roteador Quântico.
  - Nível 9: **Mente Coletiva** — 800.000.000 tokens, +1.200% tokens, desbloqueia a GPU Singularidade.
  - Nível 10: **Superinteligência** — 4.000.000.000 tokens, +2.500% tokens, desbloqueia o tema visual "Singularidade" (efeito/cores no HUD; a geometria é da Parte 2).
- Siga a fórmula existente de `EconomyService.computeRates` (leia o código; não invente outra fórmula). Garanta que `ModelService.updateHologram`, conquistas, missões e `QuestConfig` não quebrem com `modelLevel` 7–10 (ex.: conquista "AGI" usa `>= 6`).
- A compra de modelos e a vitrine/UI devem listar os 10 níveis (o agente inspeciona onde os modelos são comprados hoje e amplia; mantenha os modelos em Robux como estão, sem mudar IDs).

### Etapa 1C — Máquinas novas na fábrica (e GPUs Neural/Singularidade compráveis)

- Em `MachineConfig` e `MachineService`, acrescente (custos e ganhos são sugestões; ajuste o balanceamento e registre no config):
  - `gpuNeural`: +40% tokens/s por nível, custo base 250.000, escala 1.30, requer modelo Cientista e nível de fábrica 10.
  - `gpuSingularidade`: +100% tokens/s por nível, custo base 10.000.000, escala 1.35, requer Mente Coletiva e nível de fábrica 20.
  - `dataLake` (Lago de Dados): cada nível +4% de eficiência na recompensa offline (base 50%, teto 100% — conferir o cálculo offline em `EconomyService`/`DataService`), custo base 3.000, escala 1.24, requer modelo Artista.
  - `bracoMecanico` (Braço Mecânico): +2 dados/s automáticos por nível, custo base 8.000, escala 1.26, requer modelo Programador.
  - `roteador` (Roteador Quântico): +2% tokens/s por nível por modelo comprado (`1 + 0.02 * nivel * modelLevel`), custo base 60.000, escala 1.25, requer modelo Engenheiro.
- Cada máquina nova precisa de `SHAPES` e de um construtor visual próprio em `MachineService` (siga o padrão de `buildGpuVisual` das GPUs: peças por código, cores do tema, `Pulse` só onde fizer sentido), botão roxo com ProximityPrompt, texto "Requer Modelo X" quando bloqueada e status correto na vitrine da Loja (Neural e Singularidade deixam de ser "conceito").
- Os novos bônus entram em `EconomyService.computeRates` e no cálculo de clique/dados, validados no servidor.

### Etapa 1D — Pesquisa de IA (uma mecânica nova de progressão)

- Novo recurso **Pontos de Pesquisa** (`researchPoints`) e novo config `ReplicatedStorage.Shared.Config.ResearchConfig`:
  - Geração: `researchPerSec = baseRate * (1 + 0.25 * modelLevel) * (1 + 0.10 * factoryLevel)` (valores no config), acumulada no servidor (um único loop, sem loop por jogador com espera longa).
  - Árvore com 9 a 12 nós em 3 ramos (Dados, Tokens, IA), cada nó com custo em pontos, requisito (nó anterior) e efeito permanente no servidor. Exemplos: Coleta Otimizada (+15% clique), Esteira Neural (+20% dados/s), Armazenamento em Nuvem (+10% offline), Inferência Rápida (+15% tokens/s), Compressão de Modelos (+20% tokens/s), Cluster Distribuído (+25% tokens/s), AutoML (modelos custam 10% menos), Treino Supervisionado (+25% XP de fábrica), Enxame (+1 slot de robô).
  - Persistência: `research = { points = 0, nodes = {} }` em `DataService.defaults`, sync em `StateChanged`. Novo remote de intenção (ex.: `RequestResearchNode`) com validação total no servidor (nó existe, requisito, saldo) e `ActionResult`.
- UI: painel "PESQUISA" no MenuBar (3 ramos, cartões com custo, efeito, botão "Pesquisar" verde quando há saldo, estado bloqueado/concluído). Textos em `Strings`. Mantenha o padrão visual dos painéis existentes (mesma borda, mesmo título, mesma escala responsiva).

### Etapa 1E — Interface (HUD e feedback)

- Barra de XP de fábrica no topo, abaixo da TopBar (compacta; no celular em retrato não pode cobrir nem empurrar `CollectButton`, `MenuBar`, `TutorialUI`, `OfflineReward`, `EventInfo`, `Toast`). Ajuste `refreshHudLayout`/`updatePanelScale` se precisar.
- Botões novos no MenuBar: "FABRICA" e "PESQUISA" (ícones/cores no padrão atual).
- Feedback: toast e som para subir de nível de fábrica, para nó de pesquisa concluído e para desbloqueio de máquina/modelo; animação curta na barra de XP. Sons: usar os `SoundGroups` existentes e, se precisar de IDs novos, `search_asset` com assets gratuitos (nunca pagos).
- Acessibilidade: seleção visível (`SelectionImageObject`), gamepad/teclado (o padrão já existe para painéis), botões com altura mínima 44 px no celular, textos legíveis em retrato.
- Melhore a clareza dos painéis existentes (Missões, Loja, Renascimento) só onde for necessário para apresentar os novos recursos (dados novos: nível de fábrica, pesquisa, novas máquinas/modelos). Não reescreva o `ClientMain` à toa.

### Etapa 1F (opcional, se sobrar tempo) — Loja de núcleos

- Ampliar a loja de renascimento (`RebirthConfig`/`RebirthService`) com itens repetíveis de fim de jogo: "+10% XP de Fábrica" (custo crescente) e "+1 Robô grátis" repetível. Manter os 5 itens atuais e os preços atuais.

## 3. Fronteira com o Agente 2 (Parte 2)

- **Você (Agente 1) é dono de:** `ReplicatedStorage.Shared.Config.*` (novos `FactoryConfig` e `ResearchConfig`; alterações em `MachineConfig`, `ModelConfig`, `GameConfig`, `Strings`), `ReplicatedStorage.Shared.Modules.*`, os remotes criados pelo `Boot`, `ServerScriptService.Boot`, `ServerScriptService.Services.*` e `StarterPlayer.StarterPlayerScripts.ClientMain` (HUD e painéis).
- **Não mexa em:** geometria do cenário (`Workspace.Lobby`, `Workspace.Background`, `Workspace.Ground`, `Workspace.GroundDetail`, `Workspace.Plots.*.PlotDetails`), `Lighting`, `StarterGui.LoadingScreen`, `StarterPlayer.StarterPlayerScripts.EnvironmentMain` (novo, do Agente 2).
- **Não renomeie, não mova e não apague:** `Workspace.Plots.Plot_1..Plot_16`, `Workspace.Lobby` (SpawnPoint, Leaderboards, LobbyDetail), `Workspace.PlotTemplate`, `ReplicatedStorage.PlotTemplate`, `Workspace.Ground`, atributos `Pulse` e `PlotIndex`/`OwnerId`/`OwnerName`/`OwnerText`. O Agente 2 vai mexer no cenário para o tema "dentro de um PC"; o seu código não deve depender de cores ou posições específicas do cenário.
- Exceção combinada: `MachineService` pode criar as novas máquinas em código dentro dos plots (faz parte da sua etapa 1C). O Agente 2 não mexe nessas máquinas.
- **Coordenação:** o lugar é um só. Antes de começar, leia `fase9-ledger.md` (última versão e últimas mudanças). Faça `save_place` ao fim de cada etapa e registre a versão no ledger. Se o outro agente já tiver salvado uma versão maior, releia o ledger para incorporar o que ele mudou. Se possível, evite editar o Studio no mesmo instante que o outro agente.

## 4. Testes e critérios de aceite

- Cada etapa: `save_place` (anote o número da versão) → Play → `get_console_output` **sem erros de script** (só as linhas esperadas: `[Boot]`, `[Analytics] ...`, `[Client] HUD pronto`) → teste funcional → capturas em `capturas/` (`v47_...jpg` ou a versão da etapa) → atualizar `fase9-ledger.md` (nova seção com a versão) e `RELATORIO_FINAL.md` (nova seção 3.x e cabeçalho com a versão mais recente).
- Para testar rápido, use valores temporários (custos reduzidos, XP reduzido etc.) e **restaure e confira** todos os valores no Edit depois (como já foi feito nas versões anteriores).
- Regressão obrigatória no Play: clique, compra de máquina, compra de modelo, renascimento, recompensa offline, Loja, tutorial, telemetria (`[Analytics]` sem erro) e carregamento do perfil real (maybekn7) com os campos novos preenchidos pelos defaults.
- Responsividade: Device Simulator iPhone 13 em paisagem e retrato (painéis novos e barra de XP dentro da tela, sem sobreposição); HUD desktop 2092×1132.
- Performance: manter 60 FPS no Device Simulator; loops únicos (um Heartbeat/um timer no servidor); não criar instâncias por frame; não multiplicar partes com `Pulse`.
- Não publique, não gaste Robux, não altere IDs em `MonetizationConfig`.

## 5. Entrega esperada

- Código funcionando no lugar, salvo com `save_place`, testado em Play, com Output limpo.
- `fase9-ledger.md` e `RELATORIO_FINAL.md` atualizados e capturas novas em `capturas/`.
- Resumo final curto: o que mudou, o que foi testado, o que ficou pendente.

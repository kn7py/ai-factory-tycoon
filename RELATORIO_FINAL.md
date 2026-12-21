# Relatório Final — AI Factory Tycoon (Fases 0 a 11)

Lugar: "Experiência sem título" (placeId 103997380388950, universeId 10791850326) — Studio em modo Edit, salvo na nuvem via TeamCreate (`save_place` status Saved). Não publicado. API Services ligado no Studio pelo dono. Versão salva mais recente: 46 (vitrine de GPUs 3D na Loja e mais detalhes no mapa: holograma do núcleo de IA, outdoors, drones, árvores de dados, letreiros e pontes nas torres, beacons e trilhas de neon no chão; inclui os 16 plots espelhados, o Diretor R6, as GPUs/robô detalhados e os 3 modelos de IA em Robux da v45 e a correção da carga do DataStore da v42).

## 1. Resumo do jogo (3 linhas)

AI Factory Tycoon é um tycoon de fábrica de IA: o jogador coleta dados clicando, compra e evolui máquinas no seu plot e compra modelos de IA que aumentam a produção de tokens.
Há 16 plots (8 à frente e 8 espelhados atrás do spawn), robôs operários, missões, conquistas, diária, códigos, renascimento com núcleos e loja de melhorias, ranking, recompensa offline, tutorial, evento de Natal e loja de passes/produtos (sempre visível; itens sem ID aparecem como "Indisponível").
A economia é validada no servidor, o HUD se adapta a celular (paisagem e retrato), tem seleção visível para teclado/controle, áudio em grupos separados e telemetria leve apenas em Studio.

## 2. Estrutura de scripts e objetos criados

### ReplicatedStorage
- `Shared/Config/`: `GameConfig`, `MachineConfig`, `ModelConfig`, `QuestConfig`, `RebirthConfig`, `EventConfig`, `MonetizationConfig`, `Strings` (novo na Fase 9: menus, títulos de painéis, tutorial, offline, dica de renascimento).
- `Shared/Modules/`: `Format`, `Signal`, `RateLimiter`, `Util`.
- `Remotes/` (pasta vazia em Edit; criada em runtime por `Boot`): `RequestClick`, `RequestBuy`, `RequestBuyModel`, `RequestRebirth`, `RequestClaimQuest`, `RequestClaimDaily`, `RequestRedeemCode`, `RequestClaimOffline`, `RequestBuyRebirthUpgrade`, `RequestBuyGamePass`, `RequestBuyEventModel`, `RequestSkipTutorial`, `RequestSetSetting`, `StateChanged`, `ActionResult`.
- `Assets/`: modelos/apoio visual; `PlotTemplate` (Model, molde dos plots).

### ServerScriptService
- `Boot` (Script): inicializa e inicia os serviços na ordem.
- `Services/` (16 ModuleScripts): `DataService`, `PlotService`, `EconomyService`, `MachineService`, `ModelService`, `RobotService`, `QuestService`, `AchievementService`, `DailyService`, `CodeService`, `RebirthService`, `LeaderboardService`, `ShopService`, `TutorialService`, `EventService`, `AnalyticsService` (implementado na Fase 9 e registrado no Boot).

### StarterPlayer / StarterPlayerScripts
- `ClientMain` (LocalScript): HUD completo (`GameHUD`), painéis (Missões, Diária, Renascimento + loja de núcleos, Conquistas, Ranking, Códigos, Loja, Evento, Configurações), fila de notificações, tutorial com seta, neve local, áudio (SoundGroups `MusicGroup`/`SfxGroup`), partículas de moeda, seleção visível e UIScale responsivo. Ao final define o atributo `HudReady` no jogador.
- Pastas `UI/` e `Effects/` (criadas na Fase 0).

### StarterGui
- `LoadingScreen` (ScreenGui: `ResetOnSpawn=false`, `IgnoreGuiInset=true`, `DisplayOrder=100`) com `LoadingController` (LocalScript): constrói a tela de carregamento no `PlayerGui` (CanvasGroup com fundo azul-escuro em gradiente, título "AI FACTORY TYCOON", subtítulo, cartão "DICA" com 8 dicas de `Strings.Loading` trocando a cada 3 s, barra com preenchimento em gradiente ciano→lima, percentual e status). `UIScale` 0,52–1,3 conforme `ViewportSize`. Aguarda `HudReady`, personagem e `Workspace.Plots`; mostra no mínimo 2,2 s (+ atributo opcional `HoldSeconds`, padrão 0), anima até 100%, mostra "PRONTO!", faz fade de 0,45 s, destrói a tela e define `LoadingDone`. É o único ScreenGui em StarterGui.

### Workspace
- `Lobby` (logo, placares `BoardTokens`, `BoardRebirths`, `BoardFactories`, portal de códigos, NPC Diretor, `LobbySnow` local no cliente).
- `Plots/Plot_1..Plot_8` (96x96, centros x = -392 + (i-1)*112, z = 200; `GameConfig.MapScale = 2`): piso, paredes, neon, `PurchasePoints/Slot_1..8`, `RebirthAltar`, `Machines` e `Robots` (runtime), `ModelHologram`, salas, `RobotArea`.
- `Ground` (1080x4x640 em (0,-4,120)), `LobbyBridge` (56x2x48 em z=94), `PlotWalkway` (896x2x36 em z=134), `Terrain`; `SpawnPoint` em `Lobby` (0,1,-12) 20x2x20. `LobbyDetail` (detalhes visuais do lobby) e `PlotDetails` em cada plot. `Workspace.StreamingEnabled = true` (Fase 9).
- Em execução o cliente cria `CollectFx` (Part local com `CoinParticles`); o servidor cria `RebirthBeam` temporário no renascimento.

### Polimento da Fase 9 (resumo)
- Áudio: grupos `MusicGroup` e `SfxGroup` no SoundService; músicas `MusicLobby` (9125899093) e `MusicPlot` (86710632261560), alternadas por proximidade do plot; efeitos `SfxClick` (88442833509532), `SfxCoin` (135483737426662), `SfxBuy` (81978059279787), `SfxError` (91501650514390), `SfxAchievement` (9041792228), `SfxRebirth` (1390124665) — todos gratuitos do Creator Store via `search_asset`. `settings.music`/`settings.sfx` controlam o volume dos grupos.
- Partículas: `CoinParticles` (ParticleEmitter com textura interna `sparkles_main.dds`), 6 partículas emitidas por clique.
- Neon: `ModelHologram` pulsa com TweenService em loop (Transparência 0,60 → 0,99 → 0,61 medidos).
- Renascimento: `RebirthBeam` (Neon, 44 studs) criado no altar e destruído após ~1,25 s.
- UI: Toast com shake suave + som de erro quando `ActionResult` é falso; `SelectionImageObject` (UIStroke verde-lima) em CollectButton, MenuBar, botões de painel e Pular tutorial; `GuiService:AddSelectionParent("MenuBar", menuBar)`; `UIScale` em TopBar, CollectButton e MenuBar; textos principais via `Strings`.
- Temas: tema dourado (`rebirthUpgrades.goldTheme`) e evento de Natal (`ActiveEvent = "natal"`) mantidos da Fase 8.

## 3. Resultados dos testes

### 3.1 Teste completo de jogador novo (Play com valores temporários, depois restaurados)
Para percorrer o fluxo completo em tempo viável, os custos foram reduzidos temporariamente no Edit e restaurados ao final (ver 3.3). Perfil novo em memória (DataStore do Studio desligado).

| Teste | Resultado | Evidência observada |
|---|---|---|
| Recompensa offline | Passou | Popup: "Você ficou fora por 1h 0m / Ganhou +18.0K tokens de produção offline"; ao coletar: TOKENS 0 → 18.0K, popup oculto, toast "Recompensa offline: +18.0K tokens". |
| Clique dá dados | Passou | 8 cliques → DADOS 160 e tutorial "2/4 Compre a Esteira..."; 16 cliques → DADOS 320 e conquista "Primeiro Clique (+5 gemas)". |
| Compra de máquinas debita e aparece | Passou | Esteira: DADOS 300, tutorial 3/4, toast "Esteira nível 1"; GPU Básica: tutorial 4/4; Servidor: tutorial some, TOKENS/S 0/s → 3/s. Mesa: "Mesa de Coleta nível 2". |
| Bônus de modelo | Passou | Modelos comprados em sequência: Chatbot → Artista → Programador → Cientista → Robô; TOKENS/S 3 → 4 → 5 → 8/s; conquista "Artista (+15 gemas)". |
| Robô operário | Passou | Robô Operário nível 1; pasta `Robots` com 7 partes: Pack, Head, HatBrim, Body, Hat, HatPom, Eye (chapéu de Natal). Código ROBO depois adicionou outro robô (7 → 14 partes). |
| Missão diária | Passou | `dailyMachines`: GEMAS 70 → 78, toast "Missão resgatada: Compre 3 níveis (+8 gemas, bônus de 10m 0s)". Após renascer, `dailyRebirth`: GEMAS 613 → 623 (+10 gemas), toast correspondente. |
| Diária | Passou | GEMAS 78 → 83, DADOS 275 → 363, toast "Diária dia 1: +5 gemas". |
| Códigos únicos | Passou | IA2026: GEMAS 83 → 593 (+500), toast "Código IA2026: +500 gemas"; repetido: GEMAS continuou 593 e toast "Código já resgatado."; ROBO: +1 robô (7 → 14 partes), toast "Código ROBO: +1 Robô Operário grátis"; FABRICA: toast "Código FABRICA: bônus de tokens por 5 min". |
| Configurações de áudio | Passou | `MusicGroup.Volume` 1 → 0 → 1 e `SfxGroup.Volume` 1 → 0 → 1 conforme remotes de configuração. |
| Renascimento | Passou | Antes: DADOS 521, TOKENS 19.3K, 17/s, NÚCLEOS 0, GEMAS 593, modelo Robô. `RebirthBeam` presente a 0,25 s e removido após 1,25 s; toast "Renascimento! +70 núcleos de IA"; depois: DADOS 0, TOKENS 0, 0/s, NÚCLEOS 70, GEMAS 613 ( +20 da conquista "Renascido"), modelo Chatbot; `Machines` com 1 (mesa inicial), `Robots` vazio. |
| Persistência entre sessões | Passou com API Services (ver 3.7) | Teste real em 4 sessões de Play: o 1º teste revelou um bug na carga (`DataService` linha 87), corrigido e salvo na v42; depois da correção, os dados das Sessões 2 → 3 → 4 (máquinas, gemas, tutorial, tokens, tokens/s) carregaram do DataStore e a recompensa offline real apareceu (+305 tokens por 3m 53s). |
| Evento de Natal | Passou (Fase 8 + revalidado) | `EventInfo`: "Natal | Moedas: 0"; 60 flocos de neve locais; robô com partes Hat/HatBrim/HatPom; compra do modelo de evento e moeda por 25 cliques testadas na Fase 8. |

### 3.2 Play final com valores reais (sem temporários)
- Jogador novo: DADOS 0, TOKENS 0, 0/s, GEMAS 0, NÚCLEOS 0, modelo Chatbot; tutorial "1/4 Clique em COLETAR para ganhar dados."; botão "COLETAR +20"; popup offline oculto; `EventInfo` "Natal | Moedas: 0"; 60 flocos; `Plot_1` presente no cliente; `StreamingEnabled = true`.
- Sons: `MusicLobby` tocando no lobby e `MusicPlot` tocando dentro do plot; 8 objetos `Sound` criados no SoundService com os IDs acima (a audição/qualidade não foi avaliada por ferramenta; foi verificado `IsPlaying`, volumes e troca de faixa).
- 3+ minutos de jogo contínuos (Play final ficou ativo por mais de 3 min: verificações, capturas, medições e 150 s adicionais de espera) sem erros de script no Output.
- Device Simulator (iPhone 13, 844x390):
  - Paisagem: viewport 749x388; `UIScale` 0,72 em TopBar, CollectButton (148 → 106,56 px) e MenuBar; todos os botões e chips visíveis.
  - Retrato: viewport 388x762; `UIScale` 0,72; TopBar com largura 265 px dentro dos 388 px; CollectButton 106,56 px; TutorialUI 360 px; MenuBar 80,64 x 272,16 px; todos os elementos dentro da tela. Os chips do topo ficam compactos no retrato (menores, porém legíveis na densidade do aparelho).
  - Simulação encerrada com `StopSimulationAsync`; viewport voltou a 2092x1132 com `UIScale` 1.
- Performance básica (Play final, cliente): 60 FPS (180 quadros em 3,01 s), 535 BaseParts visíveis no workspace do cliente (streaming), 1055 instâncias, 2762 MB em `Stats:GetTotalMemoryUsageMb()` (inclui o processo do Studio), ping ~41 ms. No Edit: 444 BaseParts no lugar inteiro; cada plot tem poucas dezenas de partes (bem abaixo da meta de 2.000/plot). Server memory em Edit: 434 MB.

### 3.3 Valores temporários usados e restauração conferida
- Temporários: `MachineConfig` mesa=20, esteira=20, gpuBasica=20, servidor=20, robo=10; `ModelConfig` Artista=30, Programador=40, Cientista=50, Robô=60; `RebirthConfig.RequiredTokens=100`; `DataService.defaults` `lastSeen = os.time() - 3600` e `tokensPerSecondCache = 10` (para simular 1 h offline).
- Restaurados e conferidos no Edit após os testes: mesa=100, esteira=150, gpuBasica=400, servidor=1000, gpuAvancada=15000, robo=50000; Chatbot=0, Artista=1500, Programador=12000, Cientista=90000, Robô=700000, AGI=6000000; `RebirthConfig.RequiredTokens=100000`; `DataService.defaults` com `lastSeen = 0`, `pendingOffline = {tokens=0, seconds=0}`, sem resquícios de `os.time() - 3600`.

### 3.4 Evidências do Output (Play final)
```
[Boot] AI Factory Tycoon: servidor iniciado
DataStoreService: StudioAccessToApisNotAllowed: Studio access to APIs is not allowed. API: GetAsync, Data Store: PlayerData_v1
[DataService] DataStore indisponivel; usando memoria: 502: API Services rejected request with error. Error code: 7 Reason: Studio access to APIs is not allowed.
[Analytics] entry
[Client] HUD pronto
DataStoreService: StudioAccessToApisNotAllowed: Cannot write to DataStore from studio if API access is not enabled. API: SetAsync, Data Store: LeaderboardTokens_v1
DataStoreService: StudioAccessToApisNotAllowed: Studio access to APIs is not allowed. API: GetSortedAsync, Data Store: LeaderboardRebirths_v1
[LeaderboardService] OrderedDataStore indisponivel; usando placar local de teste.
```
- Todos os avisos restantes são do DataStore/OrderedDataStore desligados no Studio (API Services), tratados por fallback; não houve erro de script Luau no período.
- O aviso "Setting GuiService.SelectedObject to invalid GuiObject" encontrado no primeiro Play da Fase 9 foi corrigido (removida a atribuição direta de `SelectedObject`; a seleção usa `SelectionImageObject` + `AddSelectionParent`) e não reapareceu.
- `[Analytics] entry` confirmou o AnalyticsService; os demais eventos (`first_purchase`, `first_server`, `first_rebirth`, `model_bought`, `session_time`) estão implementados com logs apenas em Studio (`RunService:IsStudio()`), sem dados pessoais.
- Com API Services ligado (v42), o Output dos Plays teve só `[Boot] AI Factory Tycoon: servidor iniciado`, `[Analytics] entry`, linhas `[Analytics]` de eventos e `[Client] HUD pronto`; nenhum aviso de DataStore/OrderedDataStore.

### 3.5 Tela de carregamento e FPS no Device Simulator (versão 40)
- **Tela de carregamento** (`StarterGui.LoadingScreen` + `Strings.Loading`): título, subtítulo, cartão "DICA" com 8 dicas em rotação a cada 3 s, barra em gradiente ciano→lima com percentual e status "CARREGANDO..." → "PRONTO!". Aguarda `HudReady` (definido pelo `ClientMain`), personagem e plots; mínimo 2,2 s; fade de 0,45 s.
- Teste em desktop (viewport 2092x1132): centro 884x546 na escala 1,30 em (604,235); barra e percentual evoluíram (43% → 53% → 59%) e dicas trocaram ("Modelos de IA...", "Use códigos..."); após 100% a tela some e `LoadingDone=true`.
- Teste em iPhone 13 retrato (viewport 388x762): centro 354x218 na escala 0,52 em (17,214); cartão de dica 318x70; tudo dentro da tela. Capturas `capturas/loading.png` e `capturas/loading_mobile_retrato.png`.
- Play final com padrão (`HoldSeconds=0`): `LoadingDone=true`, `HudReady=true`, `GameHUD=true`, `LoadingScreen` destruída, viewport restaurado 2092x1132; Output sem erros de script. O atributo temporário `HoldSeconds` (12) usado nas capturas foi restaurado para 0 e conferido.
- **FPS no Device Simulator (iPhone 13)**, medido no cliente com `RunService.RenderStepped` contando quadros durante 6 s (limite do Roblox = 60 FPS):
  - Lobby, retrato (388x762): 361 quadros / 6,02 s = **60,0 FPS**.
  - Lobby, paisagem (749x388): 360 quadros / 6,00 s = **60,0 FPS**.
  - Plot_1, paisagem (749x388), com 12 cliques durante a medição: 367 quadros / 6,12 s = **60,0 FPS**.
  - Plot_1, retrato (388x762): 361 quadros / 6,02 s = **60,0 FPS**.
  - Cliente: 2.850 BaseParts, ~2.858–2.861 MB em `Stats:GetTotalMemoryUsageMb()` (inclui o Studio). Simulação encerrada com `StopSimulationAsync`; viewport voltou a 2092x1132.

### 3.6 Falhas / limitações
- Renascer com DataStore real não foi testado (o usuário de teste não renasceu, para não zerar o progresso); `LeaderboardRebirths_v1` foi validado com 0 renascimentos.
- Qualidade e existência audível dos sons não pôde ser avaliada (sem monitoramento de áudio); os IDs são de assets gratuitos do Creator Store e o estado de reprodução foi confirmado.
- No celular em retrato, os chips do topo ficam compactos (todos cabem na tela, sem cortes).
- O FPS foi medido no Device Simulator do Studio (desktop), que atingiu o limite de 60 FPS; não foi medido em aparelho físico.

### 3.7 Persistência real e rankings (API Services ligado, v42)
O dono ativou "Enable Studio Access to API Services" no Studio. Teste real com o usuário de teste (UserId 10482391990, maybekn7), DataStores `PlayerData_v1`, `LeaderboardTokens_v1` e `LeaderboardRebirths_v1`.
- **Sessão 1 (perfil novo, `GetAsync` = nil):** Output sem avisos; `DataService.MemoryOnly=false`. 88 cliques (1,76K dados; conquistas Primeiro Clique +5 e Fábrica Ligada +10), códigos IA2026 (+500 gemas, conquista Código Secreto +10) e ROBO (+1 robô, conquista Primeiro Robô +15), IA2026 repetido → "Código já resgatado."; compras: Esteira nível 1 (150), GPU Básica nível 1 (400), Servidor nível 1 (1000); tutorial concluído. Autosave em 60 s gravou no DataStore (`tokensPerSecondCache=2.62`; trava de sessão `owner=studio-...`); placares reais: `BoardTokens` "1. maybekn7 - 2/s" (`LeaderboardTokens_v1[10482391990]=2`), `BoardRebirths` "1. maybekn7 - 0 renasc." (`LeaderboardRebirths_v1[10482391990]=0`), `BoardFactories` "1. maybekn7 - 3/s". Ao parar o Play: save de saída com `data=474.1`, `tokens=321.0`, `gems=540`, `playtime=364.0`, `lastSeen=1797862809`, `_sessionLock` removido, máquinas mesa=1/esteira=1/gpuBasica=1/servidor=1/robo=1 e `codesRedeemed=IA2026,ROBO`.
- **Sessão 2 (primeiro Play ~70 s depois) — bug encontrado:** o perfil carregou zerado e não houve recompensa offline. Causa: em `DataService.loadPlayer` (linha 87), `merge(data, result)` preenchia `result` com os padrões e retornava a tabela, mas o retorno era descartado; `data` continuava sendo `defaults()`. O autosave dessa sessão sobrescreveu o perfil da Sessão 1 (o DataStore não tinha versões anteriores: `ListVersionsAsync` = 0). Durante a sessão houve atividade manual de jogo (não executada por mim): 161 cliques, 8 compras (mesa 5, esteira 1, gpuBasica 2, servidor 1; conquistas firstClick/click100/factoryOn/machine5; 35 gemas; tutorial concluído; `eventCoins=6`); estado salvo ao parar: `data=1259.1`, `tokens=161.9`, `playtime=161.7`, `tokensPerSecondCache=2.625`.
- **Correção (v42):** `merge(data, result)` → `data = merge(data, result)` no `DataService` (única ocorrência do problema; `save_place` versão 42).
- **Sessão 3 (após a correção):** perfil carregado corretamente: `data=1280.5`, `tokens=208.8`, `gems=35`, mesa=5, esteira=1, gpuBasica=2, servidor=1, robo=0, `clickPower=40`, `dataPerSec=1.20`, `tokensPerSec=2.62`, `tutorialDone=true`, tutorial oculto. Recompensa offline real: `elapsed=233 s` (3m 53s), cache 2.625 → `pendingOffline=305 tokens`; popup "Você ficou fora por 3m 53s / Ganhou +305 tokens de produção offline"; ao coletar, "Recompensa offline: +305 tokens", TOKENS 208.8 → 666 (com produção), popup oculto. Compra do Servidor nível 2 pelo remote `RequestBuy` (personagem no pad; `InputHoldBegin` no prompt não disparou nesta sessão): "Servidor nível 2", tokens/s 2.62 → 5.25; `BoardFactories` foi a 5/s em até 10 s. No ciclo de 60 s: `LeaderboardTokens_v1[10482391990]` 2 → 5, `LeaderboardRebirths_v1=0`; `BoardTokens` "1. maybekn7 - 5/s", `BoardRebirths` "1. maybekn7 - 0 renasc.". Ao parar: `data=338.4`, `tokens=1491.8`, `gems=35`, `tokensPerSecondCache=5.25`, `playtime=436.1`, `lastSeen=1797863555`, `_sessionLock` removido, servidor=2.
- **Sessão 4 (reaberta ~30 s depois):** perfil carregado: `data=356.3`, `tokens=1570.3`, `gems=35`, mesa=5, esteira=1, gpuBasica=2, servidor=2, `tokensPerSec=5.25`, `tutorialDone=true`; HUD: DADOS 356, TOKENS 1.57K, RATE 5/s, GEMAS 35, tutorial oculto. Sem popup offline (fora <60 s: `pendingOffline=0`), como esperado. Output: `[Boot]`, `[Analytics] entry`, `[Analytics] first_purchase | maquinas=9`, `[Analytics] first_server | servidores=2`, `[Client] HUD pronto` (as flags do Analytics repetem por sessão — já apontado na revisão da Fase 9).
- **Observação:** na Sessão 3 apareceu o aviso `Infinite yield possible on 'Workspace.Lobby:WaitForChild("SpawnPoint")'` (`ClientMain` linha 1223, neve do lobby) com StreamingEnabled; é aviso de espera >5 s, não erro, e o HUD carregou depois. Na Sessão 4 não apareceu.

### 3.8 Feedback de tester: 16 plots espelhados, detalhes visuais e modelos de IA em Robux (v45)
Mudanças feitas no Edit e o que foi conferido em Play (usuário de teste maybekn7):
- **8 plots atrás do spawn (capacidade para 16 jogadores):** `Plot_9..Plot_16` clonados do `PlotTemplate` e espelhados 180° em Y em z=-200, x=-392..392; `PlotIndex` 9..16; `OwnerId=0`, `OwnerName="Livre"`, `OwnerText="PLOT n - LIVRE"`; `OwnerSign` em z=-152 (voltado para o lobby), `Floor` em y=-1, parede de fundo em z=-247. Pontes e passarelas traseiras em `Lobby`: `BackLobbyBridge`, `BackBridgeNeonL/R` (z=-94), `BackPlotWalkway` (z=-134), `BackWalkwayNeonFront` (z=-116,4) e `BackWalkwayNeonBack` (z=-150,8). Conferido em Play: 16 plots carregados; captura `v43_plots_atras.jpg` mostra PLOT 9..16 - LIVRE com letreiros legíveis e neon.
- **Prédios "voando no void":** `Ground` ampliado para 1400×4×860 em (0,-4,10) (x -700..700, z -420..440), cobrindo todo o `Background`; 20 torres novas atrás/laterais (z≈-36..-366) com `TowerPodium` + 4 neon, 3 `TowerBand`, `TowerSpine`, `TowerTip`, `TowerCrown` + neon e `SurfaceGui` `TowerWindows` (grade 6×10 de Frames neon) nas 50 torres — Background com 641 BaseParts. Conferido nas capturas: torres apoiadas no chão até o horizonte, sem void.
- **Diretor:** recriado como Model R6 com Humanoid, 41 filhos, escala 1,35 (~7,1 studs de altura): cabeça, cabelo, olhos, sobrancelhas, nariz, boca, óculos neon, paletó com lapelas, botões, crachá e bolso, gravata, cinto, mãos/punhos, sapatos e `BillboardGui` "DIRETOR / Fundador da AI Factory"; base (48, 4.1, 12) virado para -X. Conferido em Play (captura `v43_diretor.jpg`).
- **Quadros:** `Lobby.Leaderboards.BoardTokens/BoardRebirths/BoardFactories` (24/31/31 filhos) com `BoardBack`/`BoardBackGlow`, moldura (`BoardFrameTop/Bottom/L/R`), filetes neon, `BoardCrown` + neon, `BoardLampL/R`, emblema (moeda para Tokens; engrenagem com 8 dentes + hub para Rebirths/Factories) com antena, postes `BoardPostL/R` com foot e neon; SurfaceGui com `LightInfluence=0` e Frames `AccentTop/AccentBottom/CornerTL/TR/BL/BR`. Conferido em Play (captura `v43_quadros.jpg`: os 3 placares com molduras, coroas e emblemas).
- **GPUs:** `MachineService` com `SHAPES.gpuBasica` 4,2×2,2×0,9 (×S) e `SHAPES.gpuAvancada` 5,0×2,8×0,9 (×S), HalfHeight 1,1×S e 1,4×S, e novo `buildGpuVisual`: aro, cubo "Accent", 7 pás por ventoinha (2 na básica, 3 na avançada), PCB, 5 aletas, conector PCIe + 6 pinos dourados, bracket e 2 portas (bezel/painel pulados para GPUs). Conferido em Play: `gpuBasica` com 43 peças (FanBlade=14, FanWell=2, FanRing=2, Accent=6, Pcb=1, Fin=5, PcieConnector=1, PciePin=6, Bracket=1, PortA/B, Base/Body/Neon) em (-421, 2.7, 196) e visual de placa de vídeo no close (captura `v43_gpu.jpg`). `gpuAvancada` não está comprada no perfil de teste: não foi vista em Play.
- **Robô operário:** `RobotService.buildRobot` com 35 peças (32 + 3 do chapéu de Natal): pernas, pés, joelhos neon, tronco, `ChestPlate`, `Core`, LEDs, cabeça, visor, olhos, boca, orelhas, ombros, braços, faixas, mãos, mochila com luz/ventilações e antena. Conferido em Play depois de resgatar o código ROBO: pasta `Plot_1.Robots` com 35 peças; visto de perto na tela da Loja e de cima na captura `v43_robo.jpg`.
- **Modelos de IA em Robux:** `MonetizationConfig.Passes` ganhou `modeloNeural` (+50%), `modeloQuantum` (+100%) e `modeloSingularidade` (+200%), todos `Model = true, ProductId = 0`; `EconomyService.computeRates` multiplica `tokensPerSec` por `1 + Bonus` de cada passe possuído; `DataService.defaults.passes` inclui as 3 chaves; `ClientMain.renderShop` separa "MODELOS DE IA (ROBUX)" (passes `Model`), "PASSES" e "PACOTES DE GEMAS", com botão "Indisponível" quando `ProductId = 0`, e a Loja está sempre visível. Conferido em Play (clique real no botão LOJA): painel com 23 rótulos — os 3 modelos Robux, os 3 passes e os 3 pacotes de gemas, todos "Indisponível", e a nota "Itens indisponíveis aguardam os IDs configurados pelo dono."; sem erro de script no Output.
- **Contagens no Edit (v45):** Workspace 6.334 BaseParts — Plots 5.280 (16 × 330), Lobby 411, Background 641; 16/16 plots com `PlotDetails.HiDetail` (44 peças por plot: IhsBase/IhsPlate, 10 pinos dourados de CPU, 4 cantos neon, 4 sensores, 2 DataPipe + glow, 2 postes com lâmpada em (±43,-41), 6 conduítes + glow em x=±46,4 e 2 faixas de entrada); `PlotTemplate` com 330.
- **Outros testes da sessão:** recompensa offline real de +1.22K tokens (7m 34s fora) e código ROBO (+1 robô; conquistas Primeiro Robô +15 gemas e Código Secreto +10) funcionaram; `GEMAS` 70, `RATE` 11/s, `Plot_1` de maybekn7. Console final: só avisos do MCP ao mudar o tipo da câmera para as capturas; nenhum erro do jogo.

### 3.9 Visuais da Loja (GPUs) e mais detalhes no mapa (v46)
- **Loja (`ClientMain`):** novo banner "AI FACTORY TECH STORE" com gradiente e a vitrine "GPUs — QUANTO MAIS TECNOLÓGICA, MAIS RÁPIDA" em grade 2×2 de cards com imagens 3D em `ViewportFrame` (modelos montados no cliente por `buildShowcaseGpu`, com câmera própria e balanço suave via `PivotTo` no Heartbeat): GPU Básica (laranja, 2 ventoinhas, PCB), GPU Avançada (vermelha, 3 ventoinhas, aletas/backplate), GPU Neural (escura, 3 ventoinhas RGB ciano/roxo/rosa, heatpipes de cobre, LEDs) e GPU Singularidade (preta/dourada, 2 ventoinhas grandes e núcleo quântico central com anéis). Os cards mostram o status real: "No seu plot: Nível N" (Básica/Avançada), "Disponível no seu plot" ou "Requer Modelo Cientista"; Neural e Singularidade são "Conceito de laboratório"/"Conceito lendário". As seções MODELOS DE IA (ROBUX), PASSES e PACOTES DE GEMAS foram mantidas.
- **Lobby (`Lobby.LobbyDetail.MapDetail`, 154 BaseParts):** holograma do núcleo de IA sobre o spawn (0,34,-12): chip 10×10 com 24 pinos dourados, placa neon ciano, die dourado, 2 anéis de 16 barras neon (ciano/rosa, com atributo Pulse), feixe de luz e 4 orbes; outdoors com SurfaceGui "DADOS → TOKENS" (-92,12,24) e "MODELOS DE IA" (92,12,24); placas "PLOTS 1-8" (40,5.5,84) e "PLOTS 9-16" (-40,5.5,-84); 6 drones flutuantes com rotores neon; 4 árvores de dados high-tech em (±62, ±60).
- **Torres (`Background.BackgroundDetail`, 105 BaseParts):** 20 letreiros de neon no topo das torres (AI CORE, DATA HUB, QUANTUM, GPU LAB, NEURAL NET, TOKEN BANK, ROBOTICS, CLOUD 9, DEEP MIND, HOLO STUDIO, SERVER FARM, SINGULARITY, GPU FOUNDRY, AI FACTORY, DATA VAULT, NEURAL LINK, TECH PARK, AI TOWER, CORE LAB, HYPERION) com SurfaceGui; 7 pontes suspensas entre torres (4 atrás, 3 na frente) com faixas neon e luzes; 50 beacons neon pulsantes no topo das antenas.
- **Chão (`Workspace.GroundDetail`, 46 BaseParts):** 14 linhas de neon nos corredores entre plots (frente e fundos, x = -336..336) com nós dourados; 6 trilhas radiais ao redor do lobby (0°, 45°, 135°, 180°, 225°, 315°) com nós.
- **Testes em Play (v46):** Output só com `[Boot]`, `[Analytics] entry`, `[Analytics] first_purchase | maquinas=19`, `[Analytics] first_server | servidores=2`, `[Client] HUD pronto` (sem erros de script); HUD, LoadingDone e HudReady ok; MapDetail/BackgroundDetail/GroundDetail presentes no cliente; 792 partes com Pulse (682 + 110 novas); recompensa offline real +7.96K tokens (25m 17s). Loja aberta por clique real no botão LOJA: banner + 4 cards de GPU renderizados (captura `v46_loja_gpus.jpg`). Capturas do mapa: `v46_lobby_geral.jpg` (vista aérea), `v46_lobby_chip.jpg` (anéis/chip e plots de fundos), `v46_torres.jpg` (letreiros, pontes e beacons) e `v46_corredor.jpg` (linha de neon no corredor central).
- **Edit (v46):** Workspace 6.639 BaseParts — Plots 5.280; Lobby 565 (411 + 154); Background 746 (641 + 105); GroundDetail 46; `ClientMain` com 1.692 linhas.

## 4. Capturas de tela

- Lobby: `C:\Users\User\RobloxStudio\capturas\lobby.png` — HUD, menu lateral, tutorial 1/4, botão COLETAR, placares, logo e evento de Natal.
- Plot: `C:\Users\User\RobloxStudio\capturas\plot.png` — Plot_1 com holograma "Modelo: Chatbot" pulsando, Mesa de Coleta Nível 1, neon e placas.
- Celular (iPhone 13, Device Simulator, paisagem): `C:\Users\User\RobloxStudio\capturas\mobile_iphone13.png` (lobby atualizado após o mapa 2×).
- Celular (iPhone 13, Device Simulator, retrato): `C:\Users\User\RobloxStudio\capturas\mobile_iphone13_retrato.png` (lobby) e `C:\Users\User\RobloxStudio\capturas\mobile_plot_retrato.png` (Plot_1).
- Tela de carregamento com barra e dica: `C:\Users\User\RobloxStudio\capturas\loading.png` (desktop) e `C:\Users\User\RobloxStudio\capturas\loading_mobile_retrato.png` (iPhone 13 retrato).
- v45 (feedback de tester): `capturas\v43_quadros.jpg` (3 quadros do lobby), `capturas\v43_diretor.jpg` (Diretor R6), `capturas\v43_plots_atras.jpg` (8 plots espelhados e torres ao fundo), `capturas\v43_gpu.jpg` (close da GPU Básica) e `capturas\v43_robo.jpg` (robô operário visto de cima).
- v46 (loja e mapa): `capturas\v46_loja_gpus.jpg` (vitrine de GPUs na Loja), `capturas\v46_lobby_geral.jpg`, `capturas\v46_lobby_chip.jpg`, `capturas\v46_torres.jpg` e `capturas\v46_corredor.jpg`.

## 5. Pendências que dependem do dono

1. API Services já está ligado no Studio e a persistência/rankings reais foram testados (ver 3.7). Falta publicar o lugar para os jogadores usarem o mesmo DataStore (`PlayerData_v1`, `Receipts_v1`, `LeaderboardTokens_v1`, `LeaderboardRebirths_v1`); o perfil real de teste (maybekn7) já tem progresso no DataStore (mesa 5, esteira 1, gpuBasica 2, servidor 2, 35 gemas) e aparece nos rankings com 5 tokens/s e 0 renascimentos.
2. Configurar os IDs reais de GamePasses e Developer Products em `MonetizationConfig` (hoje todos com `ProductId = 0`; a Loja está sempre visível e os itens sem ID aparecem como "Indisponível"; os 3 Modelos de IA em Robux são passes `Model = true` com bônus de +50%, +100% e +200%; o `ProcessReceipt` já está pronto e idempotente).
3. Publicar o lugar manualmente (`save_place` nunca publica). Nada foi publicado e nenhum Robux foi gasto.
4. Revisar decisões de conteúdo: `EventConfig.ActiveEvent = "natal"` está ligado por padrão (mudar para `"none"` para desligar); conferir no jogo os sons e a luminosidade/contraste do lobby e do plot em monitor real.
5. Opcional: ampliar `Strings` para textos que ainda estão fixos no ClientMain/serviços; revisar o layout do topo no celular em retrato se quiser chips maiores.

# AI Factory Tycoon — Próximos passos (handoff pós-v62)

Estado: **versão salva 155** (TeamCreate, Saved), **não publicado** (TeamCreate, Saved), **não publicado**, nenhum Robux gasto. Testes da v62 em Play com Output limpo (ver `fase9-ledger.md`, seção "Pistas, robôs em circuito, visuais de nível e VIP/Robux", e `RELATORIO_FINAL.md`, seção 6).
Documentos: `RELATORIO_FINAL.md`, `fase9-ledger.md`, `PROMPT_AI_Factory_Tycoon.md`, `agente1-mecanicas-fabrica-ia.md`, `agente2-visual-dentro-do-pc.md`, `capturas/`.

## Ajuste v63b (versão 74)
- `MENU_STYLE` em `ClientMain` define glifo e cor de cada item do rail (`menuVisuals[id].color`); `refreshMenuActive` usa essa cor. Para mudar um ícone ou cor, edite só `MENU_STYLE`.
- Antes de capturar a tela de carregamento de novo: `StarterGui.LoadingScreen:SetAttribute("HoldSeconds", 9)` e depois remova o atributo (o `LoadingController` lê `HoldSeconds` e soma ao tempo mínimo de 2,2 s).
- Capturas da versão: `capturas/v63_c_tela_carregamento.jpg`, `capturas/v63_d_rail_icones.jpg`, `capturas/v63_a_hud_nova.jpg`.

## O que mudou na v63 (preservar)
- **HUD nova em `StarterPlayerScripts.ClientMain`:** `TopBar` (marca + `Chips` com `UIListLayout` em `LayoutOrder` + `StatusPill`), `MenuBar` (painel com `Grid` e `UIGridLayout` 52 × 54, 11 botões `Btn_<id>` com `Icon`/`Caption`), `menuVisuals` + `refreshMenuActive` para o item ativo. Não volte para a coluna de botões de texto.
- **Escala por distância:** `hudFar` interpolado por `distanceFactor()` (70·S → 260·S studs do `plot:GetPivot()`); `topBarScale`, `menuScale` e `collectScale` usam esse fator. O layout responsivo (`refreshHudLayout`) fixa as posições de `factoryBar`, `toast`, `eventInfo`, `offlineGui`, `rebirthTip` — se mudar a altura do topo, ajuste esses números.
- **Portal de códigos:** `ProximityPromptService.PromptTriggered` abre `codes` quando o prompt é `Lobby.CodePortal.CodeButton`. O `renderCodes` usa cartões e um `TextBox` chamado `CodeBox`.
- **Tela inicial:** `StarterGui.LoadingScreen.LoadingController` (layout terminal) e o `SurfaceGui` de `Workspace.Lobby.LogoBoard` com `PixelsPerStud = 48` (sem `CanvasSize` fixo).
- **Décor:** `PlotDetails.Decor` em cada plot e no `PlotTemplate` (52 peças, atributos `DecoOff`/`DecoRot`, posicionadas pelo pivô do plot).
- **Robôs:** `RobotService` com `JOINTS`, `walkPhase`, `mode = walk|work`, `Sparks` na ponta da ferramenta, animação a 30 Hz e `plotHasViewer` (230·S studs).
- **Passes novos:** `sprint` (WalkSpeed 22) e `saltoTurbo` (JumpPower 80) em `MonetizationConfig`, aplicados por `applyMovement` no cliente; `ProductId = 0` até o dono criar os game passes.
- **Versão salva:** 72.

## O que mudou na v62 (preservar)
- **Pistas:** `PlotDetails.RobotTrack` (16 segmentos + 4 setas) nos 16 plots e no `PlotTemplate`; `Lobby.LobbyDetail.GuideArrows` (18 setas nas pontes/passarelas).
- **Robôs (`RobotService`, 248 linhas):** circuito fechado Catmull-Rom de 96 pontos em volta do núcleo (`TRACK_LOCAL`, 184,8 studs, `plot:GetPivot():PointToWorldSpace`), 9–12 studs/s, balanço leve; `want = clamp(robo + vip, 0, max) + extraRobots`.
- **Visuais de nível (`MachineService.applyLevelLook`):** `LevelFx` com 10 pips, cor por tier (5/10/15/20), Aura em 5, aletas em 10, antena em 15, Halo em 20; `ModelService` com `ModelAura` (Pulse, cresce 5% por nível do modelo).
- **VIP/Robux:** `MonetizationConfig` (passes `vip`, `x2Tokens`, `autoCollect`, `x2Data` + 3 modelos; produtos `gems100/500/1200`, `pacoteInicio`, `boost1h`; todos `ProductId = 0`), `EconomyService` (x2Data ×2, vip ×1,25 em clique e dados/s, +1 robô, `extraRobots`), `DataService` (defaults `x2Data`, `extraRobots`), `ShopService` (pagamento genérico com reversão), `ClientMain.renderShop` (seção VIP, PASSES, PACOTES E BOOSTS).
- **Não mexer:** nomes/posições de `Plots/Plot_1..16`, `Lobby`, `Ground` (1400×4×860 em (0,−4,10)), `PlotTemplate`; atributos `Pulse` antigos; `Background` (as torres podem ser re-tematizadas). Regras do projeto: pt-BR, sem plugins, não publicar, não gastar Robux, `save_place` ao fim de cada etapa, testar em Play com Output limpo.

## Ajuste v65 (versão 82)
- **Miniatura nos modelos:** `renderPassRow` cria `ModelImage` (56×56, `UICorner` 10, `ScaleType = Crop`) para linhas com `pass.Model`. Ids na tabela `MODEL_IMAGES` do `ClientMain`. Sem id, aparece o marcador N/Q/S.
- **Atalhos:** E coleta, L loja, F fábrica, C config, Esc fecha. Ficam no fim do `ClientMain` (`UserInputService.InputBegan`). O gamepad continua no `ContextActionService`.
- **Retorno da compra:** a aba Fábrica mostra `• paga em …` em cada máquina e `★ MELHOR COMPRA` na de menor retorno entre as liberadas. A conta vem de `estimateRates`, uma cópia cliente do `EconomyService.computeRates`; se a fórmula do servidor mudar, atualize as duas.
- **Captura:** `capturas/v65_loja_modelos.jpg`.

## Próximos passos, do mais útil ao menos útil

1. **Publicar o lugar e configurar os IDs reais em `MonetizationConfig`.** Por quê: hoje o jogo existe só no Studio e todos os itens estão com `ProductId = 0` ("Indisponível"); sem IDs não há receita nem VIP/Robux funcionando para os jogadores. Criar os Game Passes (vip, x2Tokens, autoCollect, x2Data, modeloNeural, modeloQuantum, modeloSingularidade) e os Developer Products (gems100/500/1200, pacoteInicio, boost1h) no painel do Roblox, colar os IDs e publicar o lugar (o DataStore é o mesmo `PlayerData_v1`/`Receipts_v1`).
2. **Onboarding e curva inicial (primeiros 10 minutos).** Por quê: retenção D1 é o que decide um tycoon; revisar tutorial, custo do 1º robô/1ª GPU e o momento da 1ª compra, usando o `[Analytics]` que já existe em Studio (first_purchase, first_server, first_rebirth). Meta: o jogador chegar a 1 robô e 1 GPU e entender a Loja sem ajuda.
3. **Conteúdo de médio/longo prazo.** Por quê: o perfil de teste já está com mesa 25 e esteira 18; falta progressão depois do nível 25: mais marcos de fábrica, nós de pesquisa além dos 9, prestígio/renascimento com recompensas visíveis e metas (conquistas encadeadas). Sem isso o jogador esgota o conteúdo em poucos dias.
4. **Eventos e live ops.** Por quê: traz o jogador de volta. O evento de Natal já existe (`EventConfig.ActiveEvent = "natal"`); criar calendário de eventos curtos, códigos rotativos e missões semanais (reaproveitar `QuestConfig`/`Codes`).
5. **Desempenho no celular (Device Simulator) e custo dos robôs.** Por quê: a medição ficou em 45–51 FPS no desktop (pendência 6) e os robôs agora são movidos por `CFrame` no Heartbeat do servidor (35 peças × até 12 robôs × 16 plots). Medir no iPhone 13, revisar o loop do `ClientMain`, limitar atualização de robôs por distância e considerar mover os robôs no cliente com um tick do servidor.
6. **Rede e escala dos robôs.** Por quê: com 16 jogadores e 12 robôs cada, replicar ~35 peças por robô a 60 Hz pesa; agrupar as partes do robô num `Model` com `PivotTo` (ou `BulkMoveTo`) por robô e/ou atualizar a 20–30 Hz já reduz o custo.
7. **Som dinâmico.** Por quê: som aumenta muito a sensação de qualidade; música por área (lobby/plot), ambiente de ventoinhas do gabinete, cliques e compras com variação, tudo em grupos já existentes (`SoundService`), respeitando `settings.sfx/music`.
8. **Social.** Por quê: ranking já existe; ranking de amigos/filtros, visitar o plot de outro jogador (sem editar) e presentes simples aumentam a retenção social.
9. **Polimento de UI/HUD.** Por quê: revisar o retrato no celular, os textos fixos que ainda estão no `ClientMain` (mover para `Strings`) e ícones dos novos passes; conferir contraste da Loja com a seção VIP.
10. **Qualidade e manutenção.** Por quê: testes sintéticos como os da v62 (perfil falso + `receiptStoreOverride`) podem virar um módulo de auto-teste; dividir o `Boot`/serviços grandes e manter este handoff atualizado a cada versão.

## Observações da v62
- As pistas e os visuais de nível foram conferidos pelos dados no Play, mas **sem captura visual** (a câmera Scriptable é revertida pelo jogo e o `VirtualInputManager` é bloqueado); vale uma captura real com o personagem no plot.
- `extraRobots` é campo novo do perfil (default 0); perfis antigos continuam válidos (merge).
- `ShopService.processReceipt` foi testado com perfil sintético e `fakeStore`; o DataStore real não foi tocado.

## Ajuste v64 (versão 78)
- **Medir FPS só com a janela do Studio em primeiro plano.** Em segundo plano o Studio desenha a 4–15 FPS e o número não vale.
- **Números da v64:** lobby 48,9 FPS; Plot_1 55,3 FPS com décor e 56,2 sem décor; com 12 robôs sintéticos 32,6 e 33,3 sem eles. A correção aplicada foi 20 Hz + 120 studs no `RobotService`.
- **Pista única:** a pista pintada vem do mesmo `TRACK_LOCAL` do `RobotService`. Se mudar o circuito, rode de novo o script de pista (está descrito no `fase9-ledger.md`, seção v64).
- **Aba VIP fora da loja:** `MENU_STYLE.vip`, `panelDefs.vip`, `renderVip`. A Loja não mostra mais a seção VIP.
- **Aba RANKING removida.** O `LeaderboardService` e os placares do lobby continuam.
- **Quadro verde:** era o `SelectionImageObject` (moldura quadrada lime). Não mexa na cor/tamanho dele sem testar teclado e controle.
- **Rótulos por distância:** o loop lê `BillboardGui` com nome `Label` ou `NameTag`. Se criar um rótulo com outro nome, ele não encolhe.
- **Imagens dos modelos:** `capturas/modelos/modelo_neural.jpg`, `modelo_quantum.jpg` e `modelo_singularidade.jpg` já estão no repositório. O cartão já tem imagem: suba cada JPG no Creator Hub (Asset Manager), copie o número do `rbxassetid://` e cole na tabela `MODEL_IMAGES` do `ClientMain` (procure por `MODEL_IMAGES`, logo acima de `renderPassRow`). Só o número, sem prefixo.
- **Robôs e pista conferidos em Play** com 3 robôs de perfil sintético (modos `work`/`wave`/`walk`, sobre a pista nova). Captura em `capturas/v64_robos_plot.jpg`. Parar o Play descarta os robôs de teste; nada foi gravado no DataStore.
- **Nada voando:** varredura da v64 não achou peça solta nem objeto de teste esquecido.

## Observações da v84 (versão 155)

- **Correções de código dos robôs (cleanup v83):**
  - `MachineConfig.robotCount` agora trava o total em 7 (cap explícito com `math.min`).
  - Emote "cheer" mapeado para "wave" (evita robô travado em carry).
  - Removido código morto do modo "emote" em `RobotService` (ramos em `updateEntry` e lift/sway) e em `RobotModel` (`scanning = mode == "scan" or mode == "emote"`).
  - `entry.emote` é limpo nas transições (wave→idle, scan→walk, não-emote) para evitar poses stale.
- **Detalhes visuais dos robôs:** painéis laterais neon no torso (SidePanelL/R) adicionados em `RobotModel.build`; antena já existente (não-Natal).
- **Poses distintas por emote:** `RobotModel.jointAngles` agora lê `entry.emote` e aplica poses próprias para dance, cheer, sixseven, salute e point (além da pose base de wave/scan).
- **Versão do modelo:** `RobotModel.Version` bumpada para "v81" (força rebuild com painéis).
- **Playtest:** ~27s sem erros no console; save versão 155.
- **Pendências restantes:** paleta para daltônicos; animação de robôs em reduced motion; validação não-VIP da compra do andar/máquinas.

## Observações da v85 (versão 160)

- **Revisão/simplificação (fresh eyes):**
  - `RobotService.syncRobots` passou a usar `MachineConfig.robotCount` e `MachineConfig.upperRobotCount` como fonte única (removido cap/raw/vip duplicado e o slot de pesquisa que nunca somava por causa do teto de 7).
  - Emotes usam modo dedicado "emote" com poses próprias (sem mapeamento para wave/scan/carry).
  - DataStore, sombras mobile e colisão do mezanino revisados: sem mudanças estruturais (já enxutos).
- **Playtest:** ~20s sem erros; save versão 160.

## Atualização 2026-12-23 (versão salva 192)
- Diálogo do diretor renomeado para Professor Orion (mentor entusiasmado/exigente), 5 falas, botões Próximo/Pular, guard `directorOpen`; VIP pula (introDone=true).
- Push Bomb virou projétil (esfera, detona em impacto ou fusível 2,5s, raio 18 força 60, respeita escudo) com VFX via `ItemEffect`.
- Offline reward virou modal centralizado com backdrop escuro; dispensável por claim ou toque fora.
- 5 itens PvP/utility (pushBomb, freezePulse, pushShield, speedSurge, dataMagnet) com VFX client-side; timers em atributos do Humanoid; data magnet = 2x dados no clique.
- Mezanino: placa "MEZANINO" elevada para Y+12,0; 4 máquinas ReqFloor/NoPad; limite de 7 robôs operários.
- Acessibilidade: setting `reducedMotion` (default false) em DataService, toggle em Configurações, aplicado no toast e EnvironmentMain.
- DataStore: retry 3x com backoff, validação antes de salvar, session lock preservado.
- Emotes: 35% das conclusões disparam emote (wave, dance, salute, cheer, point, sixseven) em modo dedicado "emote".
- `syncRobots` usa `MachineConfig.robotCount` + `upperRobotCount` como fonte única; teto 7.
- `VipAbsoluto.isActive` só ativa para o dono em Studio, não grava no DataStore.
- `RobotModel.Version="v83"`, `Scale=0.86`; robôs do andar em `FLOOR_VISUAL_SCALE=0.72`.
- Perfil real intacto: tokens 310135.9256, gems 223, modelLevel 1, factoryXp 38480.02, factoryFloor=0.
- Testes: buyFloor retorna true em perfil não-VIP com prereqs; 4 máquinas compráveis; sem erros de script.

## Atualizacao 2026-12-24 (versao salva 198): z-fighting, animacoes e eletrons

- **Causas do serrilhado azul/amarelo (imagem do utilizador):**
  - `servidor`: os 4 `Vent` (metal) ficavam no mesmo x do `Accent` (neon) com faces a 0,005*S -> z-fighting; agora o `Vent` tem D*0,4 de comprimento e comeca em z = 0,06*S (atras do Accent).
  - `DeckGlow` de todas as maquinas estava a top+0,15*S (0,005*S acima do topo do `Deck`) -> agora top+0,22*S (0,21 DataLake, 0,23 Reactor de Fusao; 0,15 no `robo`, que tem tampa propria); folga medida 0,04-0,15 studs.
  - `reatorVertical`: `CapGlow` estava no plano exato da face do `CapTower` (d=0) -> recuado para D*0,22-0,26*S.
  - `PadNeon` passou para baixo da `Base` (bot-0,075*S); pipes verticais, aletas atras do `Accent`, `DetailPipe` e `DetailVent` sem invadir o corpo.
  - `buildAntenaOrbital`/`buildReatorVertical`/`buildOficinaRobos`/`buildDocaRobos`: camadas do prato, elos, garras e aneis com folga (sem pecas coplanares).
- **Bug de escala do mezanino:** `createFactoryMachine` faz `ScaleTo(0,72)` antes de `MachineVisuals.apply`; `apply` e `applyLevelLook` passaram a receber `visualScale` (0,72 nas 4 do andar).
- **Animacoes (`MachineFx` v88):** novos atributos `Spin2Speed/Axis`, `SwingAmp/Speed/Axis/Phase`, `GlowPulseAmp/Speed/Phase` (pulsa transparencia das pecas Neon); `axisCFrame` passa a tratar X e Z.
- **Eletrons:** `addElectrons` (ParticleEmitter com `VelocityInheritance`, direcao, aceleracao, spread) no mastro/prato/telemetria/orbita da antena, plasma/bobinas/exaustao/torres do reator, arco/garra/orbe da doca, bracos de solda/cabeca/nucleo/holo da oficina e `DetailBeacon` de todas as maquinas.
- **Versao:** `MachineVisuals.Version = "v90"` (reconstroi tudo). Testes em Play (VIP ABSOLUTO): 25 maquinas v90, 0 erros no Output, gaps 0,04-0,15, `ParticleEmitter` por maquina (oficina 8, reator 11, doca 5, antena 7). Save versao 198.

## Atualizacao 2026-12-24 (versao salva 200): casco tecnologico das fabricas

- **Novo modulo `FactoryShellBuilder`** (`ServerScriptService.Services`, `Version="v2"`): constroi o Model `FactoryShell` no plot quando e reclamado (`PlotService.OnPlotReady`) e remove em `OnPlotReleased`; ligado no `Boot` (`pcall` + `warn`). 867 partes por plot, todas `CanCollide=false`, `CanQuery=false`, `CastShadow=false`, `Anchored=true`.
- **Paredes externas altas:** 45 paineis de 8 studs (y 7,5-28,6) 0,3 studs por fora das paredes antigas (sem faces coplanares), com janelas glass + molduras, grelhas, LEDs e faixas neon/gold nas faces interior e exterior. A fachada deixa livre o letreiro do dono (x -24..24, y 10..22), fecha acima dele (y 22,3-28,6) e nas laterais (|x| >= 28); lintel/portal sobre a entrada (x -11,4..11,4, y 8,2-9,9).
- **Pilares:** 15 (4 cantos, 6 nas laterais em z = -24/0/24, 3 atras em x = -24/0/24, 2 na frente em x = ±36); base + neon, fuste 1,3x1,3 com 4 tiras neon, 2 bandas gold, capitel (y 0-28,4).
- **Vigas/trelica:** cintas de topo no perimetro (y 28,15) com neon; 5 travessas em X e 4 em Z (y 28,05-28,55); 33 barras diagonais em ziguezague (laterais + traseira, y 25,4-28,0).
- **Telhado:** 64 paineis 12x12 em y 29,1-29,3 (8 claraboias glass em z = ±30, x -18..18), 5 faixas neon, 4 exaustores (topo 32,5), 2 unidades de climatizacao (z = ±42), 2 antenas parabolicas (x = ±30, z = 30, topo 34,4) e cupula de radar central (y 31,6). Fica 1,5 studs acima do ponto mais alto do cenario (Beacon do Processor, 27,6).
- **Tubulacoes:** por lado, tubo de cobre Ø0,9 a y 17,6 + tubo de aco Ø0,5 a y 16,6 (z -44..44), 11 clamps com LED, 3 valvulas com anel gold, cotovelos e descidas ate ao chao (z = ±43,8); tubo traseiro Ø0,9 a y 18,2 acima do gantry; 2 dutos das salas ate ao telhado (x = ±28, z = 36).
- **Escadas extras:** 2 escadas de servico laterais com gaiola (x = ∓48,95; z = -12 a esquerda, +12 a direita; y 0,4-28,8, patamar no topo) e 2 escadas de gato na parede traseira (x = ±12, z = 48,9). Decorativas; a escada central do mezanino continua a unica acessivel.
- **Letreiro:** placa "AI FACTORY" (SurfaceGui, gold) na fachada a y 24,2.
- **Testes:** `loadstring` OK; Play (VIP ABSOLUTO, Plot_4): `FactoryShell` v2 com 867 partes, bounds x[-105,4..-6,5] y[0,5..34,4] z[151..249] (local ±49,45), console sem erros; folga janela/painel 0,09. Video: fachada com letreiro e "AI FACTORY", pilares/neon, telhado, interior com tubos e escada de servico. Save **200** (TeamCreate).
- **Proximo (opcional):** escadas laterais acessiveis ao mezanino (exigem abrir os rails em `FactoryFloorBuilder` e criar rampa invisivel).

## Atualizacao 2026-12-24 (versao salva 202): buffs de itens sobrevivem a respawn e rejoin

- **`InventoryService` (v92):** nova `InventoryService.applyBuffs(player)` que, com `data.pushShieldUntil`, `data.speedSurgeUntil` e `data.dataMagnetUntil` ainda no futuro, repoe no `Humanoid` os atributos `PushShieldUntil`, `SpeedSurgeUntil`, `DataMagnetUntil` (limpos por `task.delay` quando o timer expira) e o `Surto de Velocidade` (`SpeedSurgeOrig` = WalkSpeed base; `WalkSpeed = base + 16`). Ligado em `player.CharacterAdded` (spawn/respawn, via `hookBuffs`), em `DataService.OnReady` (rejoin) e no `use` dos itens (substituiu o +16 manual).
- **`ClientMain` (v92):** `applyMovement` soma `MOVE.surgeBonus` (16) quando `state.speedSurgeUntil > os.time()` (o timer vem no snapshot do `StateChanged`) e agenda `applyMovement` para quando o surto expirar; `MOVE.surgeScheduled` evita callbacks repetidos e o limite de 200 registos locais do Luau.
- **Escudo e ima:** a protecao contra empurrao/congelamento e o clique 2x ja sao validados pelos timers no perfil (gravados no DataStore); `applyBuffs` repoe apenas o estado no personagem.
- **Testes:** `loadstring` OK. Play (VIP ABSOLUTO, 99 itens): usar `pushShield`+`speedSurge`+`dataMagnet` -> WalkSpeed 32, atributos preenchidos, `SpeedSurgeOrig` 16; matar e respawnar (5,4 s) -> novo Humanoid com WalkSpeed 32 e os 3 atributos; apos o surto expirar -> WalkSpeed 16, `Surge`/`Orig` nil; apos o ima expirar -> `Magnet` nil; Output sem erros. Rejoin real nao testado (mesmo caminho: `CharacterAdded` + `DataService.OnReady` + `state.speedSurgeUntil`). Save **202** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 203): cooldown e rate limit para bomba e pulso de congelamento

- **`ItemConfig`:** `pushBomb.Cooldown = 8` e `freezePulse.Cooldown = 10` (segundos).
- **`InventoryService` (v93):** cooldown por item no servidor (`itemCooldown[player][id] = os.time() + def.Cooldown`), verificado no inicio de `use` antes de consumir o item; pedido bloqueado devolve `ActionResult` false com "aguarde Xs para usar outra vez." e nao gasta o item. Limpeza em `Players.PlayerRemoving`.
- **Rate limit estrito:** `griefLimiter = RateLimiter.new(1)` (1 pedido/s por jogador) para itens com `Cooldown` (bomba e pulso); os restantes continuam no `useLimiter` (3/s). Pedidos em rajada sao descartados em silencio.
- **Testes:** `loadstring` OK. Play (VIP ABSOLUTO): pushBomb -> true, +1,3 s -> false "aguarde 6s"; freezePulse -> true, +1,3 s -> false "aguarde 9s"; pushBomb apos 8,5 s -> true; freezePulse apos 11 s -> true; dataPack 2x -> true/true (sem cooldown); rajada de 8 pedidos a 0,8 s do uso -> 0 respostas (limiter); Output sem erros. Save **203**.

## Atualizacao 2026-12-24 (versao salva 206): corrida e salto voltam a funcionar (return na neve de Natal)

- **Causa do bug:** no `ClientMain`, o bloco da neve do lobby (`if EventConfig.isNatal()` — ativo desde `ActiveEvent = "natal"`) fazia `local spawnPoint = lobby:FindFirstChild("SpawnPoint"); if not spawnPoint then return end` ao nivel de topo do script. O `Lobby` pode replicar antes dos filhos, por isso o `FindFirstChild` devolvia nil no arranque (em Play: `spawn=false natal=true`) e o `return` terminava o `ClientMain` inteiro antes de `applyMovement`, `HudReady`, `AmbientFx`, atalhos e bindings. Sem `applyMovement`, os passes `sprint`/`saltoTurbo` nunca eram aplicados (WalkSpeed 16, JumpPower 50, UseJumpPower false). Nao havia erro no Output porque um `return` nao gera erro.
- **Correcao (v94, `ClientMain`):** `local spawnPoint = lobby:WaitForChild("SpawnPoint", 5)` e o bloco da neve passou para dentro de `if spawnPoint then ... end` (o script nunca aborta; sem SpawnPoint apenas nao cria a neve). Todos os prints `[Dbg]` temporarios removidos.
- **Testes (Play, VIP ABSOLUTO):** `[Client] HUD pronto` no Output; `HudReady=true`, `LobbySnow=true` (60 flocos), `AmbientFx=true`, `CollectGamepad`/`ClosePanelGamepad` ligados; WalkSpeed 22, JumpPower 80, UseJumpPower true; usar `speedSurge` -> WalkSpeed 38 (+16) e apos 30 s -> 22, `SpeedSurgeUntil` nil; respawn (Health=0) -> novo Humanoid 22/80/UseJumpPower true; Output sem erros nem `[Dbg]`. Save **206** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 207): popup de recompensa offline (handler do botao Coletar)

- **Playtest do popup offline (v95):** com `pendingOffline = { tokens = 5000, data = 2500, seconds = 900 }` (injetado por um Script de teste so em Play, com `VipAbsoluto.Enabled = false` e `DataService.MemoryOnly = true` para nao gravar), o popup apareceu com "Voce ficou fora por 15m 0s / Ganhou +5.00K tokens e +2.50K dados de producao offline". O clique em "Coletar" chamava `RequestClaimOffline` (claim OK: tokens 1000 -> 6000, data 1000 -> 3500, pendingOffline 0) mas dava erro no cliente: `ClientMain:3377: attempt to index nil with 'dismissed'` — o handler do botao usava `offlinePopup` e `offlineBackdrop`, declarados 20 linhas abaixo (locals so existem depois da declaracao).
- **Correcao (v95, `ClientMain`):** o bloco do `offlineBackdrop` e o `local offlinePopup = { dismissed = false, key = "" }` passaram para antes do `offBtn.Activated:Connect(...)`; o handler do backdrop passou a usar `offlinePopup.dismissed = true` (antes escrevia o global morto `offlineDismissed`).
- **Testes (Play, apos a correcao):** popup visivel com pending 5000/2500/900; clique real no botao Coletar -> popup.Visible=false, backdrop.Visible=false; tokens 6000, data 3500, tokensTotal 6000, stats tokens/dados 6000/3500, pendingOffline 0/0/0; Output limpo. Perfil real nao gravado. Save **207** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 210): revisao do popup offline (mais simples)

- **`ClientMain`, popup offline simplificado (v96):**
  - `offlinePopup` passou a `{ dismissed = false }` com o metodo `offlinePopup.dismiss()` (marca dismissed e esconde `offlineGui`/`offlineBackdrop`); os dois handlers (botao Coletar e toque fora) chamam-no em vez de repetirem as 3 linhas.
  - Removida a chave `key` (tokens:data) e o reset de `dismissed` em `refreshHudLayout`: o `pendingOffline` so e definido no carregamento do perfil, por isso a chave nunca mudava.
  - Handler do botao sem a verificacao duplicada de `pendingOffline` (o botao so esta clicavel com o popup visivel e o servidor valida o claim).
  - `AnchorPoint`/`Position` definidos uma vez na criacao (antes eram repetidos em 3 sitios); `offlineGui.Size` do `refreshHudLayout` numa linha (`math.min(340, w - 20)`) em vez de um valor por ramo.
  - `offText.Text` preenchido sempre que ha `pendingOffline` (`if po then`).
  - Nota: um `local function` novo estourava o limite de 200 registos locais do Luau (o chunk esta no limite); a funcao vive na tabela `offlinePopup`, sem novo local.
- **Testes (Play, VIP ABSOLUTO, harness temporario so em Play):** `loadstring` OK; popup visivel com pending 5000/2500/900; clique real em Coletar -> tokens 1000 -> 6000, data 1000 -> 3500, pending 0/0/0, popup/backdrop escondidos; Output sem erros. Save **210** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 211): remover a moldura/barra de selecao (v97)

- **Problema reportado:** barra azul-ciano arredondada que aparecia quando um objeto ficava selecionado (nas imagens: a volta do botao "★ 150 gemas" na LOJA e, ao rolar a lista, a moldura ficava dessincronizada, acima do painel).
- **Causa:** o `selectionImage` (Frame com UIStroke ciano, thickness 2, transparency 0.2, UICorner 12) usado como `SelectionImageObject` dos botoes; ao abrir o painel, `GuiService.SelectedObject = firstSelectable(panelScroll)` seleciona o primeiro botao do conteudo (na LOJA, `Panel.Content.GemGrid.Gem_roboExtra.TextButton`, "★ 150 gemas") e o Roblox desenha essa moldura.
- **Correcao (v97, `ClientMain`):** o `selectionImage` passou a um Frame vazio invisivel (BackgroundTransparency = 1, sem UIStroke nem UICorner); continua a ser o `SelectionImageObject` dos botoes para suprimir a moldura azul padrao do Roblox. Nenhum `local` novo adicionado (limite de 200 registos locais).
- **Testes (Play, VIP ABSOLUTO):** `loadstring` OK; loja aberta com a tecla L -> `GuiService.SelectedObject = Panel.Content.GemGrid.Gem_roboExtra.TextButton` ("★ 150 gemas") com `SelectionImageObject` = SelectionImage (0 filhos, BackgroundTransparency 1); captura da janela sem moldura a volta do botao; Output limpo. Save **211** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 212): mesmo padrao de bug nos outros scripts do cliente (v98)

- **Verificacao estatica (IntroController, EnvironmentMain, MachineFx):**
  - `IntroController`: nenhum `return` no topo do script; `FindFirstChildOfClass`/`FindFirstChild` so em botoes criados pelo proprio script e protegidos por `if`; `require(RS.Shared...)` igual ao `ClientMain`. Sem o padrao.
  - `EnvironmentMain`: nenhum `return` no topo (returns dentro de funcoes e de um `task.spawn`); regista as pecas do workspace por `GetDescendants` + `DescendantAdded`. Em Play: 9/9 pecas `EnvBlink` e 12/12 rotores a animar. Sem o padrao.
  - `MachineFx`: **tinha o padrao**. `register` fazia `inst.PrimaryPart or inst:FindFirstChild("Hub")` e saia em silencio se o Hub nao existisse, e tambem saia se os atributos (`SpinSpeed`, etc.) ainda fossem 0. O modelo FXAnimated chega ao cliente antes dos filhos/atributos -> em Play, **0/93** modelos animavam.
- **Correcao (v98, `MachineFx`):** tabela `retryArmed`; se o modelo nao esta pronto (sem Hub BasePart ou sem atributos de animacao), o `register` liga `inst.ChildAdded` e `inst.AttributeChanged` e volta a chamar `register` quando chegarem; `unregister` limpa `retryArmed[inst]`. `loadstring` OK (125 linhas).
- **Testes (Play, VIP ABSOLUTO):** antes: fx hubs moved 0/93, blink 9/9, rotors 12/12. Simulacao (tag antes do Hub; tag antes dos atributos): antes nao animava, agora anima (diff 3.21). Depois: **30/30** modelos FXAnimated a <=190 studs da camara a animar (22 rodam o Hub + 8 so glow); os outros 63 estao >190 studs (limite `MAX_DIST=190` do script). Output limpo. Save **212** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 213): cooldown restante no botao USAR da mochila (v99)

- **Pedido:** mostrar no botao USAR (mochila, painel SOCIAL) o tempo restante do cooldown da Bomba de Empurrao e do Pulso de Congelamento.
- **Servidor (`InventoryService.use`, v99):** ao aplicar o cooldown, publica `player:SetAttribute("ItemReady_" .. id, workspace:GetServerTimeNow() + cooldown)` (tempo do servidor, o cliente le com o mesmo relogio sincronizado). A validacao do cooldown nao mudou.
- **Cliente (`ClientMain`, v99):**
  - `renderSocial`: itens com `def.Cooldown > 0` guardam o botao em `panelExtra.bagCd[id]`; se `ItemReady_<id>` ainda esta no futuro, o botao nasce com `"aguarde Ns"` e cor `Color3.fromRGB(150, 165, 190)`.
  - Heartbeat (a cada 15 ticks): atualiza o texto `"aguarde Ns"` (`math.ceil(rest)`), e quando o cooldown acaba volta a `"USAR"` dourado. Sem `local` novo no topo (limite de 200 registos).
- **Testes (Play, VIP ABSOLUTO, harness temporario so em Play: `DataService.MemoryOnly=true`, `VipAbsoluto.Enabled=false`, scripts de teste removidos):** `InventoryService.use` pushBomb -> true, freezePulse -> true, 2o pushBomb -> false (cooldown); atributo `ItemReady_pushBomb/freezePulse` chega ao cliente com o mesmo valor; painel SOCIAL aberto: Bomba de Empurrao -> "aguarde 7s"/"aguarde 1s" e Pulso de Congelamento -> "aguarde 10s"/"aguarde 3s" (cinza), os outros itens -> "USAR" dourado; depois do fim -> "USAR" dourado; `loadstring` OK; Output limpo. Save **213** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 215): indicador de buffs no HUD (v100)

- **Pedido:** pequeno indicador no HUD com o tempo restante do Escudo (`PushShieldUntil`), Surto de Velocidade (`SpeedSurgeUntil`) e Ima de Dados (`DataMagnetUntil`), atributos agora definidos no Humanoid por `InventoryService.applyBuffs`.
- **Cliente (`ClientMain`, v100):**
  - `panelExtra.buildBuffHud()` (funcao em campo de tabela; sem `local` novo no topo, limite de 200 registos) cria o `BuffHud`: Frame 236x66 em (10, 222) por baixo do cartao de missao, fundo escuro, UICorner, UIStroke dourado, UIListLayout + UIPadding, com 3 TextLabels (`Escudo` ciano, `Velocidade` lima, `Ima` dourado), todos invisiveis.
  - Heartbeat (a cada 15 ticks): le `hum:GetAttribute("PushShieldUntil"/"SpeedSurgeUntil"/"DataMagnetUntil")`, calcula `rest = until - os.time()` e escreve `"<icone> <nome> <Format.time(rest)>"` (ex.: "Escudo 24s"); esconde as linhas expiradas e o frame so fica visivel quando ha pelo menos um buff ativo.
- **Testes (Play, harness temporario so em Play: `DataService.MemoryOnly=true`, `VipAbsoluto.Enabled=false`, `InventoryService.use` pushShield/speedSurge/dataMagnet; scripts de teste removidos):** atributos no Humanoid definidos; `BuffHud.Visible=true` com "🛡 Escudo 24s", "⚡ Velocidade 24s", "🧲 Ímã 54s" (pos 10,222; 236x66); com os atributos encurtados para 1s -> `BuffHud.Visible=false` e as 3 linhas escondidas; `loadstring` OK; Output limpo. Save **215** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 216): acesso lateral ao mezanino pelas escadas de servico do casco

- **FactoryFloorBuilder (v101, `Version="v101"`):** os rails laterais (`railZ` em x=±19) passam a ter uma abertura de 3,4 studs junto à frente (z = -30,6..-27,2); `RailBarrier` lateral reduzido de 18,8 para 15,4 de comprimento. Escada central, `railX` da frente (abertura x ±3,75) e rail do fundo ficam iguais.
- **Rampas invisíveis (2 `SideStairRamp`):** ao lado de cada escada lateral do casco (x=±48,8; largura 2,2; comprimento 22,32; 36,3°), do topo do `PlotBase` (y=-1,0) até Y=12,2; base em z=∓30, topo em z=∓12. `CanCollide=true`, `Transparency=1`, `CanQuery=false`, `CastShadow=false`.
- **Passadiços invisíveis (2 `SideStairBridge`):** planos a Y=12,2 (topo), largura 2,2, do topo de cada rampa até ao vão do rail lateral (z=-28,9); esquerda 34,26 studs, direita 50,6; entram ~0,5 studs no deck.
- **Testes:** `loadstring` OK; Play como dono (VIP ABSOLUTO → não grava): `UpperFloor` `DesignVersion=v101`; 2 `SideStairRamp` + 2 `SideStairBridge` (`collide=true`, `transp=1`); `RailBarrier` laterais 15,4; escada central: base → deck (0; 15,20; -29,73; floor=Metal); rampa+bridge esquerda: base (y=-1) → topo (pés 12,2) → deck (-16,56; 15,20; -28,88; floor=Metal); rampa+bridge direita: base → deck (17,19; 15,20; -29,10; floor=Metal); Output limpo; perfil real no DataStore inalterado (lastSeen 1798052503, tokens 311960,2247, factoryFloor=0). Save **216**.
- **Nota:** as escadas laterais ficam no exterior do casco (x=±48,95; z=∓12); o acesso é pela borda do `PlotBase` (y=-1,0), contornando o plot pela entrada da fachada (x -12..12).

## Atualizacao 2026-12-24 (versao salva 217): WalkSpeed definido so no cliente (Speed Surge, sprint e congelamento)

- **InventoryService (v102, `applyBuffs`):** o servidor deixou de escrever `WalkSpeed` e de usar `SpeedSurgeOrig`/`SPEED_SURGE_BONUS`; so mantem o timer (`data.speedSurgeUntil`) e o atributo `SpeedSurgeUntil` no Humanoid (com `task.delay` para o limpar). O congelamento (`freezePulse`) passou a ser so o atributo `FrozenUntil` (com `task.delay` para o limpar); `FrozenOrig` removido.
- **ClientMain (`applyMovement`, v102):** unico lugar que define `WalkSpeed`: (passe sprint = 22, senao 16) + 16 com `SpeedSurgeUntil` ativo; ×0,3 (min. 2) se `FrozenUntil` ativo; campos `MOVE.freezeScheduled` e `MOVE.surgeScheduled` reagendam `applyMovement` no fim de cada timer. Sem `local` novos no topo.
- **Testes (Play como dono, VIP ABSOLUTO: sprint=true):** base 22; item `speedSurge`: 38 (22+16), atributo `SpeedSurgeUntil` no Humanoid, `SpeedSurgeOrig=nil`; respawn com surto ativo: 38 e atributo reposto; fim do surto: 22 (nao 16) e atributo nil; `FrozenUntil` ativo: 6,6 (22×0,3); fim: 22; Output limpo; DataStore real inalterado (lastSeen 1798052503, sprint=false). Save **217**.

## Atualizacao 2026-12-24 (versao salva 218): hitbox invisivel no telhado do casco

- **FactoryShellBuilder (v3, `Version="v3"`):** `add` passou a aceitar `opts.collide` (`CanCollide = opts.collide == true`; `CanQuery = CanCollide and opts.query ~= false`; default continua false). `buildRoof` cria `ShellRoofHitbox` (Part invisivel, `CanCollide=true`, `CanQuery=false`, `Transparency=1`, `CastShadow=false`, `Anchored=true`): 96×1×96 studs em y=29,1 (faces em 28,6 e 29,6), cobrindo o telhado inteiro (paineis, claraboias, exaustores, AC, antenas e cupula continuam decorativos).
- **Testes (Play como dono, VIP ABSOLUTO):** `FactoryShell` DesignVersion v3, 868 partes, 1 parte com colisao (a hitbox) em (0; 29,10; 0) 96×1×96; queda de y=36 em (12; -12): pousa em cima do telhado (root 32,60 = pes 29,60, chao SmoothPlastic); salto no mezanino com salto turbo (JumpPower 80): root maximo 26,49 (bate por baixo em 28,6; sem hitbox chegaria a ~31,5); Output limpo; perfil real no DataStore inalterado (lastSeen 1798052503). Save **218**.

## Atualizacao 2026-12-24 (versao salva 219): detalhes de PCB no mapa (MapDecor)

- **Novo `Workspace.MapDecor` (435 BaseParts, so decorativo):** componentes eletronicos gigantes e trilhas nas margens livres do PCB, em volta do lobby (x 138..520 e -520..-138; z -110..110):
  - **Leste:** 7 capacitores eletroliticos C1..C7 (r 6,5-8,5; h 16-30) em z=-84; 5 resistores R1..R5 (corpo bege 30 studs, 4 faixas: castanho/preto/vermelho/ouro) em z=82; chip QFP U1 (46x46, 32 pinos, tampa metal, nucleo neon) em (296,10); indutor L1 (232,34); cristal Y1 (372,-16); bateria CMOS BT1 (390,16); header J1 (388,62).
  - **Oeste:** indutores L2..L4 em z=88; resistores R6..R8 deitados ao longo de z em x=-400; capacitores C8..C10 em z=-34; chip SOIC U2 (-290,26); cristal Y2 (-250,-30); header J2 (-180,44); 6 capacitores de tantalo SMD (TC1) em x=-178.
  - **Trilhas (Traces/Vias):** bus de 4 trilhas (1 neon cyan) + horizontais + diagonais + vias douradas; bus exterior em x=+-468..480.
  - **Leds:** 24 LED SMD neon; **Silkscreen:** 96 barras brancas (contornos); **Labels:** 30 rotulos de serigrafia (C1..C10, R1..R8, U1, U2, L1..L4, Y1, Y2, BT1, J1, J2, TC1) com SurfaceGui; **Hardware:** 8 parafusos. Tudo Anchored, CanCollide=false, CanQuery=false, CanTouch=false, CastShadow=false.
- **Verificacao:** 0 overlaps com pecas do jogo (GetPartBoundsInBox); bounds x[-521.6..521.6] y[-2.25..29.4] z[-108.4..108.4]; Play como dono: jogador pousa na margem em (200; 1,0; 0) e anda ate z=-39,1 (nada bloqueia); Output limpo; DataStore real inalterado (lastSeen 1798052503). Save **219**.

## Atualizacao 2026-12-24 (teste, sem alteracao de codigo; versao salva 219): percurso do jogador a volta do plot

- **Percurso testado em Play (como dono, Plot_4, Humanoid real andando a 16 studs/s via MoveTo, fisica normal):**
  1. **Sair pela fachada:** de (x=2; z=-38; terreo) ate (2,00; 3,00; -53,04) no walkway (Material Concrete). A abertura da fachada e x -8..+8 (entre EntrancePost x=-12 e x=+12; DockPost em x=-6, 0, +6; passagem livre em x=2) — passou.
  2. **Contornar pela borda do PlotBase:** walkway (-48,20; 3,00; -53,98) → borda oeste (-49,30; 2,00; -44,78) (Material Slate; pes em -1,00). Borda livre (faixa x 48..50 do PlotBase) — passou.
  3. **Subir a escada lateral oeste:** base da rampa (-49,14; 2,40; -29,51) → topo (-48,85; 14,99; -12,63) (SmoothPlastic). Rampa SideStairRamp (x=-48,8; z=-30..-12; y=-1→12,2) — subiu.
  4. **Atravessar o passadico oeste:** SideStairBridge de (-48,8; 12,2; -12) ate ao vao do rail (-19; 12,2; -28,3): chegou a (-19,63; 15,20; -28,32) — passou.
  5. **Entrar no mezanino:** MoveTo (-10; 12; -36) → (-10,75; 15,20; -35,40) no Deck (Material Metal; pes em 12,20) — entrou.
## Atualizacao 2026-12-24 (versao salva 220): rampa lateral refeita (base na escada, subida a partir do chao)

- **FactoryFloorBuilder (v107, `Version="v107"`):** a rampa lateral (`SideStairRamp`) tinha a base 18 studs ao lado da escada (z=∓30) e quem chegava a escada (z=∓12) nao tinha por onde subir. A rampa foi refletida: base (chao, Y=0) agora em z=∓12 (na escada) e topo (Y=12,7) em z=∓30 (mezanino), inclinacao 35 graus, `CanCollide=true`, `Transparency=1`, `CanQuery=false`. A espessura passou de 0,6 para 2,0 studs para garantir colisao do Humanoid. O `SideStairBridge` acompanhou (topo da rampa em z=∓30).
- **Playtest (como dono, VIP ABSOLUTO):** `UpperFloor` DesignVersion v107, 2 `SideStairRamp` com Z=[-30,73,-11,61]/[11,61,30,73] e Y=[0,00,13,86]; Output limpo (sem erros); DataStore real inalterado (lastSeen 1798052503).

## Atualizacao 2026-12-24 (versao salva 224): marcas neon na rampa lateral

- **FactoryFloorBuilder (v108):** adicionadas marcas neon discretas (cyan, transparency 0,35/0,45, CanCollide=false, CanQuery=false, CastShadow=false) no inicio da rampa (`SideStairMark`, patamar no chao, z=∓12) e ao longo da rampa e do passadico (`SideStairStripe`, 3 na rampa + 2 no bridge). 2 marks + 10 stripes por mezanino (5 por lado). Sem alteracao da rampa/bridge.
- **Playtest (como dono, VIP ABSOLUTO):** DesignVersion v108; parts=347; Output limpo; DataStore real inalterado.

## Atualizacao 2026-12-24 (versao salva 226): simplificacao do bloco lateral

- **FactoryFloorBuilder (v110):** removidas as 10 faixas `SideStairStripe` (3 na rampa + 2 no passadico por lado) que eram decorativas; mantido o patamar `SideStairMark` (2 por mezanino). Rampa, bridge e escada central intocados. parts=337 (era 347).
- **Verificacao (Play como dono, VIP ABSOLUTO):** DesignVersion v110; `StairRamp=true`, `RailBarrier=true`; Output limpo; DataStore real inalterado.

## Atualizacao 2026-12-24 (versao salva 227): detalhe PCB no interior do lobby (MapDetail/PcbDetail)

- **Novo `Workspace.Lobby.LobbyDetail.MapDetail.PcbDetail`:** 10 subpastas (Traces, Vias, Leds, Capacitors, Resistors, Chips, Hardware, Silkscreen, Labels, SMD) com 392 partes, no mesmo estilo visual do `Workspace.MapDecor` (cobre, neon, chips QFP, capacitores, resistores, indutores, cristais, coin cell, headers, parafusos, silkscreen, labels SurfaceGui, SMD). Bounds x[-87,5..90], y[-2,9..19], z[-75..75], dentro do MapDetail.
- **Propriedades:** todas as partes `Anchored=true, CanCollide=false, CanQuery=false, CanTouch=false, CastShadow=false` (sem colisao, sem bloquear jogadores). Save **227** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 228): luzes suaves no MapDecor

- **MapDecor:** adicionados 64 `PointLight` (Brightness 0,3-0,6, Range 6-10, Shadows=false) aos 24 LEDs (Brightness 0,6, Range 10), 4 trilhas neon (Brightness 0,4, Range 8) e 36 vias (Brightness 0,3, Range 6). Cor do PointLight = cor da parte. Sem alteracao de geometria.
- **Verificacao (Edit):** 64 PointLights; Output limpo. Save **228** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 236): saida pelo telhado (escada de servico lateral)

- **FactoryShellBuilder (v16):** adicionada rampa invisivel `ShellLadderRamp` (4x29x4, CanCollide=true, Transparency=1) na escada de servico lateral (x=±48,95, z=∓12), cobrindo de y=0 a y=29. Adicionado trigger `ShellLadderExit` (2x2x2, CanTouch=true, Transparency=1) no topo da escada (y=29,5). Add function atualizada para suportar `opts.touch`.
- **ShellLadderExitHandler (Script):** novo script em ServerScriptService que monitoriza jogadores proximos dos triggers (distancia < 4 studs, Y > 10) via Heartbeat e teleporta para o chao (y=3, convertido para world space). Cooldown de 2s por jogador.
- **Verificacao (Play como dono, VIP ABSOLUTO):** DesignVersion v16; 2 rampas + 2 triggers; descida testada com sucesso em ambos os lados (teleport de y=30 para y=1/chao). Output limpo; DataStore real inalterado. Save **236** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 241): hitboxes de colisao nas paredes do casco (FactoryShellBuilder)

- **FactoryShellBuilder (v22):** adicionadas 6 hitboxes invisiveis `ShellWallHitbox` nas paredes do casco para impedir jogadores de atravessar: laterais (2, 10x28,6x94, de y=0 a y=28,6), traseira (1, 94x28,6x4), frente laterais (2, 15,6x28,6x4) e frente superior (1, 24,4x6,3x4). Todas com CanCollide=true, Transparency=1, CanQuery=false, CanTouch=false, CastShadow=false. Rampa lateral, trigger e handler do telhado (v16) mantidos.
- **Verificacao (Play como dono, VIP ABSOLUTO):** DesignVersion v22; 6 hitboxes; jogador bloqueado pelas paredes laterais (testado: teleport para dentro do plot, caminhada em direcao a parede para em x≈-98,4, antes da parede em x≈-103,9). Output limpo; DataStore real inalterado. Save **241** (TeamCreate).

## Atualizacao 2026-12-24 (versao salva 251): teste de percurso completo no Play (teclado e camera)

- **FactoryShellBuilder (v22 → v31):**
  - Hitboxes laterais afinadas de 10,0 para 1,0 de espessura (para permitir acesso aos degraus da escada de servico).
  - Rampa `ShellLadderRamp` redimensionada de 4x29x4@y=14,5 para 4x24x4@y=17,0 (para nao bloquear ao nivel do chao).
  - Degraus `ShellLadderStep` alargados de 0,5 para 2,0 em X e engrossados de 0,5 para 2,0 em Y; profundidade aumentada de 0,9 para 1,9 em Z.
  - `ShellLadderTopRamp` alargado de 1,6x0,6x1,6 para 4,0x2,0x4,0; rotacao de 15 graus removida (agora horizontal).
  - `WALL_X` movido de 47,95 para 47,5 (mais espaco junto a escada).
  - Versao bumpada v22 → v31.
- **ShellLadderExitHandler (Script):** corrigido bug `worldPos = exit.plot:GetPivot():PointToWorldSpace(exit.part.Position)` → `worldPos = exit.part.Position` (posicao ja em world space, resultava em coordenada errada). Limiar Y alterado de 10 para 28 (evita triggers falsos).
- **Testes (Play como dono, VIP ABSOLUTO):** jogador spawna em Plot_4. Plataformas `ServiceLadderPlatform` e `ServiceLadderPlatform2` testadas (caminhavel sem cair). Descida pelo telhado testada (handler teleporta de y=29,5 para y=3). Hitboxes testadas (jogador bloqueado pelas paredes). Output limpo. DataStore real inalterado.
- **Pendencias:** escada de servico (degraus verticais, 0,85 de espacamento) nao e caminhavel por MoveTo/jump; rampa `ShellLadderRamp` e vertical (90 graus), nao caminhavel; `SideStairRamp` (37,7 graus) faz jogador deslizar. Estes sao problemas de design de nivel que requerem mudancas adicionais.
- **Save:** versao 251 (TeamCreate).

- **Novo `Workspace.CorridorDecor`:** 4516 partes decorativas no estilo PCB (traces, vias, LEDs, chips) distribuidas em 26 subpastas:
  - 14 corredores horizontais entre plots (22 partes cada, traces + vias + LEDs + chips)
  - 8 corredores verticais entre as duas linhas de plots (268 partes cada)
  - 4 beiradas do mapa (Norte, Sul, Leste, Oeste) com grades de traces + vias + LEDs + chips (345-694 partes cada)
- **Propriedades:** todas as partes `Anchored=true, CanCollide=false, CanQuery=false, CanTouch=false, CastShadow=false` (sem colisao, sem bloquear jogadores).
- **Verificacao (Edit):** 4516 partes, 0 bad props. Output limpo. Save **242** (TeamCreate).

## Ajuste v66 — freeze pulse end to end (ClientMain)

- **Bug corrigido:** o cliente não detectava quando `FrozenUntil` era definido no servidor (atributo no Humanoid). `applyMovement` só era chamado em `CharacterAdded`, `StateChanged` e tarefas agendadas. Agora `CharacterAdded` e o bloco inicial registram `hum:GetAttributeChangedSignal("FrozenUntil"):Connect(applyMovement)`, de modo que o congelamento é aplicado imediatamente.
- **Teste:** jogador congelado vai a 0,3x velocidade (ex.: 22 → 6,6 com passe sprint) e volta a 22 quando `FrozenUntil` expira ou é limpo. Verificado em Play via simulação de `FrozenUntil` no Humanoid.
- **Nota:** `DataService.MemoryOnly` permanece `false` (perfil real `PlayerData_v1`/`User_10482391990` intacto).

## Ajuste v32 — hitbox do telhado simplificada (FactoryShellBuilder)

- **Antes:** `ShellRoofHitbox` 96×1,0×96 em y=29,1 (cobria 28,6..29,6).
- **Depois:** 96×0,7×96 em y=28,95 (cobre 28,6..29,3).
- **Motivo:** as paredes terminam em 28,6 (WALL_TOP) e os paineis do telhado vao de 28,9 a 29,3 (ROOF_Y=29,1, espessura 0,35). A extensao de 29,3 a 29,6 era desnecessaria. Os exaustores (base em y=29,5) ficam acima da hitbox mas nao precisam de colisao propria.
- **Versao salva:** 254 (FactoryShell v32).

## v259 - Offline reward path fixed
- VipAbsoluto.ensureResources: removed pendingOffline reset (was zeroing every tick).
- DataService.loadPlayer: preserve pendingOffline around applyProfile.
- EconomyService.snapshot: added pendingOffline field.
- Tested: popup shows correct tokens/data/seconds.

## v263 - Laser de porta (nova feature)
- ItemConfig: adicionado item "laserDoor" (200 gemas).
- LaserService: novo servico que coloca laser na porta da fabrica, mata outros jogadores ao tocar, toggle on/off pelo dono.
- InventoryService.use: ao usar laserDoor, seta data.laserDoorOwned e coloca o laser.
- Boot: require/init/start do LaserService, remote RequestToggleLaser.
- EconomyService.snapshot: adicionado laserDoorOwned.
- ClientMain: botao de toggle do laser (visivel quando dono possui).

## v265 - Correcao de walkability (escadas/rampas)
- FactoryShellBuilder: steps da escada de servico alterados de 0.85 para 0.5 de espacamento vertical, com offset horizontal de 1.0 por degrau (escada em ziguezague substituida por escada reta). Steps redimensionados de 2.0x2.0x2.0 para 1.2x0.4x2.0.
- FactoryShellBuilder: ShellLadderRamp (parede vertical 90 graus) substituida por rampa a 45 graus (0.6x34.0).
- FactoryFloorBuilder: SideStairRamp reduzida de ~33.7 para ~26.9 graus (distancia horizontal 18->24) para evitar deslizamento.
- FactoryShellBuilder: escada Z-axis (parede traseira) steps corrigidos (espacamento 0.9->0.5, offset horizontal adicionado).
- Testado em Play: jogador subiu escada de servico de Y=3 ate Y=27.6. Jogador subiu rampa lateral de Y=6 ate Y=12.5 sem deslizar.

## v266 - Objetos decorativos do spawn espalhados pelo mapa com hitbox
- **PcbDetail (lobby/spawn):** os 84 componentes 3D (10 capacitores C1..C10, 10 resistores R1..R10, 4 chips U1..U4, 4 indutores L1..L4, 4 cristais Y1..Y4, 4 coin cells BT1..BT4, 4 headers J1..J4, 8 parafusos, 12 SMD Tant, 24 LEDs; 312 partes) foram movidos do piso do lobby para 4 faixas livres do mapa (N z 347..420, S z -418..-347, E x 465..690, W x -690..-465), com base no chao y=-2. Zonas: N=23, S=18, E=21, W=22; bounds X[-684..665] Z[-408..397]; 0 sobreposicoes com o cenario e entre grupos.
- **Hitboxes:** nova pasta `Lobby.LobbyDetail.MapDetail.PcbDetail.Hitboxes` com 84 Parts invisiveis (`<id>_Hitbox`, AABB de cada componente, Anchored, CanCollide=true, CanQuery=false, CanTouch=false, CastShadow=false, Transparency=1). As pecas visuais continuam CanCollide=false.
- **Ficou no lobby:** a arte plana do PCB (Traces, Vias, Silkscreen, Labels) continua embutida no piso (abaixo de y=0, invisivel); nenhum componente visivel resta acima do piso em x/z +-74.
- **Teste (Play, Server):** 84 hitboxes; jogador teleportado ao lado do C1_Hitbox (495; 190) e com MoveTo ao centro parou a 0,53 studs da face (dx 9,08 > meia largura 8,55), sem entrar na hitbox; Output limpo; perfil real intacto. Save **266**.

## v267 - Revisao do laser de porta (simplificacao)
- **`LaserService` (117 -> 101 linhas):** removidos `Workspace`/`Shared`/`EconomyService` nao usados e o `deps.economy` (o toggle nao mudava o snapshot; o `sync` era inutil). `init(remotes, dataService, plotService)`. `getDoorPosition` sem os 2 fallbacks mortos (todos os plots e o `PlotTemplate` tem `EntrancePostL/R`); `placeLaser` devolve false sem porta. Removido `isEnabled` (sem chamadores). Limpeza passa a usar `PlotService.OnPlotReleased` em vez de `Players.PlayerRemoving`. Novo `LaserService.install(player)` (poe `laserDoorOwned=true` e chama `placeLaser`). `toggle` sem `if ls.part`; handler Touched simplificado (obtem o jogador pelo `hit.Parent` primeiro); `RequestToggleLaser` so responde sucesso se `toggle` aplicar o estado; removidos `CanQuery/CanTouch = true` (defaults).
- **`InventoryService`:** `require(LaserService)` no topo (era `require` dentro de `use`); bloco do laser chama `LaserService.install(player)`; novo guard: se `def.LaserDoor and data.laserDoorOwned` recusa sem consumir o item ("Você já tem o ... instalado.").
- **`Boot`:** `LaserService.init(R, DataService, PlotService)`.
- **`ClientMain`:** removido o loop `spawn(while true task.wait(1) updateLaserBtn())` e os 2 locals de topo (`laserBtn`, `updateLaserBtn`); botao criado uma vez em `panelExtra.buildLaserBtn()` (campos de tabela, sem locals novos; usa `player:WaitForChild("PlayerGui")`, porque capturar `playerGui` estourava o limite de 200 registos do chunk) e visibilidade atualizada no handler de `StateChanged` com `s.laserDoorOwned`.
- **`ItemConfig`:** Desc do `laserDoor` corrigida (o botao de ligar/desligar fica na tela, nao na loja).
- **`EconomyService`:** sem mudancas (`laserDoorOwned` no snapshot continua a alimentar o botao).
- **Testes (Play, harness temporario so em Play, `MemoryOnly=true`):** `use` cria `LaserDoor_<UserId>` no centro da porta (12x4x0,5, vermelho, transp 0,3, CanCollide=false, CanTouch/CanQuery true); 2o uso recusado sem consumir; toggle off 0,9/(80,80,80) e on volta a 0,3/(255,0,0); dono encostado no laser fica com vida 100; `OnPlotReleased` remove e `OnPlotReady` recria; remoto do cliente liga/desliga e replica; botao `LaserToggleGui.ToggleLaser` visivel com `laserDoorOwned=true`, texto `Laser: ON`; Output sem erros; perfil real intacto. Save **267**.

## Teste de percurso (sem alteracao de codigo): escada de servico, rampa invisivel do telhado e escada lateral
- **Metodo:** Play (dono, VIP ABSOLUTO), harness temporario em ServerScriptService (removido no fim), Humanoid real (WalkSpeed 16, JumpHeight 7,2) com `Humanoid:MoveTo`. Caminhada a pe com salto so quando travado. Posicoes em coordenadas locais do `Plot_4` (pivot em world (-56, 0, 200)).
- **1) Chao -> telhado pela escada de servico (esquerda, z=-12): NAO CHEGA AO TELHADO.**
  - No piso, andando -x em z=-12 a partir de x=-32: o jogador para em x=-40,9 (fundo dos degraus tapa o vao; a base da escada comeca dentro do `ShellWallHitbox`, x -48..-47).
  - Subida possivel: pulando do lado do piso (~x=-46, z=-10) para cima dos degraus; sobe grounded de Y raiz 8,6 ate 27,6 e trava em (x~2,1; z=-12) sob o `ShellRoofHitbox` (fundo 28,6 = topo do ultimo degrau 28,6). Fica ~1,7 stud abaixo do telhado (topo 29,3), sem abertura.
  - As outras 3 escadas (direita: x 49,95..104,95 em z=12; duas de tras: x=+-12, z 49,9..104,9) sobem para FORA do casco e terminam no ar (~55 studs da parede), sem ligacao ao telhado (alturas: degrau 1 topo 1,1; degrau 56 topo 28,6).
- **2) Telhado -> chao pela rampa invisivel (`ShellLadderRamp`): a descida funciona.**
  - Esquerda: do telhado (raiz 32,3) em (-40, -24), andando -x e depois +z: entra na rampa em x~-48,8, desce grounded ate ao fundo (z~0), cai ~6 studs para o `PlotBase` (topo y=-1; raiz 2,0) em (-49,45; 2,8); vida 100.
  - Direita: mesma descida; mas em z~21,7 a rampa cruza a `SideStairRamp` (sobe de z=9,1 a z=33,1) e o jogador sobe nela, parando em pe em (49,47; raiz 12,6; 24,1).
  - **Armadilha no telhado:** andar na borda esquerda do telhado em z=-12 (a menos de 4 studs de (-49,45; 29,5; -12)) dispara o `ShellLadderExitHandler` (teleporta para y=3) e o jogador cai FORA do plot no chao do mapa (local ~(-50,9; y=-2; -11,8)). O mesmo no lado direito em z=+12.
- **3) Volta ao chao pela escada lateral (`UpperFloor`): bloqueada nos dois sentidos.**
  - Do mezanino (Deck, raiz 15,2) pelos vaos para a ponte: anda ate x=-44,0 e para em x=-46,5 porque o `ShellWallHitbox` (x -48..-47, y 0..28,6) atravessa a ponte. Ao forcar o alvo, cai da ponte e fica preso em cima de uma peca (raiz 11,0) junto a parede.
  - Do chao pela `SideStairRamp` esquerda (x=-48,8): sobe de z=-8,7 a z=-10,9 e trava no `ShellLadderRail` de (-48,9; -11,5), que e collide e cruza a rampa. O mesmo poste bloqueia o lado direito em z~11,5.
  - Direita depois da rampa do telhado: em z~24 na `SideStairRamp`; a andar -z sobe para a `ShellLadderRamp` invisivel e trava no `ShellLadderRail` em z~13,0 (raiz 19,3); a andar +z chega ao topo da escada lateral e a ponte e bloqueada pelo `ShellWallHitbox` em x~46,5.
- **Nada foi alterado no place** (save 267 continua); harness removido; perfil real intacto.

## v269 - Escada de servico ao longo da parede (degraus menores, ~33.7 graus)
- **`FactoryShellBuilder` (v32 -> **v33**):** no ramo `axis == "X"` de `serviceLadder` (escadas laterais esquerda e direita) os degraus deixaram de subir em X (1.0 por degrau; 28 studs ao lado para 14 acima, 26.6 graus, entrando dentro da fabrica a esquerda e para fora do casco a direita) e passaram a subir **ao longo da parede, em Z**: 76 degraus de 2.0 x 0.4 x 0.8 (largura x espessura x piso), avanco 0.6 e subida 0.4 por degrau (atan(0.4/0.6) = 33.7 graus). Topo do 1o degrau em y=-0.6 (sobre o `PlotBase`, topo -1.0) e topo do ultimo em 29.4 (telhado 29.3). Faixa x -50..-48 (esq) / 48..50 (dir), encostada ao `ShellWallHitbox`. Esquerda: z 49 (fundo) -> 4 (topo), sobe em -Z; direita: z -49 -> -4, sobe em +Z. O topo fica ao lado da borda do telhado e o jogador entra no telhado andando +X (esq) / -X (dir). Faixa livre: z >= ~3.6 (fora da `SideStairRamp` z -33.6..-8.7 e da `ShellLadderRamp` invisivel z -24.2..0.2).
- **Removido do ramo X (pecas do modelo antigo, presas a `pz` = -12/+12):** 2 `ShellLadderRail` (postes collide; eram os que cruzavam a `SideStairRamp` em z~-11.5/+11.5), os 56 degraus antigos, `ShellLadderTopRamp`, `ShellLadderCage` (9 argolas + 18 barras), `ShellLadderCageBar` x2, `ShellLadderTop`, `ShellLadderExit` (gatilho do teleporte na borda do telhado) e `ShellLadderGlow`. A `ShellLadderRamp` (rampa invisivel de descida) e as escadas de tras (`axis == "Z"`, x=+-12, z 48.9..104.9) ficaram iguais. O `ShellLadderExitHandler` continua no lugar, mas sem `ShellLadderExit` no casco (lista vazia, nao faz nada).
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario so em Play; Plot_4, coordenadas locais):**
  - Geometria: `ShellLadderStep` x264 (152 novas X + 112 de tras), `ShellLadderRamp` x2, `ShellLadderRail` x4 (so as de tras); sem Exit/Top/TopRamp/Cage/Glow. Esq (novas): z 4..49, topo Y -0.6..29.4, x -50..-48. Dir (novas): z -49..-4, topo Y -0.6..29.4, x 48..50.
  - Subida esquerda a pe, sem salto: base (-49.05, raiz 2.0, 49.7) -> z46.2 raiz 4.03 -> z36.3 10.96 -> z25.9 17.83 -> z16.1 24.40 -> z8.9 29.19 -> z5.4 31.44 -> telhado (-44.6, 32.30, 4.2) e (-39.0, 32.30, 4.0), grounded SmoothPlastic, vida 100. (Em z5.4 o `MoveTo` parou a 1.44 do alvo z4, mas o passo seguinte para o telhado andou normalmente.)
  - Subida direita a pe, sem salto: base (49.05, raiz 3.0, -49.7) -> z-46.2 4.14 -> z-36.0 11.17 -> z-26.1 17.75 -> z-16.1 24.39 -> z-9.3 28.92 -> z-5.2 31.74 -> telhado (44.7, 32.30, -4.2) e (38.8, 32.30, -4.0), vida 100.
  - Telhado -> rampa invisivel esquerda (sem teleporte; Exit removido): telhado (-47.45, 32.30, -23.1) -> rampa (-49.28, 31.95, -23.7) -> 28.03 @ z-19.3 -> 19.18 @ z-10.8 -> 11.41 @ z-3.0 -> 8.01 @ z0.5 -> cai e aterrissa em (-49.26, raiz 2.00, 2.87) no `PlotBase` (Slate), vida 100; segue a pe ate a faixa da frente (-49.17, 2.01, -2.04) e ao pe da escada lateral (-49.06, 2.00, -7.94).
  - Output sem erros nem warnings; harness removido; perfil real intacto. Save **269** (v33).
- **Nao mudou:** a ponte da escada lateral continua bloqueada pelo `ShellWallHitbox` em x~-46.5; o fundo da rampa invisivel continua a cair ~6 studs para o `PlotBase`; as escadas de tras (`axis == "Z"`) continuam a subir para fora do casco.

## v271 - Revisao de walkability: escada vertical (TrussPart) e remocao de rampas/passadicos invisiveis
- **`FactoryShellBuilder` (v33 -> v34):** removida a escada em degraus ao longo da parede (76 degraus x2), a rampa invisivel a 45 graus `ShellLadderRamp` (x2) e as escadas de tras (`axis == "Z"`: 112 degraus + 4 rails no ar). `serviceLadder` foi apagado. `buildLadders` agora cria por lado: 1 `TrussPart` `ShellLadder` (2 x 30.3 x 2, de y=-1.0 no `PlotBase` ate 29.3 = topo do telhado, x=+-49.0; esquerda z -5..-3, direita z 3..5) + 1 patamar `ShellLadderLanding` (2 x 0.25 x 4, topo 29.3, encostado a borda do telhado; esquerda z -3..+1, direita z 5..9, ambos do lado +Z da escada).
- **`FactoryFloorBuilder` (v110 -> v111):** removido o acesso lateral invisivel ao mezanino (`SideStairRamp` x2, `SideStairBridge` x2, `SideStairMark` x2, variaveis `SIDE_*`) e fechados os vaos dos rails laterais (z -30.6..-27.2). O mezanino fica so com a escada central (visivel; `StairRamp`, `StairSideBarrier` e `RailBarrier` continuam iguais, `RailBarrier` x5).
- **Removidos:** `ServerScriptService.ShellLadderExitHandler` (Script sem nenhum `ShellLadderExit` no casco) e `Plot_4.ServiceLadderPlatform` (parte invisivel colidivel 40x2x20 em local (56,-1,-12); so existia no Plot_4, sem referencias em scripts).
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario; Plot_4, coordenadas locais):** shell v34, floor v111; `ShellLadder` x2, `ShellLadderLanding` x2, sem Step/Ramp/Rail; `RailBarrier` x5; sem `SideStair*`. Esquerda: base (-49.05, raiz 2.0, -8.5) -> Climbing (t=1.0 raiz 8.89; t=1.8 raiz 22.93) -> patamar (-49.23, 32.30, -2.14, Metal) -> telhado (-45.02, 32.30, -1.22, SmoothPlastic), vida 100. Direita: base (49.05, raiz 2.0, 0.0) -> Climbing (8.12; 22.71) -> patamar (49.07, 32.30, 5.87, Metal) -> telhado (44.79, 32.30, 6.83, SmoothPlastic), vida 100. Telhado <-> patamar anda-se a pe (raiz 32.30; Metal em x=-48.04). Descida: do patamar o jogador passa por cima do truss e cai (~30 studs) ate ao chao, vida 100 (sem dano de queda).
- Output sem erros nem warnings; harness removido; perfil real intacto. Save **271**.

## v272 - Rampa invisivel ShellLadderRamp a 30 graus (comprimento ajustado)
- **`FactoryShellBuilder` (v34 -> v35):** a `ShellLadderRamp` (removida em v271) voltou, agora a **30 graus** (antes 45) e mais comprida: `Vector3.new(4.0, 0.6, 48.08)`, `CFrame.new(sx * 49.45, 17.02, 21.67) * CFrame.Angles(math.rad(30), 0, 0)` (1 por lado; invisivel, collide, query=false). Topo da superficie em (y 29.30, z 1.00), encostado a borda +Z do patamar `ShellLadderLanding` (z -3..+1, topo 29.3); fundo em (y 5.26, z 42.64); depois cai ~6 studs para o `PlotBase` (topo -1.0). Mantem o mesmo desnivel de antes (~24 studs): comprimento 34 -> 48.08 (= 24.04 / sin 30) e avanco 41.64.
- **Escada direita alinhada com a esquerda:** `buildLadders` deixou de ter `z0` diferente por lado; agora `ShellLadder` (TrussPart 2 x 30.3 x 2) em z -5..-3 e `ShellLadderLanding` em z -3..+1 nos dois lados (x = +-49.0), para a rampa da direita (z 1..42.64) caber dentro do `PlotBase` (z <= 50).
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario; Plot_4 local):** shell v35; `ShellLadder` x2, `ShellLadderLanding` x2, `ShellLadderRamp` x2; rampa: up=(0, 0.866, 0.500) -> 30.0 graus; highSurf (y 29.30, z 1.00), lowSurf (y 5.26, z 42.64) nos dois lados. Esquerda: sobe a escada ate ao patamar (raiz 32.30, Metal) e desce a rampa a pe, sempre grounded (Running, SmoothPlastic): z7.19 raiz 28.69 -> z16.99 23.07 -> z26.77 17.65 -> z37.02 11.47 -> z41.27 9.22 -> sai em z45.67 (raiz 5.23, em queda) -> aterrissa no PlotBase em (-49.45, raiz 2.00, 45.9), vida 100. Direita: igual (z7.07 28.79 -> 16.81 23.26 -> 26.87 17.35 -> 36.85 11.60 -> 41.29 9.01 -> aterrissa em (49.45, raiz 2.00, 45.93), Slate, vida 100). Subida pelas escadas continua a funcionar (Climbing ate ao patamar).
- Output sem erros nem warnings; harness removido; perfil real intacto. Save **272**.

## v273 - Escadas laterais do mezanino: WedgePart + patamar (substituem a SideStairRamp rotacionada)
- **`FactoryFloorBuilder` (v111 -> v112):** nova escada lateral por lado, dentro da fabrica, do chao (y=0) ao mezanino (topo do Deck y=12.2), junto ao vao do rail lateral (z -30.6..-27.2, reaberto: `SIDE_GAP = 3.4`, `railZ(XMIN, ZMIN, ZMAX - SIDE_GAP, true)` e `railZ(XMAX, ZMIN, ZMAX - SIDE_GAP, true)`).
  - `SideStairWedge` x2: `WedgePart` solido e colidivel (3.4 x 12.2 x 21.0, ~30.1 graus), em local (sx*20.7, 6.1, -16.7) com `CFrame.Angles(0, math.pi, 0)`: face alta (y=12.2) em z=-27.2 e ponta (y=0) em z=-6.2. Sem rampa invisivel nem peca rotacionada de colisao.
  - `SideStairLanding` x2: patamar colidivel 3.4 x 0.4 x 4.0, topo 12.2, em local (sx*20.7, 12.0, -29.2): z -31.2..-27.2, x 19.0..22.4 (direita) / -22.4..-19.0 (esquerda), encostado ao `Deck` (borda x=+-19) e ao vao do rail.
  - Faixa livre verificada no Plot_4 (Edit): sem equipamentos; so o `PlotDetails.Decor.Deco_WorkPadA/B` (placa 6x6, topo 0.35, em z -11..-5) fica na ponta da cunha (a cunha assenta sobre a placa; a placa forma um degrau de 0.35 na entrada).
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario; Plot_4 local; ANTES de salvar):** floor v112, shell v35; `SideStairWedge` x2 (WedgePart, collide) e `SideStairLanding` x2 (collide), `RailBarrier` x5.
  - Direita, chao -> mezanino: (20.7, raiz 3.00, -3.0) -> z-9.05 raiz 4.64 -> z-17.05 8.97 -> z-23.95 13.30 -> patamar (20.70, 15.10, -28.11) -> deck (15.24, 15.20, -29.03) -> (0.90, 15.20, -29.94), Running/Metal, vida 100. Descida: deck -> patamar (19.65, 15.20, -29.24) -> chao (20.68, 2.98, -4.04), vida 100.
  - Esquerda, chao -> mezanino: (-20.7, 3.00, -3.0) -> 4.48 @ z-8.81 -> 9.15 @ z-16.90 -> 13.35 @ z-24.03 -> patamar 15.18 @ z-28.21 -> deck (-15.05, 15.20, -29.06) -> (-9.08, 15.20, -29.86), Running/Metal, vida 100.
  - Output sem erros nem warnings; harness removido; perfil real intacto. Save **273**.

## v274 - Botao do laser no ClientMain: visibilidade/texto no render loop e texto so apos confirmacao do servidor
- **`ClientMain` (StarterPlayerScripts):**
  - `remotes.StateChanged`: removida a linha que atualizava `panelExtra.laserBtn.Visible`; o handler so guarda `state = s`.
  - Render loop (junto ao bloco do `uiTick`/`buffHud`): le `state.laserDoorOwned` e atualiza o botao: `lb.Visible = owned` e `lb.Text = panelExtra.laserOn and "Laser: ON" or "Laser: OFF"` (so escreve quando muda).
  - `panelExtra.buildLaserBtn()`: `panelExtra.laserOn = true` (laser nasce ligado no `LaserService.placeLaser`); `btn.Activated` so faz `remotes.RequestToggleLaser:FireServer(not panelExtra.laserOn)` (sem alterar o texto localmente).
  - `remotes.ActionResult`: quando `ok`, `message == "Laser ligado"` -> `panelExtra.laserOn = true`; `message == "Laser desligado"` -> `panelExtra.laserOn = false` (mesmas mensagens que o `LaserService.start()` envia). O toast/som continuam iguais.
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario; sem gravar perfil):** `LaserService.install` -> snapshot `laserDoorOwned=true` -> botao `Visible=true`, `Text="Laser: ON"`. `RequestToggleLaser:FireServer(false)`: texto imediato e a 0,05 s continua `"Laser: ON"`; laser no servidor passa a transparency 0,90 / (80,80,80); ActionResult -> texto `"Laser: OFF"` (a 0,75 s). `FireServer(true)`: texto imediato `"Laser: OFF"`; laser 0,30 / (255,0,0); ActionResult -> `"Laser: ON"`. Com `data.laserDoorOwned=false` no snapshot o botao fica `Visible=false` e volta a `true` quando o snapshot repoe `true`. Output sem erros nem warnings. Save **274**.

## v275 - Estado do laser no snapshot do servidor; texto do botao vem do snapshot
- **`ServerScriptService.Services.LaserService`:** novo `LaserService.isEnabled(player)` (le `lasers[player]`; `false` se nao ha laser no plot).
- **`ServerScriptService.Services.EconomyService`:** `require(script.Parent.LaserService)` no topo; `snapshot(player)` agora inclui `laserDoorOn = LaserService.isEnabled(player)` (logo depois de `laserDoorOwned`). O loop de envio marca `dirty` a cada tick para quem tem plot, entao o estado chega no proximo `StateChanged` (~1 s). `placeLaser` (plot pronto / plot reclamado) repoe `enabled = true`, entao o snapshot volta a `true`.
- **`ClientMain`:**
  - `panelExtra.laserOn` removido (campo, init em `buildLaserBtn`, leitura no render loop e escrita no `ActionResult`). O `ActionResult` nao compara mais `"Laser ligado"` / `"Laser desligado"`; so `ok` + `"Conquista:"` (toast e som continuam iguais).
  - Render loop: `lb.Visible = state.laserDoorOwned` e `lb.Text = state.laserDoorOn and "Laser: ON" or "Laser: OFF"` (so escreve quando muda).
  - `btn.Activated`: `remotes.RequestToggleLaser:FireServer(not (state.laserDoorOn == true))`.
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario; sem gravar perfil):** `install` -> snapshot `laserDoorOwned=true, laserDoorOn=true` -> botao `Visible=true, Text="Laser: ON"`. `FireServer(false)`: texto imediato e +0,05 s segue `"Laser: ON"`; laser no servidor 0,90 / (80,80,80); +1,65 s texto `"Laser: OFF"` (vindo do snapshot). Simulacao de reclaim (`removeLaser` + `placeLaser`): antes `snapOn=false`; depois `snapOn=true` e laser 0,30 / (255,0,0) em Plot_4; botao volta a `"Laser: ON"`. Output sem erros nem warnings. Save **275**.

## v276-v278 - Follow-ups: drops de dados + ima real, acessibilidade, VFX/som da bomba, placar quase em tempo real, Professor Orion ramificado
- **Itens 1, 2 e 3 ja estavam prontos (conferidos no Play):** `InventoryService.applyBuffs` reaplica escudo/surto/ima no spawn e no rejoin (atributos no Humanoid); `WalkSpeed` do surto e aplicado pelo cliente (`state.speedSurgeUntil`) - depois de `LoadCharacter` o novo Humanoid recebeu os 3 atributos e o cliente ficou com WalkSpeed 38 / JumpPower 80. Bomba (8 s) e pulso (10 s) tem `Cooldown` no `ItemConfig` + `griefLimiter` 1/s (v93). HUD de buffs mostra a contagem ("Escudo 1m 30s", "Velocidade 1m 30s", "Ima 1m 34s").
- **4) Drops + ima:** novo `ServerScriptService.Services.DropService` (Boot: require/init/start). A cada 4 s cada jogador com plot ganha um `DataDrop` (esfera neon dourada, `Workspace.DataDrops`, max 6, some em 30 s, valor = max(10, floor(dps))). Encostar (4.5 studs) coleta: soma em `data.data`, `stats.dataCollected` e `dailyProgress.dataCollected` + `EconomyService.sync`. Com `dataMagnetUntil` ativo, drops ate 45 studs sao puxados a 42 studs/s e coletados. `EconomyService.requestClick` nao dobra mais o clique com o ima (removido). Drops sao limpos no `OnPlotReleased`/`PlayerRemoved`. Teste: 4 drops em ~10 s; coleta andando (statsDelta 33.5M, drop removido); ima com drop a 45.0 studs -> dropsLeft 0, statsDelta 45.1M.
- **5) Acessibilidade:** `DataService` settings default ganhou `colorblind = false`; `EconomyService` `RequestSetSetting` aceita `reducedMotion` e `colorblind` (antes eram recusados). `Strings.Settings.colorblind = "Paleta para daltonicos"`; aba Configuracoes lista a opcao. Novo LocalScript `StarterPlayerScripts.AccessibilityFX`: paleta Okabe-Ito (verde->verde azulado, vermelho->vermelho-alaranjado, dourado->amarelo, ciano->azul claro, rosa->magenta claro) aplicada a cada 1 s em PlayerGui quando `settings.colorblind` (fica fora do ClientMain por causa do limite de 200 registradores). `EnvironmentMain` e `RobotService` (`state.calm` pelo dono do plot) agora respeitam `reducedMotion`: rotadores/blinkers/emissores/luzes sem animacao e robos sem balanco, sway, flicker do feixe e pulso do scanner. Teste: settings salvaram no perfil; 19 elementos dourados viraram (240,228,66); robos com calm=true.
- **6) VFX/som do impacto:** `ClientMain` ItemEffect: o servidor envia `FireAllClients(player, kind, pos, radius)` e o handler do cliente esperava `(kind, pos, radius)` - por isso nada aparecia. Corrigido para `function(_who, kind, pos, radius)` + `typeof(pos)`. Agora cria `ItemFx` (part invisivel) com `Sound` (rbxassetid://1390124665, volume 0.4 bomba / 0.3 pulso, pitch 0.8 / 1.35, no sfxGroup) e `ParticleEmitter` de explosao (laranja na bomba, azul no pulso; Emit 44/26; pulado com reducedMotion). Teste com bomba real: ItemFx[Sound+ParticleEmitter] playing=true, cor (255,170,70).
- **7) Placar quase em tempo real:** `LeaderboardService.start()` ganhou um vigia de 1 s que compara a assinatura de `serverEntries()` (nome:tps:renascimentos) e chama `refreshServer()` (+ `refreshGlobal()` no modo local) quando muda; fora do modo local agenda `publish()`+`refreshGlobal()` com espera de 25 s. O loop de 60 s continua. O intervalo antigo do placar local (`LeaderboardRefresh`) e 10 s.
- **8) Professor Orion ramificado:** `IntroController` trocou a lista fixa por `directorLinesFor(s)` (recebe o snapshot em `showDirectorDialogue(showIntro, s)`): com renascimentos >= 1 a fala 2 vira "Voce ja renasceu N vezes!..."; com `factoryFloor >= 1` a fala 3 fala do andar extra; senao, com `modelLevel >= 5`, fala do nivel do modelo. Testes: funcao gera as 5 falas originais para jogador novo e as falas trocadas para rebirths=2/floor=1/model=10; dialogo abriu no Play.
- **9 e 10 nao feitos:** polimento mobile precisa de testes em aparelhos reais; conteudo novo (maquinas/eventos) fica para depois do balanceamento, como na propria lista.
- **Observacao:** o ClientMain esta no limite de registradores locais (200); qualquer local novo no nivel raiz quebra o carregamento - usar campos de tabelas existentes ou scripts separados.

## v279 - Rampas laterais de acesso ao mezanino removidas (FactoryFloorBuilder v113)
- **`ServerScriptService.Services.FactoryFloorBuilder` (v113):** removido o bloco "ESCADAS LATERAIS" (`SideStairWedge` + `SideStairLanding`, 2 de cada, em x=±20,7). Removido o `SIDE_GAP = 3.4`; `railZ(XMIN, ZMIN, ZMAX, true)` e `railZ(XMAX, ZMIN, ZMAX, true)` agora fecham as laterais inteiras. Escada central (`StairRamp`, 18 `Step`, `StairSideBarrier`), deck, arco e pads iguais. `Version = "v113"` forca a reconstrucao do `UpperFloor`.
- **Testes (Play, dono, VIP ABSOLUTO; sem gravar perfil):** `Plot_12.UpperFloor` DesignVersion `v113`, 335 partes; sem `SideStairWedge`/`SideStairLanding` (pecas com "Side" no nome: so as 2 `StairSideBarrier` da escada central); `RailBarrier` laterais em x=±19 com 18,8 de comprimento (Z -46..-27,2); `RailGlass`/`RailTop` laterais com 18,8; escada central intacta (1 `StairRamp`, 18 `Step`); Output do servidor sem erros. Save **279**.

## v282 - Revisao da Parte 1: limpeza e simplificacao (FactoryConfig, ResearchConfig, ResearchService, EconomyService, MachineService, ModelService, DataService, ClientMain)
- **FactoryConfig:** removidos os campos `Unlock` dos marcos (nao eram lidos por nenhum script; os desbloqueios vem de `ReqModel`/`ReqFactory`).
- **ResearchConfig:** removidas as constantes mortas `ModelDiscount`, `OfflineBonus` e `AutomlDiscount`. Cada no agora tem `Value` (0.15, 0.20, 0.10, ...); novos helpers `ensure(data)` (normaliza `research.points/nodes`), `bonus(data, id)` (0 se o no nao foi feito), `xpMult(data)` e `getNode` via mapa `byId`. `modelCost`, `offlineBonus` e `rateFor` leem do proprio no; sem fallbacks.
- **ResearchService:** usa `ResearchConfig.ensure(data)` no lugar das 3 checagens de tipo repetidas; restante igual.
- **EconomyService:** os bonus de pesquisa em `computeRates` viraram `1 + ResearchConfig.bonus(data, id)` (mesmos valores). Novo `EconomyService.addFactoryXp(player, data, amount)` centraliza o ganho de XP e a entrega dos marcos (mensagem + `RobotFree`); usado por `tickFactory`, `claimOffline`, compra de maquina (`XpPerMachineLevel`), compra do andar (`FloorXp`), compra de modelo (`XpPerModel`) e renascimento (`XpPerRebirth`, em `RebirthService`, agora depois do `resetProgress`). Antes, compras que cruzavam um nivel nao entregavam o marco. `snapshot` monta `machines` a partir de `MachineConfig.Order` (era uma tabela fixa de 25 campos); removido `researchPct` de `factoryIntel` (nao era usado); `socialBonus` sem `+ 0`.
- **MachineService:** removidos `buildGpuVisual`, `buildFactoryVisual` e a construcao antiga de base/neon/bezel/painel das maquinas de pad (~330 linhas): tudo isso era destruido e refeito por `MachineVisuals.apply`. Agora ha um unico `createMachineModel` (corpo + rotulo, com escala do 1o andar) e um unico `updateMachineVisual` (cria se falta, atualiza rotulos e aplica `MachineVisuals` + `applyLevelLook`); removido o tween `fresh` (o `apply` sobrescrevia). `getPad` usa mapa `PAD_SLOT`; helper `reject(player, msg)` nas mensagens de bloqueio; `buyFloor` sem fallbacks `or` nas constantes de `FactoryConfig`.
- **ModelService / RebirthService / DataService:** compra de modelo e renascimento usam `addFactoryXp`. `DataService`: calculo offline em um bloco so, sem `_savedPending` (applyProfile nao mexe em pendingOffline) e sem atribuicoes redundantes a `MemoryOnly`; `MachineConfig.Machines.dataLake.OfflinePerLevel` direto.
- **ClientMain:** `renderFactory` nao repete mais `floorIsBuilt`/`floorBuilt` nem os `or 5 / or 15 / or 2000000 / or 0.15` das constantes de `FactoryConfig.Floor*`; valores lidos uma vez no inicio da funcao.
- **LeaderboardService (extra):** `publish` limita o tokens/s a 1e15 antes do `math.floor` - com o VIP ABSOLUTO o tps (~1e23) passava do inteiro aceito pelo OrderedDataStore e gerava `ValueNotNumeric` no Output do Studio.
- **Testes (Play, dono, VIP ABSOLUTO; sem gravar perfil):** 72 checagens no servidor, 0 falhas: tabela de XP/titulos/bonus e `computeRates`/`machineGains`/`factoryIntel` identicos aos valores de base (3 perfis sinteticos: sem nos, 6 nos, 9 nos; `rates[none]` 175 / 308.09207520000001 / 107826.49572768922 etc.); 25 maquinas do `Plot_12` com a mesma contagem de partes e posicoes/rotulos de base; pesquisa: comprar `coletaOtimizada` (100 -> 50 pontos), saldo insuficiente, id invalido, repetido, `esteiraNeural`, `automl` sem requisito, `ensure` com tabela corrompida; XP: nivel 5 da +1 robo, `tickFactory` com `treino` (XP 62.5 e pontos = taxa*dt); compra `dataLake` (+25 XP e visual criado), bloqueio por modelo, `buyFloor` bloqueado e construido (+5000 XP), `buyNext` (+500 XP, custo com AutoML), renascimento (+1000 XP e +1 robo pelo marco do nivel 5); cliente sem erros; `publish` 5x com tps 3.59e19 -> 1e15 e servidor sem erros. Save **282**.

## v284 - Laser na entrada no modo VIP e conversa com o Diretor Orion no lobby
- **`VipAbsoluto.ensureResources`:** `data.laserDoorOwned = true` - no modo de teste VIP ABSOLUTO o laser nasce instalado e ligado na entrada do plot (o `LaserService.placeLaser` roda no `OnPlotReady`, depois do `applyProfile`). Para jogadores normais continua sendo o item de 200 gemas. O botao `Laser: ON` aparece sozinho.
- **`Workspace.Lobby.Diretor` (place):** billboard `Title` agora e "DIRETOR ORION"; novo `ProximityPrompt` `TalkPrompt` no `Head` (ActionText "Conversar", ObjectText "Diretor Orion", HoldDuration 0, MaxActivationDistance 14, RequiresLineOfSight false).
- **Novo `ServerScriptService.Services.DialogueService`:** `init(remotes, dataService)`; `talk(player)` envia o remote `DirectorTalk` ao cliente com `rebirths`, `factoryFloor` e `modelLevel`; `start()` liga `TalkPrompt.Triggered` a `talk` (avisa se o prompt nao existir).
- **`Boot`:** novo remote `DirectorTalk` (servidor -> cliente); require/init/start do `DialogueService`.
- **`IntroController`:** `DirectorTalk.OnClientEvent` abre o dialogo (`showDirectorDialogue(nil, s, "Fechar")`); `showDirectorDialogue` ganhou `closeLabel` (rotulo do ultimo botao: padrao "Começar" na intro, "Fechar" no lobby). Nome atualizado para "Diretor Orion" no titulo e na 1a fala ("Eu sou o Diretor Orion..."); as outras falas e ramificacoes nao mudaram. O `DirectorTalk` e criado pelo Boot antes do cliente pedir.
- **Testes (Play, dono, VIP ABSOLUTO; sem gravar perfil):** `data.laserDoorOwned=true`; `LaserDoor_<UserId>` no `Plot_12` em (-56, 8, -153), 12x4x0,5, vermelho (255,0,0), transp 0,3, CanCollide false, replicado no cliente; snapshot `laserDoorOwned=true`/`laserDoorOn=true`; `LaserService.toggle` desliga (transp 0,9, snapshot on=false) e liga (0,3, on=true); botao `Laser: ON` visivel no HUD. Prompt `Workspace.Lobby.Diretor.Head.TalkPrompt` (Enabled, Conversar, Diretor Orion, hold 0, dist 14, sem linha de visao); billboard "DIRETOR ORION". `DialogueService.talk(plr)` (mesma funcao ligada ao `Triggered`) abriu o `DirectorDialogue` no cliente com "DIRETOR ORION", 1a fala "Olá, jovem pesquisador! Eu sou o Diretor Orion, e vou ser seu mentor nessa jornada." e botoes Próximo/Pular; visto tambem na captura da janela do Play. Cliente e servidor com 0 erros e 0 warnings.
- **Nao verificado em execucao:** o clique nas 5 falas (clique sintetico e clique em segundo plano sao bloqueados neste ambiente; o modo que rouba foco nao foi usado porque havia outro jogo na frente). O botao "Fechar" na ultima fala e as falas ramificadas seguem a mesma logica de `directorLinesFor` validada na v278. Save **284**.

## v287 - Item 10: novas maquinas e eventos (3 maquinas nos nichos + 3 eventos relampago)
- **Novas maquinas (total 28):**
  - `aceleradorAprendizado` (Acelerador de Aprendizado): ReqModel 6 (AGI), ReqFactory 23, 4.500.000 tokens, crescimento 1.30, cor (120,255,190). +3% de XP de fabrica por nivel em **todas** as fontes (o multiplicador entra em `EconomyService.addFactoryXp` via `MachineConfig.factoryXpMult(data)`).
  - `mercadoDados` (Mercado de Dados): ReqModel 7 (Pesquisador), ReqFactory 24, 4.000.000 tokens, crescimento 1.28, cor (90,205,255). +0,5% dos tokens/s viram dados/s por nivel (`TokensToDataPerLevel = 0.005`), aplicado no fim de `computeRates` depois da Ponte de Inferencia (nao realimenta a Ponte).
  - `oraculoSuperinteligencia` (Oraculo de Superinteligencia): ReqModel 10 (Superinteligencia), ReqFactory 37, 150.000.000 tokens, crescimento 1.32, cor (255,220,110). +0,5% de tokens/s e +0,5% de dados/s por nivel para cada marco de fabrica alcancado (15 marcos no total; 14 no nivel 37).
- **Integracao das maquinas:** `MachineConfig` (Order/FactoryOrder/Machines/TECNOLOGIAS/TECH_TIERS + helpers `factoryXpBonus`, `factoryXpMult`, `mercadoDadosBonus`, `milestoneCount`, `oraculoTokenBonus`, `oraculoDataBonus`; novo require de `FactoryConfig`); `FactoryConfig.Milestones` ganhou [23], [24] e [37]; `DataService` defaults e `RebirthService.resetProgress` com os 3 ids; `MachineService` SHAPES/FACTORY_SPOTS/LABEL_EXTRA com formas compactas nos nichos ao lado do altar: direito (11.9, 32.6) e (11.9, 40.6), esquerdo (-11.9, 32.6), rot 90/-90; `MachineVisuals` **v91** (3 builders novos: pilha de camadas neurais, colunas de cambio com duto e moedas orbitais, pedestal com olho oracular e pilares de previsao; entradas no BUILDERS; Version v91 forca reconstrucao); `EconomyService` (`computeRates`, `factoryIntel` com xpPct/mercadoPct/mercadoData/oraculoMilestones/oraculoTokensPct/oraculoDataPct, `addFactoryXp`, `tickFactory`); `ClientMain` (`machineGainText` para os 3 ids, 2 linhas novas na telemetria da fabrica com `tRow` 380 e `unlockText` em y=322).
- **Eventos relampago (novos, convivem com o evento sazonal):** `EventConfig.LiveEvents` = `surtoTokens` (Surto de Tokens, +50% tokens/s), `chuvaDados` (Chuva de Dados, +50% dados/s) e `pulsoPesquisa` (Pulso de Pesquisa, +50% pesquisa/s); duracao 120 s, intervalo 180 s, primeiro disparo 45 s apos o boot. Novo `ServerScriptService.Services.LiveEventService` (`init`, `start`, `current`, `bonusFor`, `snapshot`, `trigger`, `triggerById`, `stop`; avisa todos com `ActionResult` "Evento relâmpago: ..."). `Boot` faz require/init/start. `EconomyService` aplica os bonus em `computeRates` (tokens/dados) e em `tickFactory` (pesquisa) e expoe `liveEvent` no snapshot. `ClientMain`: a linha `EventInfo` do HUD mostra o evento sazonal e/ou "⚡ nome tempo" com contagem regressiva; alarga para 360 px (300 no modo narrow) enquanto ha evento relampago e fica visivel mesmo com `ActiveEvent = "none"`.
- **Testes (Play, dono, VIP ABSOLUTO, harness temporario; sem gravar perfil):** `loadstring` OK nos 11 scripts editados; Order 28, FactoryOrder 22, LiveEvents 3; helpers xp10=0.300, xpMult=1.300, mercado10=0.0500, ms23=7, ms37=14, orT/orD(10x14)=0.700. `computeRates` base click=20, dps=5.460, tps=33.469; `mercadoDados` lvl 10 somou exatamente tps*0,05 aos dados/s sem mexer nos tokens/s; `oraculo` lvl 10 com fabrica lvl 23 deu x1,350 em tokens/s e dados/s (esperado 1,35); `addFactoryXp` 100 XP virou 130 com `aceleradorAprendizado` lvl 10 (x1,30). Eventos: desligado zera os 3 bonus; `surtoTokens` x1,5 tokens/s; `chuvaDados` x1,5 dados/s sem bonus de tokens; `pulsoPesquisa` x1,5 pontos de pesquisa (`tickFactory`); `stop()` limpa e `snapshot().liveEvent` fica nil. No `Plot_12` (VIP): os 3 modelos existem com `DesignVersion = "v91"`, 94/88/97 partes, rotulos "Acelerador de Aprendizado", "Mercado de Dados" e "Oráculo de Superinteligência", nas posicoes locais previstas (forma base/pad dentro dos nichos x 8,4..15,4 / z 28,3..36,9 e z 36,5..44,7; as faixas neon de nivel 5+ sao as mesmas de todas as maquinas laterais). Cliente: "Natal | Moedas: ∞ | IA do Papai Noel: OK | ⚡ Surto de Tokens 1m 48s" com largura 360; modelos replicados com rotulos. Servidor e cliente com 0 erros e 0 warnings. Save **287**.
- **Nao verificado em execucao:** abrir o painel FABRICA para ver os cartoes e a telemetria das 3 maquinas novas (logica conferida por codigo/helpers e compilacao) e o ciclo automatico completo dos eventos relampago (45 s + 120 s + 180 s); o gatilho manual e o snapshot/contagem no HUD foram testados.

## v288 - Laser da porta cobre o vao inteiro entre os posts
- **Problema:** o laser tinha `Size = Vector3.new(12, 4, 0.5)` fixo, mas os posts `EntrancePostL`/`EntrancePostR` ficam a 24 studs um do outro (x ±12 no PlotTemplate, posts de 2 de espessura). Sobravam ~5 studs de cada lado, e dava para passar andando em volta.
- **Correcao em `ServerScriptService.Services.LaserService`:** nova funcao `getDoorWidth(plot)` calcula `math.abs(postR.Position.X - postL.Position.X) + max(postL.Size.X, postR.Size.X)`; `placeLaser` usa essa largura em vez do 12 fixo e so cria o laser se os dois posts existirem. Altura (4) e profundidade (0.5) nao mudaram.
- **Teste (Play, dono, Plot_12):** part `LaserDoor_10482391990` criado com `size = 26, 4, 0.5`, x de -69 a -43 e z de -153.25 a -152.75. As faces internas dos posts sao -69 e -43, ou seja, o laser encosta nos dois posts e nao sobra vao lateral. `loadstring` do script OK, servidor sem erros. Save **288**.

## v290 - Laser em linhas paralelas e novas emotes nos robos (six seven)
- **`LaserService` reescrito:** o laser deixou de ser um bloco unico e passou a ser um `Folder` `LaserDoor_<UserId>` com duas partes de trabalho: `Sensor` (invisivel, `CanTouch = true`, `CanCollide = false`, `CanQuery = false`) que cobre todo o vao, e 6 `Line1..Line6` (Neon, `CanTouch = false`) horizontais e paralelas que fazem o efeito visual. `LINE_COUNT = 6`, `LINE_THICK = 0.16`, `DOOR_DEPTH = 1.2`.
- **Vao completo:** `getDoorWidth` continua a dar a largura entre as faces internas dos posts (26 no PlotTemplate) e o novo `getDoorHeight` da `max(postL.Size.Y, postR.Size.Y) - 1.0` (11, com posts de 12). `getDoorPosition` deixou de somar `+2` em Y: o laser fica centrado nos posts, das linhas em y 1,42 a 10,58, por isso ja nao passa por baixo a andar.
- **Morte de outros jogadores:** o handler `Touched` do `Sensor` mata (`hum.Health = 0`) qualquer jogador que nao seja o dono, quando o laser esta ligado. `toggle` agora liga/desliga as linhas e o `CanTouch` do sensor pelo novo `setVisual(ls, on)`. `removeLaser` apaga o `Folder` inteiro.
- **Emotes dos robos (`RobotService` + `RobotModel` v84):**
  - `EMOTES` passou a ter 8 entradas: wave, dance, salute, cheer, point, **sixseven**, **spin**, **robot**.
  - Chance de emote no fim do trabalho subiu de 35% para 55%; o sixseven dura 3,2-4,2 s (os outros 2,0-3,4 s).
  - `RobotModel.jointAngles` tem poses novas para `spin` (pivo a rodar, bracos recolhidos) e `robot` (bracos em angulo reto alternando, estilo danca de robo).
  - O `sixseven` ficou com o movimento certo: um braco sobe enquanto o outro desce (`armL = -0.3 - 0.85*max(0,s)`, `armR = 0.3 + 0.85*max(0,-s)`, `s = sin(clock*5 + phase)`), joelhos alternados e cabeca a balancar ao mesmo tempo.
- **Testes (Play, dono, Plot_12; sem gravar perfil):** `loadstring` OK nos 3 scripts. `jointAngles` em modo emote: sixseven da armL -17 -> -57 e armR 30 -> 17 (alterna), robot alterna -28/-6/-63 com armR simetrico, cheer fixo em -74/-74, spin com bracos fixos e corpo a rodar. `placeLaser` devolveu true: `Sensor` 26 x 11 x 1,2 em (-56, 6, -153) e `Line1..Line6` 26 x 0,16 x 0,16 de y 1,42 a 10,58. Dono levado para dentro do laser: `Touched` disparou (LeftLowerLeg, RightFoot, LeftFoot, LeftUpperLeg, RightUpperLeg, RightLowerLeg) e a vida ficou em 100 - o dono nao morre. Servidor sem erros. Save **290**.
- **Nao verificado em execucao:** a morte de um segundo jogador (so existe um player no Play; a regra e a mesma linha de codigo validada pelo disparo do `Touched` e pela imunidade do dono) e o sixseven visto no modelo 3D (so a matematica das juntas foi conferida).

## v292 - Laser mata intruso com Humanoid (teste com clone) e sem pastas duplicadas
- **Regra de morte mudou em `LaserService`:** o handler do `Sensor` ja nao usa `Players:GetPlayerFromCharacter`. Agora pega o `Humanoid` do modelo tocado e mata se ele nao for o `player.Character` do dono (`hum.Parent == ownerChar` -> ignora). Assim mata qualquer personagem intruso (jogador ou clone/NPC com Humanoid) e o dono passa sempre. `Players` deixou de ser preciso no script.
- **`setVisual` agora le as pecas da pasta:** percorre `ls.folder:GetChildren()` (BasePart com nome `Line*`) e o `Sensor` da pasta, em vez de usar as referencias guardadas. `toggle` passou a refletir sempre no que esta no plot.
- **Duplicados:** `placeLaser` apaga uma pasta `LaserDoor_<UserId>` antiga antes de criar a nova, por isso fica um laser por plot mesmo que a funcao seja chamada duas vezes.
- **Teste com dois personagens (Play, Plot_12, laser do teste; perfil nao carregou neste Play):** intruso criado com `char:Clone()` (o `Archivable` do personagem e `false`, tem de ser posto a `true` antes do `Clone`), `Humanoid` com 100. Resultados:
  - laser ON: intruso `100 -> 0` em 2 s (morto) e dono `100` (vivo);
  - `toggle(false)`: `Line1` transparencia 0,85, cor (80,80,80), `Sensor.CanTouch = false`; intruso novo ficou em `100`;
  - `toggle(true)`: o mesmo intruso foi a `0` e o dono continuou em `100`.
  - 1 so pasta `LaserDoor_10482391990` no plot. Servidor sem erros. Save **292**.
- **Nota:** os dois clones foram apagados no fim do teste e o Play foi parado; nada foi gravado no perfil.

## v296 - Loja com placas graficas novas e desenhos 3D proprios por item
- **`ReplicatedStorage.Shared.Modules.ShopArt` (novo ModuleScript):** monta modelos 3D pequenos para cada item da loja, um desenho diferente por `Id`, para nao repetir imagens. Funcoes: `ShopArt.build(id)` (devolve um `Model`) e `ShopArt.attach(parent, id, position, size)` (cria um `ViewportFrame` com camera e modelo dentro). Desenhos: `roboExtra`, `boost15`, `boost1h`, `dataPack`, `pushBomb`, `freezePulse`, `pushShield`, `speedSurge`, `dataMagnet`, `laserDoor`, `gems100`, `gems500`, `gems1200`, `pacoteInicio`, `vip`, `x2Tokens`, `autoCollect`, `x2Data`, `sprint`, `saltoTurbo`, `modeloNeural`, `modeloQuantum`, `modeloSingularidade`, mais um `default` (caixa) para ids sem desenho.
- **Cards de gema (`ClientMain.renderGemCard`):** o `ImageLabel` foi trocado por um `ViewportFrame` do `ShopArt.attach(card, item.Id, ...)` com `UICorner` de 9. Cada item mostra o seu modelo, em vez da mesma imagem `81002870705036` usada por 7 itens.
- **Linhas da loja (`ClientMain.renderShopRow`):** o `Thumb` passou de `ImageLabel` para `Frame` com `ClipsDescendants` e um `ViewportFrame` 3D de 68x68. A imagem so aparece (`Pic`) quando o id nao tem desenho proprio.
- **Placas graficas (`ClientMain.buildShowcaseGpu`):** o `else` dos niveis passou a `elseif tier == 4` e entraram 6 desenhos novos, todos diferentes:
  - tier 5 `Reator de Fusao`: base, coluna com plasma Neon e 3 bobinas com aro Neon.
  - tier 6 `Amplificador Quantico`: pedestal, pilar, orbe com nucleo e 3 aneis pontilhados (14 esferas cada, eixos xy/xz/yz) mais 4 nos.
  - tier 7 `Estacao de Equipe`: base, dois modulos com ecra Neon, antenas e um feixe com hub e pacotes.
  - tier 8 `Ponte de Inferencia`: deck, dois pilares com faixa Neon e feixe com pacotes de dados.
  - tier 9 `Criostase Quantica`: base, tanque `Glass`, nucleo Neon, tampas, 3 aneis de gelo pontilhados e 4 lascas.
  - tier 10 `Laboratorio Neural`: prato, cerebro holografico (3 esferas), haste e 6 neuronios com sinapses.
  - Ajudantes novos dentro da funcao: `vCyl` (cilindro em pe), `ringY`, `ringZ` e `dotsRing` (anel de esferas).
- **Problema corrigido:** os aneis feitos com cilindro fino eram discos cheios e tapavam o orbe da GPU Neural; passaram a aneis pontilhados.
- **Testes:** `loadstring` OK em `ClientMain` e `ShopArt`. Os 10 niveis de GPU montam sem erro com 31/47/51/41/15/51/16/13/51/18 partes. Os 23 ids de item montam (5 a 20 partes cada) e o `attach` cria o `ViewportFrame` com camera. Vistos no viewport do Studio: reator com bobinas, orbe com aneis pontilhados, estacao, ponte, criostase e laboratorio. Nada de teste ficou no place.
- **Nao verificado:** a loja aberta no ecra com os icones novos (o Play deste Studio abre sempre com o aviso de recompensa offline e o teclado nao abriu o painel). Falta abrir a LOJA e olhar os 10 cards.
- Save **296**.

# Parte 2 — Agente 2: visual do mundo — o jogo dentro de um PC

Briefing de trabalho para um agente. Leia tudo antes de editar o jogo.
Este é o trabalho da Parte 2. As mecânicas, configs, serviços e HUD são da Parte 1 (`agente1-mecanicas-fabrica-ia.md`). Não faça o trabalho da Parte 1.

## 0. Contexto rápido

- Jogo: **AI Factory Tycoon** no Roblox Studio (lugar aberto, placeId 103997380388950, não publicado, modo Edit). Versão salva mais recente: **46**.
- Documentos do projeto: `C:\Users\User\RobloxStudio\` — `PROMPT_AI_Factory_Tycoon.md`, `RELATORIO_FINAL.md`, `fase9-ledger.md`, `capturas/`.
- Regras do projeto (obrigatórias): código e comentários em pt-BR; instâncias em PascalCase e chaves em camelCase; sem plugins de terceiros; não publicar o lugar; não gastar Robux; `save_place` ao fim de cada etapa; testar em Play e conferir o Output; atualizar `fase9-ledger.md`, `RELATORIO_FINAL.md` e `capturas/`; usar `task.wait()` em lotes grandes; um único loop compartilhado (Heartbeat) para animações.
- Ferramentas: use as ferramentas MCP do Roblox Studio (`list_roblox_skills`, `get_roblox_skill`, `get_best_practices`, `search_game_tree`, `inspect_instance`, `search_asset`, `generate_procedural_model`, `generate_mesh`, `generate_texture`, `execute_luau`, `multi_edit`, `start_stop_play`, `get_console_output`, `screen_capture`, `save_place`) e as ferramentas de arquivo para os documentos e capturas.

## 1. Objetivo

**Trocar o "void" (céu noturno/vazio ao redor do mundo) por um cenário que se passa DENTRO de um computador.**
O mundo inteiro deve parecer o interior de um gabinete de PC gigante: o chão é a placa-mãe, o lobby é o soquete da CPU, os 16 plots são os núcleos do processador, as torres de fundo são componentes (dissipadores, memórias, capacitores), e o "céu" é o teto e as paredes internas do gabinete. O jogador nunca deve ver void/céu vazio em nenhuma direção.

A jogabilidade e a lógica do jogo não podem mudar.

## 2. Estado atual (v46) que você deve preservar

- Workspace com 6.639 BaseParts: `Plots` 5.280 (16 plots 96×96: `Plot_1..Plot_8` em z = 200 e `Plot_9..Plot_16` espelhados em z = -200; x = -392 a 392), `Lobby` 565, `Background` 746 (50 torres com letreiros de neon, pontes, beacons), `GroundDetail` 46 (linhas de neon dos corredores e trilhas radiais).
- `Ground` 1400×4×860 em (0,-4,10) (cobre x -700..700, z -420..440); `Background` ocupa z ≈ -36..-366 nas laterais/atrás e as torres mais altas passam dos 100 studs.
- `Lobby.LobbyDetail.MapDetail` (154 partes): holograma do núcleo de IA sobre o spawn (0,34,-12), outdoors, drones, árvores de dados, placas.
- `PlotDetails` em cada plot e no `PlotTemplate` (detalhes de piso, paredes, processador, esteira, baias, salas, altar). Nomes que a lógica usa: `Floor`, `OwnerSign`, `OwnerText`, `PlotIndex`, `Machines`, `Robots`, `RebirthAltar`, `ModelHologram`, `PlotDetails`.
- `Workspace.StreamingEnabled = true`.
- `Lighting`: Bloom, Atmosphere, ColorCorrection (ajustados na v36); céu noturno/estrelado; modo gráfico baixo (`settings.lowGraphics`) desliga Bloom/SunRays, reduz Atmosphere e pausa partículas e pulso.
- `ClientMain` (LocalScript, 1.692 linhas) contém: HUD, painéis, neve do evento (`EventConfig.ActiveEvent = "natal"`), partículas, som e o loop único que faz as partes com atributo `Pulse` pulsarem (792 partes com Pulse em Edit). **Não edite o `ClientMain`.**

## 3. Conceito visual (proposta — você pode refinar, mas cumpra o objetivo)

- **Placa-mãe (chão):** o `Ground` vira a PCB: verde-escura ou azul-marinho, com trilhas de cobre/neon, vias, serigrafia ("AI FACTORY MAINBOARD", "CPU0", "DDR5", "PCIE x16", "24-PIN ATX", "REV 47"...), capacitores, conectores e parafusos. Faça os detalhes em `GroundDetail` (novo) e/ou num novo `Workspace.PCWorld`; para detalhes finos prefira `SurfaceGui`/`Decal`/`Texture` a centenas de partes.
- **Gabinete (paredes e teto):** construa a "caixa" do PC ao redor do mapa: paredes internas em metal escuro (painéis, rebites, grades de ventilação, parafusos, adesivos), teto alto, frente (botão de power, LEDs, USBs, adesivos tipo "AI FACTORY INSIDE") e traseira (I/O shield, slots, conector de força). Pode ter uma "tampa de vidro" translúcida ou ficar aberta. Posicione tudo fora das áreas jogáveis: sugestão de caixa interna ≈ x -780..780, z -520..560, y 0..280 (paredes finas, 8 studs), atrás das torres.
- **Céu:** remova/desligue o céu noturno (`Lighting.Sky` ou o que estiver dando o aspecto de espaço) e ajuste `Lighting` para "interior de PC gamer iluminado por LEDs": luz ambiente baixa azulada, pontos de luz neon, Bloom/Atmosphere/ColorCorrection sutis, sem estrelas e sem vazio. (Se usar um `Sky`, as faces precisam mostrar o interior do gabinete; sem assets próprios, prefira a geometria do teto/paredes.)
- **Lobby = soquete da CPU:** o centro (onde está o holograma do núcleo) vira o "die" da CPU; o piso do lobby pode ganhar um anel de soquete (pinos dourados) e serigrafia "CPU SOCKET / AI CORE". Mantenha `SpawnPoint`, `Leaderboards`, o Diretor e o holograma funcionando; pode re-tematizar cores/anéis.
- **Os 16 plots = 16 núcleos:** marque cada plot no piso com "CORE 1..16" (serigrafia/contorno em `PlotDetails` ou novo detalhe; **não** renomeie os plots nem mude posições). Atualize também o `PlotTemplate` se colocar o detalhe nele.
- **Torres do Background = componentes do PC:** re-tematize as 50 torres como dissipadores (heatsinks), pentes de RAM com LEDs, capacitores, bobinas e conectores de alimentação; as pontes suspensas podem virar cabos/trilhos; os letreiros de neon podem continuar (ou trocar alguns textos por "DDR5", "VRM", "PCIE", "CPU FAN", "24-PIN", "M.2", "SATA"). Mantenha os beacons neon.
- **Elementos icônicos do PC (novos, como decoração):** ventoinhas grandes (3 ou mais) com pás girando, water cooler/radiador com tubos, pentes de RAM com LEDs, uma GPU gigante em um slot PCIe (pode ser o pano de fundo atrás dos plots), fonte de alimentação com grade, cabos sleeved, parafusos, adesivos ("AI FACTORY INSIDE", "POWERED BY TOKENS", "v47").
- **Trilhas de neon existentes** (`GroundDetail.CorridorLine/CorridorNode/RadialTrail/RadialNode`): viram trilhas da placa-mãe (mantenha o visual dourado/ciano; ajuste se precisar de contraste).
- **Efeitos de ambiente:** crie um LocalScript novo `StarterPlayer.StarterPlayerScripts.EnvironmentMain` para os seus efeitos (vento das ventoinhas via atributo `Spin`/`PivotTo` num único Heartbeat, poeira de circuito/faíscas com `ParticleEmitter`, luzes/LEDs que piscam sem `Pulse` em massa). Respeite `settings.lowGraphics` (desligar/ reduzir partículas e animações) e não crie um loop por objeto.

## 4. Regras e restrições (obrigatórias)

- **Não mude a lógica do jogo:** não edite `ReplicatedStorage.Shared`, `ServerScriptService`, `ReplicatedStorage.Remotes`, `StarterGui.LoadingScreen` nem `ClientMain`. Você pode criar o `EnvironmentMain` (novo).
- **Não mova, não renomeie e não apague:** `Workspace.Plots.Plot_1..Plot_16` (nomes, pivôs, `Floor`, `OwnerSign`, `OwnerText`, `PlotIndex`, `Machines`, `Robots`, `RebirthAltar`, `ModelHologram`, bordas de compra), `Workspace.Lobby` (`SpawnPoint`, `Leaderboards`, `LobbyDetail`, Diretor), `Workspace.PlotTemplate`, `ReplicatedStorage.PlotTemplate`, `Workspace.Ground` (posição 0,-4,10 e tamanho 1400×4×860), atributos `Pulse` existentes (mantenha-os pulsando) e `Workspace.Background` (os modelos de torre podem ser re-tematizados, não removidos).
- Mudanças seguras: material/cor/decal das partes existentes, novos Models/Partes/SurfaceGui/Decal/Texture/Beam/ParticleEmitter, `Lighting` (Ambient, OutdoorAmbient, EnvironmentDiffuseScale, EnvironmentSpecularScale, Atmosphere, Bloom, ColorCorrection, SunRays, `Sky`), criação de `Workspace.PCWorld` e de `EnvironmentMain`.
- **Performance:** `StreamingEnabled = true`; meta de 60 FPS no Device Simulator (iPhone 13, paisagem e retrato) e no desktop; limite sugerido de +1.500 BaseParts no total (hoje 6.639 em Edit); nada de centenas de partes com `Pulse` (cada uma pulsa no loop do `ClientMain`); meça com `Stats` e contando quadros como nos ledgers anteriores; use `task.wait()` ao criar milhares de instâncias (divida em lotes).
- Use `search_asset`/`generate_texture`/`generate_mesh` se precisar; nunca assets pagos; sem plugins de terceiros. Não publique e não gaste Robux.
- **Coordenação:** o lugar é um só. Antes de começar, leia `fase9-ledger.md` (última versão e últimas mudanças). O Agente 1 pode ter salvado versões novas (v47, v48...) com scripts, painéis e máquinas novas: leia o ledger e não desfaça o trabalho dele. Faça `save_place` ao fim de cada etapa e registre a versão no ledger. Se possível, evite editar o Studio no mesmo instante que o outro agente.

## 5. Etapas sugeridas

1. **2A — Reconhecimento e "antes":** `search_game_tree`/`inspect_instance` do Workspace e `Lighting`; capturas de câmera do lobby, de um plot, do horizonte e de cima (salve em `capturas/` ou em arquivo temporário) para comparar o antes/depois. Anote as alturas das torres e os limites do mapa para dimensionar o gabinete.
2. **2B — Gabinete e placa-mãe:** `Workspace.PCWorld` com paredes internas, teto, frente e traseira; PCB no chão (`GroundDetail`/novo detalhe); `Lighting` de interior (sem céu/estrelas). Conferir que não há void em nenhuma direção (lobby, plot, olhando para cima/horizonte).
3. **2C — Componentes:** ventoinhas (com pás girando), RAM, dissipador, water cooler, GPU no PCIe, fonte, cabos, serigrafias; lobby/soquete e marcações "CORE 1..16" nos plots; torres como componentes. `EnvironmentMain` com as animações e partículas (um único Heartbeat).
4. **2D — Polimento:** LEDs/neon, adesivos, contraste, ajuste de Bloom/Atmosphere, conferir modo gráfico baixo; medir FPS e BaseParts; ajustar se passar do limite.
5. **2E — Verificação final:** Play completo (HUD, clique, compra de máquina, robô, renascimento, Loja — Output limpo, sem erros de script), capturas finais (`capturas/v47_...jpg` ou a versão que você salvar), `save_place`, atualizar `fase9-ledger.md` e `RELATORIO_FINAL.md` (nova seção 3.x + cabeçalho com a versão mais recente).

## 6. Critérios de aceite

- Em qualquer câmera (lobby, plot, olhando para o horizonte ou para cima) o jogador vê um interior de PC — sem céu, estrelas ou void.
- A jogabilidade continua intacta: HUD, clique, compra, plot, robô, renascimento, Loja e tutorial funcionam; Output sem erros de script.
- 60 FPS no Device Simulator (iPhone 13) e no desktop; BaseParts dentro do limite sugerido; nenhuma parte nova com `Pulse` em massa.
- Tudo salvo (`save_place`), registrado no ledger e no relatório, com capturas novas em `capturas/`.

## 7. Fronteira com o Agente 1 (Parte 1)

- **Você (Agente 2) é dono de:** `Workspace` (novo `PCWorld`, `GroundDetail`, `BackgroundDetail`, `LobbyDetail`/`MapDetail`, `PlotDetails` dos 16 plots e do `PlotTemplate`), `Lighting`, `StarterPlayer.StarterPlayerScripts.EnvironmentMain` (novo) e das capturas/ledger/relatório das suas versões.
- **Não mexa em:** `ReplicatedStorage.Shared.*`, `ReplicatedStorage.Remotes`, `ServerScriptService.*`, `StarterPlayer.StarterPlayerScripts.ClientMain`, `StarterGui.LoadingScreen`, nem nas máquinas/modelos/hologramas construídos por `MachineService`/`ModelService` em runtime.
- Se o Agente 1 já tiver adicionado painéis, modelos novos (Pesquisador, Engenheiro, Mente Coletiva, Superinteligência), máquinas novas ou o nível de Fábrica, isso não muda o seu cenário; apenas não quebre esses objetos do Workspace (`Machines`, `Robots`, `ModelHologram`).
- **Entrega:** resumo final curto com o que mudou, o que foi testado (Play/Output/FPS), as versões salvas e o que ficou pendente.

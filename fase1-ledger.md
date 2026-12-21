# Fase 1 — Mapa e plots (AI Factory Tycoon)

- Lugar: Untitled Experience (placeId 103997380388950), studio_id 6865b471-3d89-4784-92db-8b5b47862b1a.
- Template: ReplicatedStorage.PlotTemplate (WorldPivot na origem). 50 BaseParts.
  - 48x48, piso, paredes baixas com entrada de 12 studs, faixas neon, letreiro do dono (SurfaceGui com nome + tokens/s).
  - PurchasePoints com 8 pads (Slot_1..Slot_8, Attribute Slot).
  - Processor central, ConveyorBelt com trilhos neon.
  - RoomArtista e RoomCientista (Box de vidro, porta, placa "SALA BLOQUEADA / Requer Modelo", Attribute RequiredModel).
  - RebirthAltar com anel dourado e placa RENASCIMENTO.
  - RobotArea/RobotAreaMarker.
- Workspace.Plots: Plot_1..Plot_8 clonados do template, centros x = -196 + (i-1)*56, z = 100, separados por 8 studs. Attributes PlotIndex, OwnerId=0, OwnerName="Livre". Letreiros atualizados para "PLOT i - LIVRE / Aguardando dono".
- Workspace.Lobby: 42 BaseParts. Plataforma circular raio 36, bridge (z 35..59), PlotWalkway 448x18 (z 58..76) com faixas neon, LogoBoard 3D "AI FACTORY TYCOON", 3 placares globais (BoardTokens, BoardRebirths, BoardFactories), SpawnPoint neutro em (0,0.5,-6), CodePortal com CodeButton + ProximityPrompt "Abrir Codigos", NPC Diretor com BillboardGui e ProximityPrompt "Falar com o Diretor", 6 luzes decorativas.
- Workspace.Ground: placa escura 540x2x320 em y=-2.
- Lighting: Atmosphere (Density 0.32), Bloom (0.55), ColorCorrection; Ambient/OutdoorAmbient azul-escuro. Technology nao pode ser lida/escrita por Luau MCP (capability RobloxScript); nao alterada por script.
- Verificacao: 0 itens ausentes; 8 plots; 8 slots no Plot_1; salas presentes; 3 placares presentes; template presente.
- screen_capture: 3 capturas feitas (Fase1_Lobby, Fase1_Plots, Fase1_Plot1), mas a midia veio omitida ("too large to send to Cloud"); nao foi possivel revisar a imagem visualmente.
- Lugar salvo com save_place.
- Proxima fase: Fase 2 — Nucleo de dados e economia (Boot, DataService, EconomyService, remotes, HUD basico).

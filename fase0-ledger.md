# Fase 0 — Preparação (AI Factory Tycoon)

- Lugar: Untitled Experience (placeId 103997380388950, universeId 10791850326), studio_id 6865b471-3d89-4784-92db-8b5b47862b1a.
- Skills Roblox lidas: rbx-unit-test, rbx-perf-profiling, rbx-plugins. Boas práticas lidas: geral, data, building, audio.
- Removidos do Workspace: Baseplate, SpawnLocation. Terrain mantido.
- Estrutura criada:
  - ReplicatedStorage/Shared/Config: GameConfig, MachineConfig, ModelConfig, QuestConfig, RebirthConfig, EventConfig, MonetizationConfig, Strings.
  - ReplicatedStorage/Shared/Modules: Format, Signal, RateLimiter, Util.
  - ReplicatedStorage/Remotes, ReplicatedStorage/Assets.
  - ServerScriptService/Boot (Script), ServerScriptService/Services: DataService, PlotService, EconomyService, MachineService, RobotService, QuestService, AchievementService, DailyService, RebirthService, LeaderboardService, CodeService, ShopService, TutorialService, AnalyticsService.
  - StarterPlayer/StarterPlayerScripts: ClientMain (LocalScript), UI, Effects.
  - Workspace/Plots, Workspace/Lobby.
- Total de ModuleScripts: 26. Verificação sem pastas ausentes.
- Lugar salvo na nuvem (versão 6) com save_place.
- Próxima fase: Fase 1 — Mapa e plots (lobby, 8 plots, template de plot).

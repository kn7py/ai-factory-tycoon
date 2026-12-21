# Fases 2 a 5 — progresso

## Fase 2 — Núcleo de dados e economia: concluída
- Criados: Shared.Config.GameConfig, ModelConfig; Shared.Modules.Format, Signal, RateLimiter, Util; Services.DataService, PlotService, EconomyService; Boot (Script); StarterPlayerScripts.ClientMain (LocalScript).
- Boot cria 12 RemoteEvents em ReplicatedStorage.Remotes.
- Teste em Play: 3 cliques via RequestClick -> HUD mostrou 60 Dados; Plot_1 atribuído ao jogador (OwnerId 10482391990, texto "PLOT 1 - MAYBEKN7"), 7 plots livres; HUD com Dados/Tokens/Tokens/S/Modelo e botão COLETAR +20.
- DataStore indisponível no Studio (API Services desligado) -> fallback em memória ativo, com aviso no Output. Esperado.
- Lugar salvo.
- Observação: requires feitos por execute_luau não compartilham o estado dos módulos carregados pelo Boot; testes de lógica devem passar pelos remotes/HUD e atributos do Workspace.
- Ruling: custos em Dados para mesa, esteira, gpuBasica e servidor; em Tokens para gpuAvancada, robo e modelos. Motivo: evitar bloqueio sem tokens no início e manter o laço dados -> tokens do prompt. Custo se errado: ajustar campo Currency nos configs.
